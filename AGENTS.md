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

## Holistic quality (owner decision, 20 December 2026)
- The owner's holistic quality standard applies to all work in this repository: brand identity and every product asset including icons, design system, usability, device compatibility and accessibility, functional completeness, domain logic and data integrity, stability, error handling and automations, consistency of documentation, implementation, build, release and production, performance, resource use, running cost and maintainability, and reuse of existing software without overengineering. Green CI alone is not proof of product quality.
- Fix proven defects at their root cause and secure them with a regression test; prevent defect classes that recur across products through shared standards. Classify each finding as defect, agreed deviation (with its source), product-specific requirement or improvement. Record known deviations openly; never report an unchecked item as PASS.
- Prefer automated checks. Reuse valid evidence where identity and scope are unchanged, and do not re-check unchanged, qualified areas without cause. Bundle changes and approvals, and non-critical improvements into pending work. No extra release, full requalification or owner approval because of this decision alone; continue authorized work without needless waits.
- Product-specific differences stay, including the different release models of Android apps, Garmin apps, web apps, private server deployments and public forks. The canonical text and its mapping to the existing D5, PES and EES checks are in the [acceptance policy](https://github.com/xantic21/henning-hub/blob/main/docs/governance/ACCEPTANCE_POLICY.md#holistic-product-quality-owner-policy-decision-of-20122026). This section adds no gate, audit program or approval level, and grants no production, deployment, signing, publication, data-deletion or secret-rotation authority.

## Repository lifecycle (owner decision, 23 December 2026)
- Every repository of this account follows one versioned standard from its creation to its archiving. henning-hub holds it: the list of repositories, the rules, the check and the templates are in [`docs/governance/lifecycle`](https://github.com/xantic21/henning-hub/blob/main/docs/governance/lifecycle/LIFECYCLE.md).
- A new repository is created from the templates or adapted to them, entered in the list, and qualified before its first release. A repository that ends goes through the offboarding steps before it is archived.
- Central files (shared sections of this document, shared tools, brand masters) are changed only in henning-hub and arrive here as a pull request. Do not edit the copies. Product-specific rules belong in this repository's own sections.
- A deviation from the standard is either corrected or recorded there as an exception with its reason, source and end date. An open point is never reported as met.
- This section adds no gate, audit program or approval level. Existing owner approvals for merges, signing, publication, deployment, permissions, security settings and deletions stay as they are. Secret values are never copied between repositories.

## Working mode (owner order, 25 December 2026)
- Carry out authorized work without being asked, as fast as possible, at full quality and with few resources. Run independent tasks in parallel. Nothing is put off without a stated reason.
- Check what a change touches, and reuse checks, evidence and approvals that are still valid. Collect corrections into one push. Combine pull requests, documents and records where no rule keeps them apart; gate, audit and workflow changes keep their own pull requests.
- Settle questions with the other projects, governance and ChatGPT directly. The owner is asked only for what no one else can decide or do, in one request with everything it needs, and hears about finished results, real risks and those requests, not about steps in between.
- Report a step that improves neither quality, security nor evidence to governance, which drops it for everyone; no session drops one of its own controls. Governance is measured by its results and by how little time it takes, not by the number of its steps.
- Security, privacy, quality and every required approval stay in full. This section adds no gate and grants no new authority. Source and the steps already dropped: [acceptance policy](https://github.com/xantic21/henning-hub/blob/main/docs/governance/ACCEPTANCE_POLICY.md#working-mode-owner-order-of-25122026).

## Order of work (owner order, 30 December 2026)
- Functional work starts only when every step before it is proven: a free innovation audit, the comparison with all given references, a check of the current sources, one rated list of all findings, and a complete product concept. Then follow one bundled implementation, an independent overall review with the real device, and the final qualification of one finished version. No step is skipped, shortened or dated back.
- Before work is assigned, and each time it is taken up again, governance checks which step is the first one without proof. Work begins there. What cannot be read blocks.
- Corrections of faults and security work go on, one by one and without a feature in them. A mixed package waits as a draft.
- A draft becomes ready only for the exact commit that governance has admitted. Green checks and an up-to-date branch are no admission, and an admission is no approval of a merge or a release.
- Before a package starts, its one writer and its independent checker are named; whoever wrote a part of it does not check it. How all assistants work together and keep their use low is part of the standard named under "Repository lifecycle".
- Running data jobs and maintenance go on unchanged. A public repository carries no link to a private issue or pull request.
