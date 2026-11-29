"""Network-free tests for the portfolio GitHub-only monitoring control plane."""
import io
import os
import unittest
import urllib.error
from unittest.mock import patch
from datetime import datetime, timedelta, timezone

import ops

NOW = datetime(2026, 12, 20, tzinfo=timezone.utc)


def run(conclusion="success", age=0, event="schedule"):
    date = (NOW - timedelta(days=age)).isoformat()
    return {"status": "completed", "conclusion": conclusion,
            "event": event, "created_at": date, "updated_at": date}


class SafetyTests(unittest.TestCase):
    def test_two_failures_are_a_blocker(self):
        self.assertTrue(ops.failing_twice([run("failure"), run("timed_out", 1)], NOW))

    def test_one_failure_does_not_page(self):
        self.assertFalse(ops.failing_twice([run("failure"), run("success", 1)], NOW))
        self.assertFalse(ops.failing_twice([run("failure")], NOW))

    def test_cancelled_is_not_sustained_failure(self):
        self.assertFalse(ops.failing_twice([run("cancelled"), run("failure", 1)], NOW))

    def test_stale_results_do_not_page(self):
        self.assertFalse(ops.failing_twice([run("failure", 20), run("failure", 21)], NOW))

    def test_two_successes_confirm_recovery(self):
        self.assertTrue(ops.success_twice([run(), run(age=1)]))
        self.assertFalse(ops.success_twice([run("failure"), run()]))

    def test_disabled_schedule_detected(self):
        self.assertEqual(ops.schedule_problem("disabled_manually", [], 7, NOW),
                         "inactive or disabled workflow")

    def test_not_early_alert_before_first_schedule(self):
        before = datetime(2026, 11, 27, tzinfo=timezone.utc)
        self.assertIsNone(ops.schedule_problem("active", [], 7, before))
        self.assertEqual(ops.schedule_problem("active", [], 7, NOW),
                         "no scheduled execution observed")

    def test_schedule_delay_and_transient_failure(self):
        self.assertEqual(ops.schedule_problem("active", [run(age=11)], 7, NOW),
                         "scheduled execution overdue")
        self.assertIsNone(ops.schedule_problem("active", [run("failure")], 7, NOW))
        self.assertEqual(ops.schedule_problem("active", [run("failure"), run("failure", 1)], 7, NOW),
                         "two consecutive scheduled failures")

    def test_ambiguous_does_not_close_issue(self):
        response = {"has_issues": True}
        current = [{"number": 15, "state": "open",
                    "body": "<!-- portfolio-ops:qa:quality.yml -->"}]
        with patch.object(ops, "api", side_effect=[response, current, current]) as mocked:
            self.assertEqual(ops.issue_sync("xantic21/coffee-lab",
                                             {"qa:quality.yml": None}, NOW), [])
            self.assertEqual(mocked.call_count, 3)

    def test_confirmed_recovery_closes_existing_issue(self):
        response = {"has_issues": True}
        current = [{"number": 15, "state": "open",
                    "body": "<!-- portfolio-ops:qa:quality.yml -->"}]
        with patch.object(ops, "api", side_effect=[response, current, current, {"state": "closed"}]) as mocked:
            changes = ops.issue_sync("xantic21/coffee-lab",
                                     {"qa:quality.yml": False}, NOW)
            self.assertEqual(len(changes), 1)
            self.assertEqual(mocked.call_args.args[2], "PATCH")

    def test_explicit_allowlist_contains_all_seven(self):
        self.assertEqual(len(ops.POLICY), 7)
        self.assertEqual(len(ops.POLICY["xantic21"]["qa"]), 0)

class ApiUrlTests(unittest.TestCase):
    """The repository resource has no trailing slash (HTTP 404 in the first Sunday readiness run, 29.11.2026)."""

    def urls(self, *paths):
        seen = []

        class Response(io.BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *exc):
                return False

        def fake_urlopen(request, timeout=None):
            seen.append(request.full_url)
            return Response(b"{}")

        with patch.dict(os.environ, {"GH_TOKEN": "test-token"}), \
                patch.object(ops.urllib.request, "urlopen", side_effect=fake_urlopen):
            for path in paths:
                ops.api("xantic21/henning-hub", path)
        return seen

    def test_repository_resource_has_no_trailing_slash(self):
        self.assertEqual(self.urls("", "/"), ["https://api.github.com/repos/xantic21/henning-hub"] * 2)

    def test_sub_resources_keep_one_separator(self):
        self.assertEqual(self.urls("branches/main", "/issues?state=all&per_page=100"),
                         ["https://api.github.com/repos/xantic21/henning-hub/branches/main",
                          "https://api.github.com/repos/xantic21/henning-hub/issues?state=all&per_page=100"])


