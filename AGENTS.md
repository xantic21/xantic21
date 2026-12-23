# Agent development governance

Applies to all automated and human work in this repository. This document grants no release or deployment authority and does not override platform or security constraints.

## Project boundary

This is the public GitHub profile of xantic21. `README.md` is shown as the profile page; `assets/` holds copies of approved brand files; `tools/` and `.github/` hold the monitoring that the xantform repositories share. There is no product code, no release, no deployment and no secret here.

- **Everything here is public, including the history.** Never add personal data, health or training data, credentials, private addresses or host names, screenshots of private apps, or details about the inside of a private repository. Name a private product only if the README already names it or the owner approved it.
- Never state a version, a release or a status that is not published and verified.
- hevy2garmin is a fork: its original authorship and license stay as they are and are named.

## Execution

- Inspect the actual branch, SHA and open pull requests before changes. One writer per branch; never overwrite concurrent edits or force-push a shared branch.
- Work on a branch and integrate only through a pull request. Merging needs the owner's approval.
- Executable workflow changes are separate, named pull requests, never part of a text change. Never weaken a check to pass it.
- Test before every push: `python3 -m unittest discover -s tools/portfolio` and `python3 -m unittest discover -s tools/maintenance`. Never claim a result that was not run.

## Portfolio and brand (xantform)

- The brand files in `assets/` are copies of central masters; change them only there and copy the bytes. The README follows [docs/xantform/README_STANDARD.md](docs/xantform/README_STANDARD.md), its look [docs/xantform/DESIGN_SYSTEM.md](docs/xantform/DESIGN_SYSTEM.md).
- The scripts and their tests in `tools/portfolio` and `tools/maintenance` are copies of central files. Change them in the central repository first. `policy.json`, the branch lists and `BRANCH_CLEANUP_POLICY.md` belong to this repository.
