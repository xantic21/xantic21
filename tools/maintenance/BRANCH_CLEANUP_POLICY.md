# Safe merged-branch cleanup · GitHub-only operational policy

**Authorized by the repository owner on 24 November 2026.** This is an independent repository-local GitHub Actions process, not an HACC capability, not a ChatGPT automation, and not a release workflow.

## Schedule and modes

- **Weekly cleanup:** Sundays at **04:43 UTC**. The 14 days are a strict **minimum**, not an exact deletion deadline: eligible branches may be removed at the **next Sunday run**.
- **Manual `workflow_dispatch`:** read-only report only; **never** deletes refs.
- **Report:** both modes also name every merged branch that the rule would take but its name protects (`KEPT by its name`). It is never removed by the rule; the reviewed list below can take it. This replaces the older weekly audit `hacc-maintenance.yml`: a test shows that every branch which that workflow listed is named here.
- **Pull request:** network-free tests with negative controls, no write token.
- **Limit:** at most **25** deletions per repository per scheduled run under the regular rule (five until 22 December 2026); failed, unavailable, ambiguous or changed metadata **must not** trigger a bypass.

## Eligibility (all required)

1. Branch in the current repository, not the default branch and not protected.
2. Only the work prefixes `feat/`, `fix/`, `chore/`, `docs/`, `dependabot/`, `ci/`, `build/`, `brand/`, `deps/`, `test/`, `tools/` and `governance/` are eligible. Sensitive names containing release/signing, approval, evidence, certification, candidate, audit, rollback, integration, backup, publication, HACC, device, production, promotion, tags, records or handover are excluded.
3. A PR from the **same repository** was **merged into `main`**, at least 14 full 24-hour days ago.
4. No open PR comes from that branch or goes into it, also not in the parent repository of a fork, and no later PR has reused it without completing a qualifying merge.
5. Branch tip matches exactly the qualifying PR's head SHA. Matching commit SHAs on protected/retained branches or tags exclude the candidate.
6. A live re-read of PRs and the remote ref must still match immediately before deletion.
7. The final Git operation is an atomic `git push --force-with-lease=refs/heads/BRANCH:SHA origin :refs/heads/BRANCH`. A moved ref is rejected, and the workflow never retries without a lease.

## Reviewed one-time list and kept list

**Owner order, 22 December 2026:** a controlled cleanup of all repositories. The scheduled job also works off `tools/maintenance/reviewed_branches.tsv`, one line per branch with its full tip SHA. The list is reviewed in the pull request that adds it. The name, age and merge rules do not apply to it, all others do: a branch goes only if its tip is unchanged, it is not protected, no open pull request uses it, and GitHub keeps the commit without it (in the history of `main`, or as the head of a pull request under `refs/pull/<n>/head`). The deletion uses the same SHA lease. The list ends on its `valid-until` date, and the file is removed once its branches are gone. At most 200 lines.

`tools/maintenance/kept_branches.tsv` names the branches that neither rule removes, each with a reason. A branch that a record refers to, or that somebody restores, belongs there. Without this file, with an empty one, or with a malformed line in either file, the run stops before it deletes anything. If Git refuses a whole push, the job fails and names the reason.

A deleted branch can be restored from its pull request page, or with its SHA from the list.

## Scope and permissions

**Owner extension, 24 November 2026:** The identical 14-day workflow is also installed, by separately authorized PRs, in `xantic21/stride`, `xantic21/garmin-chatgpt-cockpit` (Training Lab / ChatGPT Laufcockpit), `xantic21/hevy2garmin` and the public `xantic21/xantic21` profile. All **seven** repositories now have their own independent scheduled job. In each repo, only the **scheduled** cleanup job receives `contents: write`; policy tests and manual audit are read-only. The older read-only audit `hacc-maintenance.yml` is retired in Gatevector since 30 November 2026 and in Cremaflux and Yardphase by the owner order of 23 December 2026. No personal access token, GitHub Pro, paid runner, Claude/ChatGPT session, HACC write privilege, external service or new secrets are required.

The cleanup does not alter release branches, application source, signing, tags, releases, Cloudflare or repository visibility.

If the weekly run fails due to repository workflow/token policy, the branch is **retained**; inspect Actions logs rather than disabling safety checks.