class ReadinessTests(unittest.TestCase):
    def fake_api(self, refuse_pulls):
        def answer(repository, path, method="GET", payload=None):
            if path == "":
                return {"private": True}
            if path == "branches/main":
                return {"commit": {"sha": "a" * 40}}
            if path.startswith("pulls"):
                if refuse_pulls:
                    raise urllib.error.HTTPError("https://api.github.com/x", 403, "Forbidden", {}, None)
                return [{"user": {"login": "dependabot[bot]"}}, {"user": {"login": "xantic21"}}]
            if path.startswith("releases"):
                return [{"tag_name": "v1.0.0", "draft": False}]
            if path.startswith("actions/artifacts"):
                return {"total_count": 3}
            return {"workflow_runs": [{"status": "completed", "conclusion": "success",
                                       "head_sha": "a" * 40, "id": 1}]}
        return answer

    def test_refused_pull_list_is_reported_unknown_not_zero(self):
        with patch.object(ops, "api", side_effect=self.fake_api(refuse_pulls=True)):
            lines = ops.readiness("xantic21/henning-hub", ops.POLICY["henning-hub"])
        text = "\n".join(lines)
        self.assertIn("- Open pull requests: unknown (HTTP 403", text)
        self.assertIn("- Dependabot PRs: unknown (HTTP 403", text)
        self.assertNotIn("Open pull requests: 0", text)
        self.assertIn("- Main SHA: `" + "a" * 40 + "`", text)

    def test_listed_pull_requests_are_counted(self):
        with patch.object(ops, "api", side_effect=self.fake_api(refuse_pulls=False)):
            text = "\n".join(ops.readiness("xantic21/henning-hub", ops.POLICY["henning-hub"]))
        self.assertIn("- Open pull requests: 2", text)
        self.assertIn("- Dependabot PRs: 1", text)

    def failing_on(self, prefix, error):
        normal = self.fake_api(refuse_pulls=False)

        def answer(repository, path, method="GET", payload=None):
            if (path == "") if prefix == "" else path.startswith(prefix):
                raise error
            return normal(repository, path, method, payload)
        return answer

    def http(self, code, headers=None):
        return urllib.error.HTTPError("https://api.github.com/x", code, "x", headers or {}, None)

    def test_only_permission_statuses_on_pulls_become_unknown(self):
        for code in (403, 404):
            with patch.object(ops, "api", side_effect=self.failing_on("pulls", self.http(code))):
                text = "\n".join(ops.readiness("xantic21/henning-hub", ops.POLICY["henning-hub"]))
                self.assertIn("- Open pull requests: unknown (HTTP " + str(code), text)
        for error in (self.http(500), self.http(502), self.http(429), self.http(401),
                      self.http(403, {"X-RateLimit-Remaining": "0"}), self.http(403, {"Retry-After": "60"}),
                      urllib.error.URLError("timeout")):
            with patch.object(ops, "api", side_effect=self.failing_on("pulls", error)):
                with self.assertRaises(type(error)):
                    ops.readiness("xantic21/henning-hub", ops.POLICY["henning-hub"])

    def test_errors_outside_the_pull_listing_still_fail(self):
        # "" matches only the repository resource itself, the others their own sub-resource.
        for prefix in ("", "branches/main", "releases", "actions/artifacts", "actions/workflows"):
            with patch.object(ops, "api", side_effect=self.failing_on(prefix, self.http(404))):
                with self.assertRaises(urllib.error.HTTPError, msg="prefix " + repr(prefix)):
                    ops.readiness("xantic21/henning-hub", ops.POLICY["henning-hub"])


