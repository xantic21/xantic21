# xantform README standard

**Edition:** 1.1 · 25 December 2026 · Applies to the landing README of every portfolio repository and to current-facing documentation (documentation index, security policy, contribution guide, pull request template). Public copy of the portfolio's README standard; the automated checks (`audit_portfolio.py`) run with the private source.

## 1. Writing rules

- **US English**, sentence-case headings, short declarative sentences. Describe what the product does for a person before how it is built.
- **Only verified facts.** Features, release lines and status must match the actual code, tags and evidence. No invented badges, test results, stars, user numbers, ratings, performance figures or roadmap promises. Owner attestations are labeled as such; open evidence is labeled "not PASS".
- **No filler.** Avoid generic AI phrasing ("seamless", "cutting-edge", "unlock", "elevate", "empower"), repeated claims, exclamation marks and emojis.
- **Names.** Use the approved names (Orbit, Gatevector, Cremaflux, Yardphase, Stride, Endurhythm, Axenphase, Velodose, hevy2garmin, xantform). Technical identifiers — repository names, package and app IDs, tags, Workers, routes, workflow and secret names, file names — stay as they are and are written in code format.
- **Historical records stay as recorded:** dated, versioned, release, audit and evidence documents and verbatim archives are not rewritten.

## 2. Landing README modules (in this order)

| # | Module | Required | Content |
| --- | --- | --- | --- |
| 1 | Hero | yes | `<p align="center"><img src="docs/brand/hero.svg" alt="<Name> — <tagline>" width="100%"></p>` as the first line |
| 2 | Promise | yes | One bold sentence and one plain sentence for a non-technical reader |
| 3 | Name note | while a name is new | One `<sub>` line about the name; the public profile has none |
| 4 | Release line | yes | One factual line: latest published release (linked tag) or verified deployed build · platform · visibility; a short design note ("One UI-inspired") is optional |
| 5 | The experience | yes | A two-column table of benefits plus a short feature list that exists in the current release |
| 6 | Design | yes | Tonal light and tonal dark icons (`docs/brand/icon.svg`, `icon-dark.svg`, width 76), the palette, the design-system link and where native assets are staged |
| 7 | Current release / Current status | yes | Published tag or verified deployed version, build or commit; acceptance basis, material caveats; one line of links to release or deployment evidence, version history and feedback (see below) |
| 8 | Privacy and reliability | yes (fork: "Project and attribution") | Data boundaries, offline/backup behavior, provider limits |
| 9 | Documentation and development | yes (fork: "Technical reference") | Table of architecture, release, security, quality and historical documents; the xantform design system |
| 10 | License | yes | Private repositories: "Proprietary … no license is granted …"; the fork: upstream license and attribution |
| 11 | Footer | yes | `---` then `<sub>Part of the xantform … portfolio. …</sub>` |

Architecture, installation and development details live in linked documents (for example `docs/README.md`, `INSTALL.md`, the archived technical README) rather than on the landing page.

The **profile repository** has its own short order instead: header, the nine product cards, open source with the upstream attribution, principles, license, footer. Header and cards are pictures in light and dark from the same masters. All products have the same card size and weight, and every picture carries its full text as alternative text.

### Status, version history and feedback

Every README lets a reader find three things: the current status, the version history and a way to give feedback. They come with the next regular change of a repository, at the latest by 31 January 2027; no release is made only for them.

- **Current status** names what is really published or deployed. A merged candidate is marked as not yet published.
- **Version history** links the existing source: releases, changelog, deployment records or, for governance and the profile, the revisions and owner decisions. No second history is written and no version is invented. The public fork keeps the upstream history apart from its own changes and deployments.
- **Feedback** goes to the one private inbox. A private repository links it. A public repository names a public way or says that the owner reports through Orbit; it never shows a private address or number. Stride and hevy2garmin use Orbit. Apps and web interfaces offer version and feedback in their settings or about area, show only the build that really runs, and send nothing on their own.

## 3. Images and accessibility

- Images only from `docs/brand/` (or real product references such as Stride's `design/*.png`); never screenshots with personal data.
- Alt text: "`<Name>` icon: `<motif>`" for icons, "`<Name>` — `<tagline>`" for heroes.
- Hero and icons are SVG masters generated centrally; do not edit copies (see the [design system](DESIGN_SYSTEM.md)).

## 4. Required governance files per repository

| File | Private product repositories | Public fork | Profile repository |
| --- | --- | --- | --- |
| `README.md` | yes | yes | yes |
| `AGENTS.md` with the brand-and-documentation section | yes | — | — |
| `CLAUDE.md` that imports `AGENTS.md` (a line `@AGENTS.md` outside code; by 31 January 2027) | yes | — | — |
| Security policy (`SECURITY.md`, `docs/SECURITY.md` or `.github/SECURITY.md`) | yes | yes | — |
| `.github/pull_request_template.md` (shared xantform checklist) | yes | — | — |
| `LICENSE`, `CONTRIBUTING.md` | — | yes (upstream) | — |

## 5. Automated checks (`audit_portfolio.py`)

| Code | Check |
| --- | --- |
| N | Approved names in current-facing documents |
| S | Landing README modules 1, 6, 8, 9, 10, 11 and the product name; profile: header and every product card in both modes |
| L | Every relative link and image resolves |
| D | Required governance files exist; `CLAUDE.md` imports `AGENTS.md` |
| P | Quoted palette values exist in the registry |
| M | Repository description names the brand and topics include `xantform` (live, read-only) |

Missing checkouts, files or metadata are FAIL. A frozen path (an open release candidate) is reported as EXEMPT only when its freeze is named explicitly.