class IssueSyncScopeTests(unittest.TestCase):
    MARKER = "<!-- portfolio-ops:qa:quality.yml -->"

    def test_issue_scan_covers_own_issues_and_all_open_issues(self):
        with patch.object(ops, "api", side_effect=[{"has_issues": True}, [], []]) as mocked:
            ops.issue_sync("xantic21/coffee-lab", {"qa:quality.yml": None}, NOW)
        own, open_scan = mocked.call_args_list[1].args[1], mocked.call_args_list[2].args[1]
        self.assertIn("creator=github-actions%5Bbot%5D", own)
        self.assertIn("state=all", own)
        self.assertIn("state=open", open_scan)
        self.assertNotIn("creator=", open_scan)

    def test_open_blocker_found_only_by_the_open_scan_is_not_duplicated(self):
        open_blocker = [{"number": 9, "state": "open", "body": self.MARKER}]
        with patch.object(ops, "api", side_effect=[{"has_issues": True}, [], open_blocker]) as mocked:
            self.assertEqual(ops.issue_sync("xantic21/coffee-lab", {"qa:quality.yml": True}, NOW), [])
        self.assertEqual(mocked.call_count, 3)

    def test_truncated_open_scan_never_opens_a_new_issue(self):
        full = [{"number": n, "state": "open", "body": "", "pull_request": {}} for n in range(100)]
        with patch.object(ops, "api", side_effect=[{"has_issues": True}, [], full]) as mocked:
            logs = ops.issue_sync("xantic21/coffee-lab", {"qa:quality.yml": True}, NOW)
        self.assertEqual(mocked.call_count, 3)
        self.assertTrue(logs and "truncated" in logs[0])

    def issue(self, number, state, pr=False):
        item = {"number": number, "state": state, "body": self.MARKER}
        if pr:
            item["pull_request"] = {}
        return item

    def test_closed_own_blocker_is_reopened_newest_first(self):
        own = [self.issue(15, "closed"), self.issue(20, "closed")]
        with patch.object(ops, "api", side_effect=[{"has_issues": True}, own, [], {"state": "open"}]) as mocked:
            logs = ops.issue_sync("xantic21/coffee-lab", {"qa:quality.yml": True}, NOW)
        self.assertEqual(mocked.call_args.args[1:4], ("issues/20", "PATCH", {"state": "open"}))
        self.assertEqual(logs, ["Reopened #20 for qa:quality.yml"])

    def test_truncated_scan_still_reopens_and_closes_own_issues(self):
        full = [{"number": n, "state": "open", "body": ""} for n in range(100, 200)]
        with patch.object(ops, "api", side_effect=[{"has_issues": True}, [self.issue(15, "closed")], full, {}]) as mocked:
            ops.issue_sync("xantic21/coffee-lab", {"qa:quality.yml": True}, NOW)
        self.assertEqual(mocked.call_args.args[1:4], ("issues/15", "PATCH", {"state": "open"}))
        with patch.object(ops, "api", side_effect=[{"has_issues": True}, [self.issue(15, "open")], full, {}]) as mocked:
            ops.issue_sync("xantic21/coffee-lab", {"qa:quality.yml": False}, NOW)
        self.assertEqual(mocked.call_args.args[1:4], ("issues/15", "PATCH", {"state": "closed"}))

    def test_marked_pull_requests_never_count(self):
        pr = [self.issue(30, "open", pr=True)]
        with patch.object(ops, "api", side_effect=[{"has_issues": True}, pr, pr, {"number": 31}]) as mocked:
            logs = ops.issue_sync("xantic21/coffee-lab", {"qa:quality.yml": True}, NOW)
        self.assertEqual(mocked.call_args.args[1:3], ("issues", "POST"))
        self.assertEqual(logs, ["Opened #31 for qa:quality.yml"])
        with patch.object(ops, "api", side_effect=[{"has_issues": True}, pr, pr]) as mocked:
            self.assertEqual(ops.issue_sync("xantic21/coffee-lab", {"qa:quality.yml": False}, NOW), [])
        self.assertEqual(mocked.call_count, 3)

    def test_foreign_marked_issue_is_never_closed_and_blocks_duplicates(self):
        foreign = [self.issue(85, "open")]
        with patch.object(ops, "api", side_effect=[{"has_issues": True}, [], foreign]) as mocked:
            self.assertEqual(ops.issue_sync("xantic21/coffee-lab", {"qa:quality.yml": False}, NOW), [])
        self.assertEqual(mocked.call_count, 3)
        with patch.object(ops, "api", side_effect=[{"has_issues": True}, [], foreign]) as mocked:
            self.assertEqual(ops.issue_sync("xantic21/coffee-lab", {"qa:quality.yml": True}, NOW), [])
        self.assertEqual(mocked.call_count, 3)

    def test_new_blocker_is_opened_once_when_the_scan_is_complete(self):
        with patch.object(ops, "api", side_effect=[{"has_issues": True}, [], [], {"number": 10}]) as mocked:
            logs = ops.issue_sync("xantic21/coffee-lab", {"qa:quality.yml": True}, NOW)
        self.assertEqual(mocked.call_args.args[1:3], ("issues", "POST"))
        self.assertEqual(logs, ["Opened #10 for qa:quality.yml"])


if __name__ == "__main__":
    unittest.main()
