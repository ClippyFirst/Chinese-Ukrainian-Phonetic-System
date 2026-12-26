# Master execution plan — Chinese-to-Ukrainian transcription
**Audit snapshot:** 2026-10-20 (release-readiness and IPA traceability pass)  
**Repository:** https://github.com/ClippyFirst/chinese-for-ukrainians  
**Reference branch:** `main`  
**Audit baseline SHA:** `69cb29ffcdf53fc67f3d08609613b08d92d3e6a4`. See [release-readiness audit](../../RELEASE-READINESS-AND-IPA-TRACEABILITY-2026-10-20.md). Subsequent commits add independent Pinyin cases, release-gate checks and audit documentation; verify CI on the latest resulting SHA before marking those additions as passing.  
**Purpose:** auditable continuation plan. Statuses reflect evidence observed during this pass, not assumptions.

## Status vocabulary
Use only `TODO`, `IN_PROGRESS`, `BLOCKED`, `DONE_VERIFIED`, `DEFERRED`, `NOT_APPLICABLE`. `DONE_VERIFIED` requires a named evidence artifact or command result.

## Findings at baseline
- `package.json` exists and defines `validate:data`, `generate:data`, `test`, `test:browser`, `benchmark`, `check:release`, `audit:ipa:uw`, `audit:ipa:uw:check`, and `build`.
- README describes the release as public beta / research preview and links to IPA adjudication, publication readiness, methodology and release docs.
- `docs/IPA-LITERATURE-BASED-ADJUDICATION-CLOSEOUT-2026-10-19.md` exists; literature-based broad-IPA release criterion is explicit. It does not claim universal narrow-phonetic accuracy.
- `docs/PUBLICATION-READINESS-2026-10-18.md`, `docs/RELEASE-CHECKLIST.md`, `docs/IPA-SCIENTIFIC-VERIFICATION-CLOSEOUT-2026-10-19.md`, `docs/IPA-CONVENTION-DECISION-2026-10-18.md`, `docs/QA-PLAN.md`, `docs/ARCHITECTURE.md`, `docs/PHONETIC-REPRODUCIBILITY.md`, `docs/USER-GUIDE.md`, `docs/IPA-FINAL-CLASS-ADJUDICATION-2026-10-18.md`, and `docs/PHONETIC-SOURCE-LEDGER-2026-10-18.csv` were fetched and inspected.
- Exact requested paths `docs/audits/current/MASTER-EXECUTION-PLAN-AND-CHAT-HANDOFF.md`, `docs/audits/current/PUBLICATION-READINESS-2026-10-18.md`, `docs/audits/current/IPA-LITERATURE-BASED-ADJUDICATION-CLOSEOUT-2026-10-19.md`, root `RELEASE-CHECKLIST.md`, and root `CITATION.cff` returned 404. The relevant audit documents are under `docs/`; the release checklist is `docs/RELEASE-CHECKLIST.md`. `CITATION.cff` was not found at repository root.
- `LICENSE` is MIT, with copyright line “Copyright (c) 2026 The Clippy First”.
- Read-only parse of current `zh-in-ua.csv` on `main`: 421 data rows, 421 unique Pinyin keys, 0 duplicate keys; blank counts are 1 in `Кірносова`, 1 in `Кірносова—Цісар`, and 10 in `НАНУ`. The `ten` row is `; ; тень`; `yo` and the listed NANU coverage gaps remain blank in that column. This confirms CSV counts, not the correctness of each phonetic value or source-image transcription.
- The latest commit's combined status endpoint is empty, but direct GitHub Actions API inspection found a successful **Quality checks** run on the exact latest SHA: [run 39482425883](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/39482425883). The `verify` job reports success for `npm test`, acoustic-pipeline input guards, `npm run build` (which runs data validation and mapping generation), `npm run check:release`, browser installation, and `npm run test:browser`.
- The exact latest SHA also has a successful GitHub Pages deployment: [run 39482425963](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/39482425963), including successful build and deploy jobs.
- A local `git clone` attempt could not resolve `github.com` from this runtime, so no independent local command transcript was produced. The optional `npm run benchmark` is not a step in the quality workflow and remains unexecuted.
- Live page inspection is still unverified: the direct page fetch was inaccessible and the available Firecrawl account reported insufficient credits. Do not infer visual/mobile correctness from successful deployment alone.

## Current release-readiness findings (2026-10-20)
- Open PR #5 is stale and conflicts with main (`mergeable_state=dirty`); do not merge as part of this audit. Its markup omits `#result-ipa`, so any reconciliation must preserve the current IPA result element or update the UI code in a tested manner.
- The conversion chain is documented in `docs/RELEASE-READINESS-AND-IPA-TRACEABILITY-2026-10-20.md`: Ukrainian outputs are looked up directly from base-Pinyin keys in three independent CSV columns; they are not generated from IPA.
- The independent lexical Pinyin fixture and test were added; their results remain pending until the current-main CI run completes.
- The audited `package-lock.json` contains an empty `packages` object, so lockfile-based clean-install reproducibility is not closed. Do not switch CI to `npm ci` before repairing it.
- Root MIT is not a blanket license for source data; source-rights review remains open. Public metadata identifies `pinyin-pro@3.29.4` as MIT and `@pinyin-pro/data@1.3.1` as ISC; review included dictionary data provenance too. Do not invent citation author metadata for `CITATION.cff`.

## Prioritized task register

| ID | Priority | Task / evidence of problem | Status | Dependencies | Acceptance criteria | Verification evidence |
|---|---|---|---|---|---|---|
| C2U-001 | P0 | Recover the authoritative execution plan and handoff. Expected audit-folder path returned 404; no equivalent plan found at two common paths. | DONE_VERIFIED | — | A durable plan and handoff are committed and linked from each other. | This file and `docs/audits/current/CHAT-HANDOFF.md`; commit URL to be added after commit. |
| C2U-002 | P0 | Establish current-HEAD quality status, including the independent Pinyin corpus and generated-file drift check. | IN_PROGRESS | — | Data validation/generation, unit/integration tests, acoustic input guards, production build, generated mapping drift check, benchmark, release constraints and browser regression checks pass on the exact main SHA. | Baseline SHA `69cb29ffcdf53fc67f3d08609613b08d92d3e6a4` passed [Quality run 39484629325](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/39484629325). New tests and CI steps were committed after that baseline; latest-head status must be checked before marking done. The audit baseline also exposed an incomplete `package-lock.json`, so clean-install reproducibility remains open. |
| C2U-003 | P0 | Verify current public deployment and production UI. | IN_PROGRESS | C2U-002 | Homepage and methodology load; critical controls work; no console/runtime failures; check Chromium and 320/360/390/430px viewports. | Deployment passed for baseline SHA `69cb29ffcdf53fc67f3d08609613b08d92d3e6a4`: [Pages run 39484629491](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/39484629491). This proves build/deploy only; manual live visual/mobile smoke test remains unverified. |
| C2U-004 | P1 | Citation metadata absent at root: `CITATION.cff` fetch returned 404. | TODO | confirm credited author(s), ORCID if intended, title, repository URL, license and version | Valid CFF metadata with no invented author identifiers; GitHub citation parser accepts it. | `CITATION.cff`, validator output and commit. |
| C2U-005 | P1 | Confirm release metadata and licensing scope. | DONE_VERIFIED | C2U-004; source/license inventory | Explicitly separate owner-authored CSV rights, project-code MIT, and bundled upstream dependency notices. | Owner confirms `zh-in-ua.csv` is their original work and authorizes inclusion; CSV is not forced under MIT. Python wheel contains the project LICENSE and full ISC notice for the generated `@pinyin-pro/data` character map. PR #52 / Quality run 42466148142. |
| C2U-006 | P1 | Verify release reproducibility and tags. Current package version is 0.1.0; no release/tag/Zenodo evidence checked yet. | TODO | C2U-002, C2U-004, C2U-005 | A version can be rebuilt from a clean checkout; release notes describe scope and limitations; no claim of release/DOI until confirmed. | Reproducibility transcript, tag/release URL if created, artifact checksum. |
| C2U-007 | P1 | Confirm methodology/source links and public limitations remain consistent with the implementation. Audits contain settled choices and caveats; runtime test results are not yet observed. | IN_PROGRESS | C2U-002, C2U-003 | No unsupported universal narrow-IPA claim; neutral tone, tone sandhi, polyphony and Ukrainian-system independence explained accurately. | Source files, relevant tests, manual review record. |
| C2U-008 | P1 | Audit 421-row CSV and all source-specific blanks/edge keys. | IN_PROGRESS | C2U-002 | Counts match source; no silent cross-system fallback; edge keys `ten`, `yo`, standalone `o` reviewed against primary evidence or explicitly left unresolved. | Direct `zh-in-ua.csv` parse: 421 rows/unique keys, zero duplicate keys, blank counts 1/1/10 across the three system columns. `docs/REFERENCE-INVENTORY-EXCEPTIONS-2026-10-18.md` documents source-coverage context; primary-page image verification remains outstanding for some rows. |
| C2U-009 | P2 | Add a reproducible methodological paper/note. Working title: “Chinese-to-Ukrainian Transcription: A Literature-Based IPA Convention and Comparative Implementation”. | TODO | C2U-002, C2U-007, C2U-008 | Report method, sources, competing analyses, limits, test protocol and reproducible outputs; no claims of submission/publication without proof. | Versioned manuscript and build/test appendix. |
| C2U-010 | P2 | Zenodo archival preparation. | TODO | C2U-004, C2U-006 | Release metadata, license, authorship and immutable version are correct; archive only after actual release; DOI is reported only after issuance. | Zenodo record URL and archived version checksum. |
| C2U-011 | P2 | Improve audit discoverability. Older IPA audit and final literature-based closeout have different wording/status; README says later closeout supersedes stricter audit for release criterion. | DONE_VERIFIED | — | Supersession is explicit and links resolve. | README and both closeout documents fetched successfully. |

## Scientific constraints that must remain invariant
- Use the agreed literature-based **broad IPA** criterion for the beta/research-preview; do not claim universal narrow phonetic accuracy or independent acoustic validation.
- Keep lexical/citation tones separate from tone sandhi and connected speech. Neutral tone has no universal fixed contour in this tool.
- Pinyin depends on the pinned engine and its lexicon/context; rare words, names and polyphonic characters can need manual checking.
- The three Ukrainian systems remain independent. Blank cells are preserved and never borrowed from another system.
- Test fixtures demonstrate implementation consistency, not linguistic truth.
- Reopen settled IPA choices only on direct contradictory evidence or reproducible implementation defects.

## Next exact actions
1. Required current-HEAD CI gates are verified green; do not rerun them unless code changes or a failure is reported. Optional benchmark `npm run benchmark` remains unexecuted because this runtime cannot resolve `github.com` for a local clone.
2. Complete the live Pages homepage/methodology smoke test and visual/mobile review (320/360/390/430px); deployment success alone is not a visual QA result.
3. Confirm credited author(s), title, version, repository URL, license scope and ORCID only if supplied/verified; then create and validate `CITATION.cff`.
4. Complete file-level license/source-data provenance review; do not imply third-party source material is relicensed under MIT.
5. Continue CSV blank-cell/edge-key audit and release reproducibility; do not create a release or DOI without an actual tagged release/archive.


## Execution update — 2026-10-21

**Verified starting main SHA:** `da995aa58936f5f9f72796fa32a0feaeb38b3847` (commit message: `docs: confirm CI after generated map repair`).

### Current-head verification
- GitHub Actions Quality checks run [39495006696](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/39495006696) completed successfully on exactly `da995aa58936f5f9f72796fa32a0feaeb38b3847`.
- The job explicitly passed dependency installation, unit/integration tests, acoustic-pipeline input guards, production build, generated mapping determinism, conversion benchmark, release constraints, browser installation, and browser regression tests. This is CI evidence; it is not an independent local reproduction transcript or live production visual QA.
- A fresh local clone attempt failed before checkout with `Could not resolve host: github.com`. No local npm commands are claimed as run in this session.
- `package-lock.json` remains invalid for clean-install reproducibility: its complete content is only `{ "name": "chinese-for-ukrainians", "lockfileVersion": 3, "requires": true, "packages": {} }`. Do not switch CI to `npm ci` and do not fabricate a dependency graph. Acceptance: regenerate it with Node/npm and registry access, then verify `npm ci`, all test/build/release commands, and generated-file drift on a clean checkout.

### Current task ledger
- C2U-002 current-head CI gates: `DONE_VERIFIED` for the workflow checks listed above on the exact SHA; clean-install reproducibility remains a separate open gate.
- C2U-003 deployment: CI deploy status must be matched to the current SHA, but live homepage/methodology interaction and 320/360/390/430px visual QA are still `TODO`; deployment success alone does not satisfy them.
- C2U-004 citation metadata: `BLOCKED` pending maintainer-confirmed authorship/title/version details. Do not add `CITATION.cff` with guessed identity or version metadata.
- C2U-005 source/data rights: `DONE_VERIFIED`; owner confirms the CSV is original and authorizes inclusion; code and dataset rights are separated, and the bundled upstream script map carries its full ISC notice.
- C2U-008 CSV and independent systems: existing fixture/test and build validation passed in CI. CSV structure counts previously audited (421 unique Pinyin keys, no duplicates; blank values remain in each independent column). Linguistic correctness and unresolved blank-cell source coverage are not proven by structural tests; never cross-fill.
- PR #5 remains open and is not merged. Its design direction can be reviewed separately, but it is not a release-gate fix; preserve current `#result-ipa` markup and do not merge without rebasing and running the full browser suite.

### Blockers and stop condition
The available connector can inspect and commit GitHub files, but this runtime cannot resolve GitHub for local clone/install, and no live browser is available here for deployed visual QA. Rights clearance and verified citation metadata require evidence/maintainer input, not guesswork. Keep the product at public beta / research preview; no release tag, DOI, stable-release claim, or universal narrow-IPA claim is justified by this pass.


### Deployment SHA reconciliation — 2026-10-21 follow-up
- GitHub Pages workflow run [39495006330](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/39495006330) completed successfully on the same current-main SHA `da995aa58936f5f9f72796fa32a0feaeb38b3847` as Quality checks run 39495006696. This verifies build/deploy alignment, not rendered UI quality.
- Attempts to open the deployed homepage and `methodology.html` through the available web inspection surface were inaccessible; local network/DNS also blocks a fresh clone. Production smoke/visual review therefore remains `BLOCKED` in this environment, acceptance still requires an actual browser at 320/360/390/430px plus keyboard/focus/core-action checks.
- The audit continuation branch is `audit/complete-release-gates-2026-10-21`; its current head after these documentation-only updates is recorded in the final handoff. No application/data code was altered in this branch.


### Follow-up UI evidence — 2026-10-21
- **Resolved on current main, `DONE_VERIFIED` by source/test inspection (not a fresh local run):** `src/styles/main.css` already defines `[hidden] { display: none !important; }`. `tests/browser/converter.spec.js` checks empty/results/issue-state visibility and clear-state behavior. Do not create a duplicate fix; CI run 39495006696 passed the browser regression suite on the same main SHA.
- **PR #5 remains blocked from merge:** its current head `b8c65587822e7b466d05964eef5b412a115eba83` has no `#result-ipa` in the proposed index diff and removes the main-page methodology navigation. Current-main browser tests require both. GitHub reports `mergeable=false`. Acceptance for reuse: rebase onto current main, restore the IPA result and methodology link, then pass all unit/data/build/release/browser gates; do not merge the stale PR as-is.
- These findings update the task ledger; they do not constitute local test execution, deployed visual QA, lockfile repair, or source-data rights clearance.


### Final continuation checkpoint — 2026-10-21
- Dedicated branch: `audit/complete-release-gates-2026-10-21`.
- Last pre-checkpoint commit before this note was `88c50833dfbe37f84fe28f511e6fb5d750470553`. The exact live branch head is exposed by [PR #25](https://github.com/ClippyFirst/chinese-for-ukrainians/pull/25); later handoff/checkpoint commits follow that SHA.
- Compare against current `main` SHA `da995aa58936f5f9f72796fa32a0feaeb38b3847`: documentation-only changes in the two canonical audit/handoff files; no app, generated data, dependency manifest, or lockfile edits.
- No CI workflow runs or combined commit statuses are present for the continuation head at the time of this check. The successful Quality/Pages runs cited above apply to current `main`, not this documentation branch.
- Stop condition remains evidence-limited: lockfile/clean-install, live visual QA, source-data rights and citation metadata are still open. Do not claim release-ready.


### Independent read-only CSV structure recheck — 2026-10-21
- Fetched current-main `zh-in-ua.csv` through the GitHub contents API (blob SHA `1d95758cd96b2d9ba6540902ce41d78dd647f1b3`) and parsed its semicolon-delimited quoted rows in a standalone read-only check.
- Result: 421 data rows, 5 columns, 0 malformed-width rows, 0 empty Pinyin keys, 421 unique keys, 0 duplicate keys. Blank cells remain 1 in `Кірносова`, 1 in `Кірносова—Цісар`, and 10 in `НАНУ`.
- This is a structural recheck only, not a run of the repository's validator, a review of all phonetic values, source-image verification, or permission clearance. Existing CI run 39495006696 remains the authoritative current-main evidence for the repository's automated validation/build/browser gates.




## Final continuation status — 2026-10-21 (verified after merge)

- **Starting main SHA:** `da995aa58936f5f9f72796fa32a0feaeb38b3847`.
- **Verified application/dependency release commit:** `6e4de5f290d14d3c19ca4c7849291f965964bfb9`. The subsequent documentation-only main snapshot `fe382a320ced01c361f8fee7b383bf2e1462fc8d` also passed Quality [39599788240](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/39599788240) and Pages [39599787730](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/39599787730).
- PR #25 merged the canonical release-gate handoff. PR #27 merged the npm-generated lock graph and switched Quality and Pages to `npm ci`; PR #26 was closed as superseded. PR #5 remains open and was not merged because its UI diff removes required IPA output and methodology navigation.
- **Exact final PR-head verification:** Quality run [39598891161](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/39598891161) succeeded with `npm ci`, unit/integration tests, acoustic input guards, production build/data validation and generation, generated mapping drift, benchmark, release constraints, browser installation and browser tests.
- **Post-merge verification:** Quality run [39599148938](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/39599148938) and GitHub Pages deployment [39599148935](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/39599148935) both succeeded on the same main SHA `6e4de5f290d14d3c19ca4c7849291f965964bfb9`.
- Lockfile gate: `DONE_VERIFIED`. The committed lockfile is npm-generated (lockfile v3, 46 package entries); both CI and Pages use `npm ci`. No dependency versions or integrity hashes were manually fabricated.
- Remaining gates: manual production visual QA at 320/360/390/430px and keyboard/focus/core-action checks; source-by-source third-party rights clearance; verified citation metadata. These are not established by green CI.
- CSV structural recheck: 421 data rows, 421 unique Pinyin keys, no duplicate/empty keys or malformed-width rows; blank cells remain 1/1/10 across the three Ukrainian mapping columns. This does not certify every phonetic value.
- Keep the product at public beta/research preview until evidence supports stronger publication claims. No stable release, DOI, release tag or universal narrow-IPA claim was made.


## Design-system redesign continuation — 2026-10-22

### Task ledger

| ID | Task | Status | Evidence / acceptance |
|---|---|---|---|
| UI-REDESIGN-001 | Define a shared, repository-specific redesign contract before changing visuals. | DONE_VERIFIED | Added `docs/DESIGN-REDESIGN-BRIEF-2026-10-22.md` covering product invariants, visual direction, responsiveness, accessibility, skill-role mapping and verification gates. |
| UI-REDESIGN-002 | Reconcile design-system documentation with the actual shipped UI. | DONE_VERIFIED | Updated `docs/DESIGN-SYSTEM.md` to retain and document the IPA panel, speech control, methodology navigation, copy actions, uncertainty states and all three equal Ukrainian systems. README links the brief. |
| UI-REDESIGN-003 | Refine visual implementation without changing conversion/data behavior. | PARTIAL | Moved the new visual rules into `src/styles/redesign.css`, loaded after the base styles on both converter and methodology pages, leaving `src/styles/main.css` identical to `main`. Added `tests/browser/design-system.spec.js` for core token contrast, equal result-card weighting, one-column stacking/no overflow at 320/360/390/430 px, and shared methodology styling. Run #331 passed the earlier 38-test browser suite and run #332 passed 38/38 tests after the expanded 320/360/390/430 px layout assertions in commit `b47e1caa9342fddd1fafed5427328f8a0cb98cca`. Converter logic, CSV, generated map and runtime dependencies remain unchanged. Visual screenshot QA remains blocked. |
| UI-REDESIGN-004 | Run exact-head automated and visual release checks. | PARTIAL | Run #332 passed all checks, including 38/38 browser tests, on code commit `b47e1caa9342fddd1fafed5427328f8a0cb98cca`; run #333 passed on documentation-only commit `a4d28ffb88db1cf92641b525ff1122ba3562f4b7`. Run #335 then passed all workflow steps, including 38 browser tests, on branch head `fe71f0ce042e67af6d9d8d9b01d9a6e8b4602213`. The latest QA document now consolidates that evidence. The new documentation-only follow-up commit will trigger another CI run; check it before final handoff. Local clone/browser execution failed because this environment cannot resolve `github.com`. Visual screenshot review remains blocked: the available Firecrawl account reported insufficient credits, so no screenshot was captured. Acceptance: exact-head CI green plus real browser review at 320/360/390/430 px and desktop. Do not infer visual correctness from CSS inspection. |

### Branch and review

- Dedicated branch: `feat/design-system-redesign-2026-10-22`.
- Draft PR: [#30 — design: refine the transcription workspace visual system](https://github.com/ClippyFirst/chinese-for-ukrainians/pull/30).
- PR #5 was inspected but not merged: its base is far behind current main and its diff removes the required IPA result and methodology navigation. Do not merge it as-is.
- The five named design skills were applied as role-specific review lenses; the repository/tool environment did not confirm separate installation or execution of all five skill packages. This is not reported as five actual tool runs.
- A lightweight read-only stylesheet syntax sanity check found balanced braces, no premature closing brace, no unclosed quote/comment, and the required `[hidden] { display: none !important; }` guard. This is not a CSS parser, browser test, accessibility audit, or visual screenshot verification.

### Remaining acceptance criteria

1. Run #335 passed all defined workflow gates, including 38/38 browser tests, on branch head `fe71f0ce042e67af6d9d8d9b01d9a6e8b4602213`. A later documentation-only commit reconciles `design-qa.md`; verify its CI before final handoff. Remaining product acceptance is rendered visual review, blocked by unavailable screenshot tooling/credits.
2. Inspect the rendered homepage at desktop and 320/360/390/430 px. Exercise empty/results/issue states, script selection, independent tone switches, example, clear, copy, speech and methodology navigation.
3. Check keyboard-only use, visible focus, contrast, reduced motion, long/mixed-script content, browser console and page overflow.
4. Fix any concrete failures and rerun the affected checks before removing the BLOCKED/PARTIAL statuses.

No release claim or production deployment claim is made by this branch.

### Follow-up update — stylesheet separation and design regression tests

- Added `src/styles/redesign.css` as a separate design layer and linked it after existing styles on `index.html` and `methodology.html`. This avoids appending another 370-line override block to the existing minified base stylesheet.
- Restored `src/styles/main.css` to the exact content currently on `main`; the converter's base styling and component rules remain untouched.
- Added `tests/browser/design-system.spec.js`: checks WCAG AA contrast (4.5:1 threshold) for core token pairs, confirms the primary action's computed colors, checks equal widths for the three Ukrainian system cards on desktop and their one-column stacking/no overflow at 320/360/390/430 px, and checks that shared tokens load on the methodology page. Run #331 passed the earlier 38-test suite; run #332 then passed the expanded assertions (38 passed, 0 failed). The subsequent documentation-only commit `a4d28ffb88db1cf92641b525ff1122ba3562f4b7` passed run #333.
- Extended `docs/QA-PLAN.md` to register these design-specific browser gates.
- Independent offline calculation of the specified token contrast pairs: ink/paper 16.04:1; muted/paper 5.27:1; accent/paper 8.87:1; white/accent 9.93:1; warning/warning-surface 5.83:1. This validates only those color pairs, not every rendered text element.
- A static brace/quote/comment sanity scan of `src/styles/redesign.css` passed. This is not a standards-compliant CSS parse and does not replace browser execution.
- Latest recorded candidate before the next commit: `97b25b573caeac6b533c19adbc6fbced0c7fdf81`. Re-read the PR head before using this SHA as current; later documentation/metadata commits may change it.


### Visual QA gate — 2026-10-22

- Added root `design-qa.md` with `final result: blocked`. The repository has a written design contract but no pixel-specific source mockup. Local browser access is unavailable due GitHub DNS failure; the available Firecrawl screenshot request could not run because the connected account reported insufficient credits. Code review and color-ratio calculations are not a substitute for visual QA.
- CI run #331, candidate `958d75488fcedb3a5298763a419e081ae16b188a`: all checks completed successfully, including Playwright (38 passed, 0 failed). This predates the expanded mobile-width layout assertions. CI run #332 on code commit `b47e1caa9342fddd1fafed5427328f8a0cb98cca` completed successfully, including the expanded Playwright checks (38 passed, 0 failed). CI run #333 passed on documentation-only commit `a4d28ffb88db1cf92641b525ff1122ba3562f4b7`; CI run #335 also passed all 38 browser tests on later branch head `fe71f0ce042e67af6d9d8d9b01d9a6e8b4602213`. Subsequent commits update only QA/handoff documents, not implementation or tests.
- After this documentation commit, re-read the PR head and verify the latest CI run rather than reusing results from the earlier SHA.


## Repository hygiene and documentation consolidation — 2026-10-23

**Starting main SHA:** 36cb27b3fd4b46b37ed1735269f5ebb3a7b28cc4.  
**Dedicated branch:** chore/repository-hygiene-docs-2026-10-23.

### Task ledger

| ID | Task | Status | Evidence / acceptance |
|---|---|---|---|
| DOC-HYGIENE-001 | Make README a concise entry point and document actual output architecture. | IN_PROGRESS until exact-head CI | README now links to docs/INDEX.md and states that IPA and Ukrainian outputs are parallel; Ukrainian values are looked up from independent CSV columns. |
| DOC-HYGIENE-002 | Establish one documentation index and remove duplicate end-user guide. | IN_PROGRESS until link check | docs/INDEX.md maps canonical docs by purpose; docs/USAGE.md duplicated docs/USER-GUIDE.md and is removed after checking both contents. The IPA limitation remains documented in USER-GUIDE.md. |
| DOC-HYGIENE-003 | Move design QA evidence into the canonical audit area and reconcile stale status text. | IN_PROGRESS until link check | Design QA is moved to docs/audits/current/DESIGN-QA-2026-10-22.md; dated workflow results remain historical and do not prove current branch CI. |
| DOC-HYGIENE-004 | Reconcile QA plan, roadmap and release checklist with current scope. | IN_PROGRESS until exact-head CI | Documents now describe checks and acceptance criteria rather than implying old CI results certify the current SHA. |
| DOC-HYGIENE-005 | Remove only artifacts proven duplicate or misplaced. | IN_PROGRESS until tree check | Remove duplicate docs/USAGE.md and relocate root design-qa.md; retain dated phonetic audits, source ledgers, differential CSV, acoustic scripts, test fixtures, generated map and historical plans because they provide evidence, test coverage, build inputs or decision provenance. |

### Verified facts and invariants

- Current PR disposition (2026-10-23): PR #32 header alignment, PR #33 repository hygiene, PR #34 IPA-keyed adapters, and PR #35 documentation closeout are merged. PR #5 is closed as superseded without merging; its branch is preserved because its proposed index removes the required IPA result and methodology navigation. Earlier mentions of PR #5 as open are historical audit notes.
- src/generated/transcription-map.js is build output regenerated from zh-in-ua.csv, not an obsolete artifact.
- The 403-key UW differential, phonetic source ledger, dated IPA adjudication notes, and research/ipa-acoustic directory are evidence assets; dates and non-runtime status do not make them unused.
- No linguistic mappings, source CSV values, IPA conventions, runtime application code, dependency versions, generated mapping, or deployment configuration are intentionally changed by this documentation cleanup.

### Remaining blockers

1. **IPA adapter boundary:** implemented in merged PR #34. Runtime Ukrainian lookup now uses segmental IPA keys with source provenance and a collision guard. Remaining phonetic evidence work is tracked separately in C2U-IPA-009; the adapter change does not prove every IPA or Ukrainian value correct. Edge-form decision (2026-10-23): `ê` and `yo` now have explicitly documented broad-IPA conventions; `hm` and `hng` are deliberately out of ordinary supported syllable scope until direct phonetic evidence is available.
2. **Source-data rights:** MIT code licensing does not establish rights for every third-party source/dataset.
3. **Manual QA:** automated browser tests do not establish complete screen-reader, physical speech-output, or clipboard-permission behavior.
4. **Uncertainty corpus:** add a stable rare/unresolved-form fixture only when a source-grounded example is available.
5. **Citation metadata:** do not add author/ORCID fields without verified attribution.
6. **Exact-head acceptance:** run the Quality workflow for this branch; historical run #353 is not a substitute.

### Verification record

The GitHub repository interface was used to inspect the current tree, package scripts, README, master/handoff, QA plan, roadmap, release checklist, duplicate user guide and design QA record. No local clone or shell runtime was available, so no local npm command is claimed as executed. Verify internal links and the final branch's Quality workflow before merge.

**Disposition:** documentation/repository-hygiene change only, not a product release. Keep public beta / research preview status.


## IPA-first adapter implementation — 2026-10-23

| ID | Task | Status | Acceptance evidence |
|---|---|---|---|
| C2U-IPA-007 | Inventory audit of IPA key coverage and collisions | DONE_VERIFIED | Quality run #40010524093: 421 aliases, 417 supported keys, 4 unsupported, 0 collision groups; structural finding only, not a phonetic accuracy claim. |
| C2U-IPA-008 | Route Ukrainian output through IPA-keyed adapters | DONE_VERIFIED | PR #34 merged as `21b3e440fa8631a82273802f1880e31c9e8f7135`. Quality run #40012228389 passed 72 tests and all configured gates on the code-identical PR head; exact-main-SHA Quality run #40012724723 passed all configured checks. |
| C2U-IPA-009 | Adjudicate marginal/unsupported forms | DONE_VERIFIED | PR #38 merged as `fba393964757459df4bd6d7c435fe7b99c8b9286`. Quality run [#40019246182](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/40019246182) passed on tested head `bc3d3088f3ef4158b9159a48fb6e80e219b4cc7a`, including unit/integration tests, deterministic inventory audit (421 aliases; exactly 2 unsupported: `hm`, `hng`; zero IPA-key collisions), production build, release constraints, browser regression tests and QA artifacts. `ê → ɛ`; `yo → jɔ` as a stated broad-IPA convention; `hm`/`hng` intentionally unsupported due insufficient phonetic evidence. This closes the implementation task, not narrow-acoustic accuracy or source-image verification of legacy Ukrainian cells. |
| C2U-LIC-010 | Rights for distributed data and third-party map | DONE_VERIFIED | Owner-authorized original CSV; project code remains MIT; bundled `@pinyin-pro/data@1.3.1` map carries the full ISC notice in wheel. This closes the distributed-artifact scope; cited publications are references, not relicensed content. |
| C2U-QA-011 | Manual assistive-technology/device QA | BLOCKED | Screen-reader, physical speech-output and clipboard-permission tests need a real device/browser session. |

The IPA adapter migration retains the Pinyin-keyed CSV as the editable evidence source. Runtime output lookup now uses the segmental IPA key and carries source-row/Pinyin provenance. Unsupported IPA keys remain unresolved. Do not describe this as full linguistic validation; the adapter boundary is an architectural property, while each mapping still needs evidence.


## Cross-engine benchmark work — 2026-10-24

| ID | Task | Status | Acceptance evidence / blocker |
|---|---|---|---|
| C2U-BENCH-001 | Identify public Mandarin G2P and Pinyin→IPA candidates | DONE_VERIFIED (discovery only) | Candidate roles, links and source limitations recorded in `docs/audits/current/CROSS-ENGINE-BENCHMARK-2026-10-24.md`. |
| C2U-BENCH-002 | Separate Pinyin, IPA, and three Ukrainian-system evaluation targets | DONE_VERIFIED (protocol) | Distinct metrics and independent gold-data requirements documented; no combined misleading score. |
| C2U-BENCH-003 | Define source-backed benchmark corpus schema | DONE_VERIFIED (schema only) | `docs/audits/current/CROSS-ENGINE-BENCHMARK-CORPUS-SCHEMA-2026-10-24.csv`; example row is explicitly marked NOT_GOLD and must not be scored. |
| C2U-BENCH-004 | Create hosted, isolated execution path | DONE_VERIFIED (CI infrastructure) | Exact-head run [#40078028959](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/40078028959) passed all three jobs; Node regression tests, `npm run validate:benchmark-corpus`, latency smoke benchmark, runtime manifest and all three artifacts were confirmed. This verifies orchestration, not linguistic accuracy. |
| C2U-BENCH-005 | Execute g2pC on documented examples | BLOCKED (upstream dependency build) | On run [#40078028959](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/40078028959), legacy `pkuseg` native extension compilation failed under Python 3.10 despite `numpy<2`. Workflow emits a `BLOCKED` JSONL artifact; no prediction or score is claimed. Acceptance: a compatible upstream build/runtime or documented source-backed alternative, then successful raw-output capture. |
| C2U-BENCH-006 | Execute g2pW/g2pM on the same held-out corpus | TODO / dependency-gated | Candidate repositories need pinned revisions, verified installation and model-weight setup; then run identical corpus and persist raw outputs/environment manifest. |
| C2U-BENCH-007 | Compare IPA adapters empirically | TODO | Install/pin pinyin-to-ipa, record all candidate outputs, adjudicate target convention, then compute exact match, segmental distance, tone errors and coverage. |
| C2U-BENCH-008 | Independent gold set for the three Ukrainian systems | BLOCKED / evidence-limited | Requires row-level collation against source publications/official tables and data-rights review; current canonical CSV alone is not an independent gold standard. |
| C2U-BENCH-009 | Produce verified comparative leaderboard | TODO | Only after held-out data and all feasible candidates run successfully on the same inputs and the result artifact is checked into the repository. |

**Interpretation guardrail:** no comparative accuracy claim is authorized by source discovery, documented-example smoke tests, or published figures from different test sets. Existing `scripts/benchmark.mjs` remains a latency smoke test, not a cross-engine linguistic benchmark. The hosted workflow reduces the local-runtime blocker but has not yet been validated through a confirmed run of its own workflow; keep public beta / research preview status.


### Exact-head CI verification — 2026-10-24

- Workflow run [#40078028959](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/40078028959) completed with conclusion **success** on commit `6c9ba05993be3ff96467fbbfe3a6c21e907f4cb3`.
- All three jobs succeeded: Node baseline, Python candidate metadata probe, and g2pC blocker-recording job. The g2pC job's success means the failure was captured honestly; it does **not** mean g2pC installed or ran.
- Artifacts confirmed: `node-baseline-and-manifest` (714 bytes), `python-candidate-install-contracts` (10,315 bytes), and `g2pc-documented-example-smoke` (350 bytes). The g2pC artifact records the blocked installation rather than fabricated output.
- Node job verified `npm ci`, `npm test`, `npm run validate:benchmark-corpus`, `npm run benchmark`, manifest generation, and artifact upload.
- Corpus validator was hardened to reject malformed CSV quoting, require VERIFIED held-out rows, and guard against training/development leakage annotations. The validator is exposed as `npm run validate:benchmark-corpus`.
- Empirical comparison remains unperformed: no shared held-out gold set, no g2pW/g2pM predictions, no Pinyin→IPA scored comparison, and no independently sourced Ukrainian accuracy corpus. Keep the research preview status.


### Follow-up CI and validator hardening — 2026-10-24

- Follow-up workflow run [#40078336942](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/40078336942) completed with **success** on `2b596942e6fce55e1c5928b9a41054616432076f`. All three jobs passed: Node baseline, candidate metadata probe, and g2pC blocker capture. Artifacts were present: `node-baseline-and-manifest` (713 bytes), `python-candidate-install-contracts` (10,320 bytes), and `g2pc-documented-example-smoke` (350 bytes).
- The Node job ran `npm ci`, `npm test`, `npm run validate:benchmark-corpus`, and `npm run benchmark`. This is a verified hosted infrastructure check; it is not an accuracy benchmark.
- A subsequent validator review found two edge cases in the stricter layer checks: an empty IPA convention could pass, and Ukrainian rows were at risk of requiring all three systems instead of at least one. Fixed in commit `57bb9c775344cde0c5bdd1cb8d7ac61617a60376`. The workflow's path filter includes the validator, so a new exact-head CI run should execute; its result must be inspected before marking that fix DONE_VERIFIED.
- PR #43 remains stacked on PR #42 and open. The current PR #43 head is `57bb9c775344cde0c5bdd1cb8d7ac61617a60376`; do not merge it independently of its base or retarget it blindly.
- Research status unchanged: no scored g2pW/g2pM outputs, g2pC remains blocked at upstream dependency installation, no held-out gold corpus, and no comparative linguistic accuracy claim.


### Exact-head validation of the layer-specific guardrail fix — 2026-10-24

- Workflow run [#40079129604](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/40079129604) completed with **success** on exact head `57bb9c775344cde0c5bdd1cb8d7ac61617a60376`.
- All three jobs passed: Node regression/corpus/latency baseline; public candidate metadata probe; g2pC blocker capture. Artifacts confirmed: `node-baseline-and-manifest` (713 bytes), `python-candidate-install-contracts` (10,319 bytes), `g2pc-documented-example-smoke` (350 bytes).
- Node job explicitly passed `npm ci`, `npm test`, `npm run validate:benchmark-corpus`, `npm run benchmark`, runtime manifest generation, and artifact upload.
- Validator fix is now **DONE_VERIFIED (structural guardrail only)**: VERIFIED IPA rows must have a non-empty convention other than `not_applicable`; Ukrainian-layer rows may provide one or more system outputs without being forced to populate all three. Existing corpus has no VERIFIED rows, so this verifies the validator's execution path against current data, not every negative/positive edge case in a dedicated unit test.
- g2pC's documented-example step was skipped because installation remains blocked; the job passed by recording the blocker artifact. This is not a model run.
- PR #43 is still open and stacked on PR #42. Latest check reports `mergeable: true`, head `57bb9c775344cde0c5bdd1cb8d7ac61617a60376`; do not merge it separately from its base. No PR was merged.
- Scientific acceptance remains incomplete: no held-out gold corpus, no g2pW/g2pM predictions, no scored IPA-adapter comparison, and no independent three-system Ukrainian gold set. Public beta/research preview remains the appropriate status.


### Validator regression tests — exact-head CI — 2026-10-24

- Added an optional CSV path argument to `scripts/validate-benchmark-corpus.mjs`. Default behavior is unchanged; tests can validate temporary fixtures without mutating the canonical research corpus.
- Added `tests/research-benchmark-validator.test.mjs` with five subprocess-based cases: valid VERIFIED G2P record; reject VERIFIED IPA record without a declared convention; accept a Ukrainian row with one populated system; reject unverified held-out data; reject duplicate case IDs.
- Exact-head workflow run [#40079587766](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/40079587766) completed with **success** on commit `d407175f6c46c9c83106f5fa72ae582a86abb337`. All three jobs passed: Node baseline and environment manifest, Python candidate metadata probe, and g2pC blocker capture.
- Artifacts confirmed: `node-baseline-and-manifest` (712 bytes), `python-candidate-install-contracts` (10,318 bytes), and `g2pc-documented-example-smoke` (350 bytes). The g2pC artifact remains a blocker record, not model predictions.
- Node job includes `npm ci`, `npm test` (which auto-discovers `*.test.mjs` under `tests/`), `npm run validate:benchmark-corpus`, `npm run benchmark`, runtime manifest creation, and artifact upload. Exact-head CI success therefore verifies the new tests ran under the repository test runner; no local shell execution is claimed.
- Status: validator edge-case tests are **DONE_VERIFIED** at the hosted workflow level. The test fixtures are structural guardrail checks, not linguistic validation or gold corpus rows.
- PR #42 remains open. PR #43 remains open and stacked on #42; the connector's latest PR metadata currently reports `mergeable: false` for #43, so do not merge it independently or assume conflict-free status. Inspect the exact current diff/base relationship and resolve only through a safe branch update after the base is reconciled.
- Research readiness remains **PARTIAL / research preview**: no independent held-out gold set, no g2pW/g2pM scored runs, g2pC remains blocked by upstream `pkuseg` native build, no empirical Pinyin→IPA comparison, and no independently collated Ukrainian-system gold data. No accuracy ranking is authorized.


### Strict CSV parsing and expanded validator regression suite — 2026-10-24

- Hardened `scripts/validate-benchmark-corpus.mjs` to reject quotes embedded in unquoted fields and non-delimiter characters after a closing quote; CRLF, CR, LF, and quoted multiline fields are handled explicitly.
- Expanded `tests/research-benchmark-validator.test.mjs` from five to eight cases. New cases cover malformed quote syntax, missing one of the required Ukrainian outputs in an end-to-end gold row, and a held-out row whose license still requires permission.
- Hosted CI run [#40084662959](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/40084662959) completed with **success** against exact head `d627345671f04a0de4ec7221e2a60995fb0a8f13`. The Node job confirmed the regression test step, corpus validator, existing latency smoke benchmark, runtime manifest, and artifact upload all passed. The other two jobs also completed successfully; the g2pC documented-example step was **skipped** because installation remains blocked, and its artifact records the blocker rather than predictions.
- Structural tests still do not establish linguistic truth. The fixture examples are synthetic test inputs and are not corpus rows or evidence for any transcription system.


## Continuation update — 2026-10-25, cross-engine benchmark guardrails and mobile table access

- PR [#42](https://github.com/ClippyFirst/chinese-for-ukrainians/pull/42) merged at `7067a2ab88b032307db628d4f153f3b2807d6145`: documented a fair layered Mandarin benchmark contract, corpus schema, and the separation of Pinyin, broad IPA, and each Ukrainian-target method. This does not provide empirical accuracy evidence.
- PR [#44](https://github.com/ClippyFirst/chinese-for-ukrainians/pull/44) merged at `d1e94e0e7d6dd6c4be8344e5a7376b16ddba449d`: added the isolated research-benchmark workflow, structural corpus validator, and validator tests; wired the validator regression and structural checks into the existing Quality workflow. Exact-head Quality run [40194934010](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/40194934010) passed unit/integration tests, the new validator regression tests, corpus validation, acoustic input guards, production build, deterministic mapping check, conversion smoke benchmark, release checks, and browser regression tests.
- PR [#46](https://github.com/ClippyFirst/chinese-for-ukrainians/pull/46) merged at `58cd2f1dba754172c4e8561d2afe6564516f6440`: made the methodology comparison tables accessible at 320/360/390/430px and added keyboard-scroll Playwright coverage. Exact-head Quality run [40195321277](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/40195321277) passed, including browser regression tests.
- The dedicated `research-benchmark.yml` workflow now includes a `main` push trigger for relevant paths. The available connector only surfaced PR-triggered workflow runs, so the post-merge push-run conclusion and its `node-baseline-and-manifest`, `python-candidate-install-contracts`, and `g2pc-documented-example-smoke` artifacts are **NOT VERIFIED in this pass**. Do not mark that separate runner complete until the run and artifacts are inspected. The g2pC job is designed to emit `BLOCKED` rather than fabricate output if its legacy native dependency fails.
- Research boundary unchanged: benchmark corpus example rows are `NOT_GOLD`; no engine ranking or IPA/Ukrainian accuracy claim is made. Independent, source-backed, rights-reviewed held-out IPA and Ukrainian target gold remain the main scientific blocker.


---

## Current execution snapshot — 2026-11-08

**Snapshot branch:** `main`  
**Snapshot HEAD before this documentation commit:** `91e94b8dd6826927a8e2588a0010bfc1e0bc00ae`  
**Repository state checked:** GitHub repository metadata, recursive main tree, branch list, PR inventory, current README/architecture/data spec/roadmap, package metadata and latest Quality workflow.

### Repository and branch reconciliation

- The repository default branch is `main`; the branch search currently returns only `main`. There are no additional live branches to merge.
- No open pull requests were returned by the repository-scoped PR search.
- PR #50 was merged into main as `91e94b8dd6826927a8e2588a0010bfc1e0bc00ae`; its latest Quality run is [41084676837](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/41084676837).
- PR #48 was explicitly closed without merge because it attempted to put Khmer/Lao/Burmese/Sinhala research into the Chinese repository. Its branch is not present in the current branch list. Do not merge or revive it here; those language projects belong in their respective repositories.
- Historical PRs already merged into main are preserved as commit history. No branch deletion, force-push or blind PR merge was performed.

### Exact-head verification observed

Quality run [41084676837](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/41084676837) completed with conclusion `success` on exact SHA `91e94b8dd6826927a8e2588a0010bfc1e0bc00ae`. The `verify` job passed: dependency installation, unit/integration tests, benchmark corpus validator tests, benchmark corpus validation, Python acoustic-pipeline input guards, production build, generated mapping drift check, conversion benchmark, release constraints, browser installation and browser regression tests.

This is GitHub Actions evidence. A local clone attempt in this environment failed with `Could not resolve host: github.com`; no local npm or pytest execution is claimed. CI's Python step tests only `research/ipa-acoustic/test_measure_formants.py`; it does not mean a Python transcription package exists.

### Corrected current architecture facts

- The browser runtime is JavaScript/Vite and remains static/offline.
- The actual runtime chain is Chinese input → source scanner/script detection → pinned `pinyin-pro` → normalized Pinyin tokens → broad IPA/segmental IPA key → three independent IPA-keyed Ukrainian adapters.
- Root `zh-in-ua.csv` remains the editable canonical source. `src/generated/transcription-map.js` is generated. No Python transcription package, CLI, wheel or PyPI release exists at this snapshot.
- `research/ipa-acoustic/` contains research measurement utilities only; it is not the application engine.
- `package-lock.json` is populated (lockfile v3 with dependency entries); the old note that it is an empty lockfile is superseded. Exact-head CI passed dependency installation. Do not repeat the stale empty-lockfile claim.
- The previous roadmap statement that IPA and Ukrainian outputs are parallel outputs is stale; the IPA-keyed adapter boundary is implemented. The roadmap has been corrected in this update.

### Current task ledger

| ID | Status | Task | Acceptance / evidence |
|---|---|---|---|
| REPO-001 | DONE_VERIFIED | Branch/PR reconciliation | `main` plus retained merged-work branch `feat/python-engine-2026-11-08`; PR #51 merged cleanly; #48 remains closed without merge by scope correction; #50 merged. No open PRs. |
| REPO-002 | DONE_VERIFIED | Exact-head web quality gates | Historical run 41084676837 passed on the earlier baseline. Latest full Quality run 42464642753 passed all five jobs on PR head `2e94cad9279344726d0bf74b35636e303d81d100`, including Node, Python, wheel, clean install, benchmark and browser checks. |
| REPO-003 | DONE_VERIFIED | Canonical documentation structure | Added repository structure guide, Python engine architecture, design spec and implementation plan; README/index/architecture/roadmap linked and reconciled in this commit. |
| REPO-004 | DONE_VERIFIED | Master register/handoff freshness | This register and handoff were reconciled after PR #51 merge `539720a5b9cebcd5f83a011cf107b65f89ae45d2`; latest package Quality evidence is run 42464642753. Subsequent main-branch commits update this register, plan and architecture in place. |
| PY-001 | DONE_VERIFIED | Python engine architecture decision | `docs/PYTHON-ENGINE-ARCHITECTURE.md` and design spec define API, package boundary, dependencies, data and quality gates. |
| PY-002 | DONE_VERIFIED | Implement Python package skeleton and typed API | `python/pyproject.toml`, `python/src/zhua/`, tests; acceptance: clean import/install from built wheel and API contract tests. |
| PY-003 | DONE_VERIFIED | Implement pypinyin pronunciation adapter | Pin pypinyin 0.55.0; test tone-number output, Traditional input, phrase/polyphonic cases and explicit engine differences. Acceptance: reviewed golden fixture; no universal pinyin-pro parity claim. |
| PY-004 | DONE_VERIFIED | Port broad IPA and IPA-keyed Ukrainian adapters | Port current JS IPA behavior and source-row provenance. Acceptance: class-level tests, no collisions, no Pinyin fallback, missing/unsupported cases preserved. |
| PY-005 | DONE_VERIFIED | Package canonical CSV deterministically | Generate package-data copy from root CSV. Acceptance: byte-identical drift check and wheel includes data; no second editable CSV. |
| PY-006 | DONE_VERIFIED | Add CLI and cross-runtime fixtures | `chuktrans` stdin/file/JSON behavior; reviewed parity/difference classifications. Acceptance: CLI clean-env smoke tests and golden fixture. |
| PY-007 | DONE_VERIFIED | Add Python CI and wheel verification | Supported Python matrix, pytest, sdist/wheel build, archive inspection, clean wheel install and CLI smoke test; existing JS gates remain green. |
| PY-008 | BLOCKED | Final PyPI distribution name | CI probe on 2026-11-08 received HTTP 404 / `NO_PUBLIC_PROJECT_JSON` for both `chinese-ukrainian-transcription` and `chuktrans`. This is not proof either name is claimable or reserved. Owner must select a final name and verify claimability immediately before publishing. |
| PY-009 | DEFERRED | OpenCC dependency decision | Core first release does not require OpenCC because pypinyin documents Traditional support. Optional script-normalization extra remains deferred until alignment behavior is tested. Prefer evaluating `opencc-py` over the older alpha `opencc-python-reimplemented`; no dependency added. |
| PY-010 | DONE_VERIFIED | Package/data licensing scope | Owner confirmed original CSV authorship and authorizes inclusion; root MIT applies to code only; full ISC notice for bundled script map included in wheel. Evidence: `docs/LICENSE-AND-DATA-PROVENANCE.md`, `python/THIRD_PARTY_NOTICES.md`, PR #52, wheel archive. |
| PY-011 | DONE_VERIFIED | Automatic script classification | JS and Python share the generated pinned character map; simplified/traditional/mixed/undetermined classification is covered by a seven-case shared fixture; source text is never rewritten. |
| PY-012 | DONE_VERIFIED | Cross-runtime golden expansion | 12 shared cases assert Pinyin, broad IPA and all three Ukrainian systems in both runtimes; six lexical cases carry Han Dian references; `銀行` uses a narrow source-backed pypinyin phrase override. |
| PY-013 | DONE_VERIFIED | Automated accessibility regression | 61 Playwright tests pass, including accessible names, ARIA references, landmarks, live regions, keyboard operations and 200% text resize/no horizontal overflow. |
| PY-014 | BLOCKED | Manual assistive-technology QA | Physical NVDA/JAWS/VoiceOver/TalkBack and device/speech-output checks require human-operated devices; automated browser coverage is not a substitute. |

### Dependency evidence and limits

- pypinyin PyPI page reports version 0.55.0, MIT licensing, and Traditional/phrase/heteronym/tone support. The implementation uses its tone-number API; this adapter does not request connected-speech tone sandhi and treats output as lexical/citation-form.
- OpenCC remains optional and deferred: the alpha accepts Traditional input directly via pypinyin and does not rewrite source text. Revisit only if full script classification/normalization becomes a separately scoped requirement.
- pypinyin and current pinyin-pro are separate G2P engines. Identical Chinese input does not imply identical phrase/heteronym resolution. Any parity fixture must be curated and must label known engine differences rather than forcing false gold values.

### External repository patterns adopted (not copied)

- `unlazy`: acceptance ledger, runnable gates, exact evidence and re-verification.
- `ui-ux-pro-max-skill`: canonical source versus generated/synchronized artifacts and drift checks.
- `obra/superpowers`: design → plan → test-first implementation → verification.
- `mattpocock/skills`: focused workflows with explicit scope and triggers.
- `ponytail`: proportionate tests and explicit disclosure of skipped checks.

### Remaining blockers and next executable work

1. Implement the Python package in `python/` according to the linked plan. This session cannot clone the repository because outbound GitHub DNS resolution fails; therefore local TDD RED/GREEN, wheel inspection and pytest are unavailable here. Do not mark Python implementation complete based on this design documentation.
2. Verify the candidate PyPI distribution name via the live registry before finalizing metadata; no package name is reserved.
3. Build and test the package in a working Python environment, then add Python CI to the existing Quality workflow.
4. Continue source-by-source rights review and manual device/screen-reader QA. The current CI pass does not satisfy those manual gates.

**Release posture:** the web app remains public beta / research preview. The repository is not yet Python-package-ready or fully release-ready. No PyPI publication, release tag or DOI was created.


### Final documentation verification — 2026-11-08

- Verified documentation commit: `2b8ee41a986b393b7e56b8925fb3c77cc9183049`.
- Exact-head Quality workflow [42462895243](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/42462895243) completed successfully. The `verify` job passed dependency installation, unit/integration tests, benchmark corpus validator tests, benchmark corpus validation, Python acoustic input guards, production build, generated mapping drift, conversion benchmark, release constraints, browser installation and Playwright browser regressions.
- Exact-head Pages deployment [42462895229](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/42462895229) completed successfully.
- Documentation link validation: 31/31 relative links in `docs/INDEX.md` and 17/17 relative links in `README.md` resolve in the commit tree.
- The Quality workflow's Python step still covers only `research/ipa-acoustic/test_measure_formants.py`; it does not test a Python transcription engine, which remains unimplemented.
- No local test command was run: the local clone failed with `Could not resolve host: github.com`. CI is the actual code/test evidence for the verified commit.
- The next implementation blocker is a Python-enabled environment for TDD, wheel build/inspection, clean-install tests and the Python CI matrix. PyPI name verification and source-data licensing review remain separate publication gates.

**Documentation-only follow-up:** the subsequent commit that records this evidence changes only the master register and handoff; it does not change application code, data, scripts, workflows or tests. The exact tested implementation/documentation snapshot remains `2b8ee41a986b393b7e56b8925fb3c77cc9183049`.


## Python engine implementation — 2026-11-08

**Working branch:** `feat/python-engine-2026-11-08`  
**PR:** [#51 — offline Python transcription package and cross-runtime golden tests](https://github.com/ClippyFirst/chinese-for-ukrainians/pull/51)  
**PR head at initial CI dispatch:** `f21b01a98af9a3fd0ba0a2522193b5b7e39a8156`  
**Base:** `main` at `b5f21c206516c162cbd9413039b7c0b448f8b2d1`.

### Implementation state

- `python/pyproject.toml`: PEP 621 package, Python >=3.10, pinned `pypinyin==0.55.0`, `chuktrans` console entry point.
- `python/src/zhua/`: typed result dataclasses, `convert()`, `transcribe()`, `transcribe_all()`, Unicode source scanner, Pinyin normalizer, broad IPA adapter, IPA-keyed CSV map loader, tone rendering and CLI.
- `python/src/zhua/data/zh-in-ua.csv`: packaged copy of canonical root CSV. `scripts/generate-mappings.mjs` now regenerates both JS mappings and this package data.
- `python/tests/fixtures/cross_runtime_golden.json`: six exact-parity Pinyin examples; both Node and pytest suites read the same fixture. This does not imply universal pypinyin/pinyin-pro parity.
- `.github/workflows/quality.yml`: wheel build, isolated venv install, import and CLI smoke test from `/tmp`, Python 3.10–3.13 matrix, Python tests, existing JS and browser gates.
- README, architecture, index, implementation plan and this handoff updated.

### Status ledger

| Area | Status | Evidence / acceptance |
|---|---|---|
| Package/API/CLI implementation | PARTIAL | Source files committed to PR #51; exact-head tests pending |
| IPA-first Ukrainian mapping | PARTIAL | CSV-derived maps use segmental IPA keys; missing cells and unsupported IPA remain unresolved; exact tests pending |
| Shared cross-runtime golden cases | PARTIAL | Both runtimes consume same fixture; exact CI run pending |
| Package-data generation | PARTIAL | Generator and packaged copy committed; CI byte-drift test pending |
| Wheel and clean install | TODO | CI job builds wheel and installs into isolated environment outside checkout; no pass claimed yet |
| Python 3.10–3.13 | TODO | Matrix dispatched; results pending |
| PyPI publication | DEFERRED | Not requested; distribution-name availability and metadata still provisional |
| Data reuse rights | BLOCKED for publication | Source-specific rights have not been fully verified; wheel build is not publication permission |
| Automatic script classification | DONE_VERIFIED | Shared map classifies distinctive Simplified, Traditional, mixed and undetermined cases in JS and Python; source text is never rewritten; shared fixture parity passes |
| Universal engine parity | DEFERRED | 12 curated exact-parity cases pass, including six externally sourced lexical cases and one narrow source-backed Traditional phrase override. Universal equivalence outside the fixture is not claimed. |
| Manual assistive-technology QA | BLOCKED | Automated browser regression is verified (61 tests), but physical screen-reader/device and real speech-output QA require human-operated devices. |

### Verification boundary

The execution environment cannot resolve `github.com` for local clone, so no local pytest, local wheel build, or local clean-install result is claimed. GitHub Actions run [42463805036](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/42463805036) was queued/in progress when this entry was written; verify all five jobs on the exact latest PR head before marking any CI acceptance as `DONE_VERIFIED`.

**Release posture:** Python package implementation is in review and not yet verified by completed CI. No PyPI publish, tag or release was created. Web product remains public beta / research preview.


### CI failure analysis and corrective change — 2026-11-08

The first implementation CI run [42463805036](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/42463805036) failed after a successful wheel build and install. The failure exposed a real IPA-port defect: the Python port returned the initial-only fragment x for unsupported hm/hng, whereas the JS adapter returns an empty result when the final is unsupported. This also caused false IPA-key collisions during map construction. The port now returns unresolved for any unsupported final, matching src/app/ipa.js; regression assertions cover both interjections.

The same failed run proved that the wheel was buildable and that zhua/data/zh-in-ua.csv was included in the wheel archive, but import smoke testing then stopped at the collision. This is **not** a clean-install pass. The workflow was also strengthened to build both sdist and wheel and inspect the wheel's package-data members before installation.

Latest CI status must be read from the latest PR-head run. Do not use the failed first run as evidence of a passing package.


## Python engine — final verified state, 2026-11-08

**Status: DONE_VERIFIED — merged to main.**

- **Starting main SHA:** `b5f21c206516c162cbd9413039b7c0b448f8b2d1`.
- **Implementation branch:** `feat/python-engine-2026-11-08`.
- **PR:** [#51](https://github.com/ClippyFirst/chinese-for-ukrainians/pull/51), squash-merged after all checks passed.
- **Merge commit:** `539720a5b9cebcd5f83a011cf107b65f89ae45d2`.
- **Exact verified PR head:** `2e94cad9279344726d0bf74b35636e303d81d100`.
- **Quality run:** [42464642753](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/42464642753) — all five jobs passed.

### Acceptance evidence

| Gate | Result |
|---|---|
| Python 3.10 | PASS — 10 pytest tests |
| Python 3.11 | PASS — 10 pytest tests |
| Python 3.12 | PASS — 10 pytest tests |
| Python 3.13 | PASS — 10 pytest tests |
| sdist and pure-Python wheel build | PASS |
| Wheel archive includes package code, LICENSE notice and canonical CSV | PASS |
| Isolated virtualenv install from wheel | PASS |
| Import and CLI JSON smoke test from `/tmp`, outside checkout | PASS |
| Canonical CSV generation and byte-drift check | PASS |
| Shared JS/Python golden tests: Pinyin, IPA, all three UA systems | PASS |
| JavaScript unit/integration suite | PASS |
| Benchmark validator, corpus checks, acoustic input guards | PASS |
| Production build, generated mapping drift, conversion benchmark, release constraints | PASS |
| Chromium/WebKit browser regression suite | PASS |

The Python package test suite currently contains 10 tests and passed on every supported Python version. The full workflow also ran `npm ci`, `npm run generate:data`, `python -m build python`, clean-wheel installation and the existing repository checks.

### Built artifacts

- Wheel: `chinese_ukrainian_transcription-0.1.0-py3-none-any.whl` — SHA-256 `d02adbb13d806cb461a330c4e4a5b0edd0dd7e0862b2619c61e3e6960db98c9d`.
- Source distribution: `chinese_ukrainian_transcription-0.1.0.tar.gz` — SHA-256 `03e98a363e1deb1ae5863b02b453b78f52df395f2bd41c906e10134e2a78dc95`.
- CI artifact: `zhua-python-distributions`, artifact ID `13610504221`, uploaded from the successful run.

### Remaining boundaries

- **Do not publish to PyPI yet.** Source-specific rights for the bundled canonical CSV have not been fully verified. The wheel is a build/verification artifact, not permission to redistribute the dataset.
- PyPI distribution-name availability has not been verified; the current project name is provisional.
- `script="auto"` currently reports `undetermined`; the package accepts Simplified and Traditional input but does not claim full script classification/normalization.
- Exact pypinyin/pinyin-pro parity is claimed only for the six reviewed golden examples; polyphonic names and unlisted vocabulary remain engine-dependent.
- Manual screen-reader, keyboard-only, mobile and zoom QA remains a separate repository-wide TODO.

**Release posture:** the Python alpha package is implementation- and CI-verified, but public package publication remains blocked by data-rights review. The wider project remains a research preview/public beta, not fully release-ready.


## Follow-up implementation — script detection, parity and accessibility (2026-11-08)

**Implementation branch:** `feat/script-detection-and-accessibility-2026-11-08`; [PR #52](https://github.com/ClippyFirst/chinese-for-ukrainians/pull/52) merged.

- CSV ownership: the repository owner confirms `zh-in-ua.csv` is their original work and authorizes its inclusion. The earlier source-rights publication blocker is removed for this CSV. Root MIT remains the code license; the owner has not been forced to license the CSV under MIT. See [updated scope note](../../LICENSE-AND-DATA-PROVENANCE.md).
- Third-party script map: generator now emits a package JSON from pinned `@pinyin-pro/data@1.3.1`; the Python wheel packages it and includes the upstream ISC notice in `python/THIRD_PARTY_NOTICES.md`.
- Automatic script detection: Python now shares the browser's character-variant map and reports `simplified`, `traditional`, `mixed`, or `undetermined`. Shared-only text remains undetermined. Source text is never rewritten. Tests share a seven-case detection fixture and verify generated map parity.
- Cross-runtime golden coverage: extended from 6 to 12 cases. Six additional cases (银行, 銀行, 重庆, 音乐, 长大, 中国农业银行) carry independent Han Dian lexical references; the common fixture checks Pinyin and broad IPA in both runtimes and compares all three Ukrainian outputs between runtimes. These are scoped cases, not universal parity or accuracy claims.
- Accessibility automation: added browser regression checks for programmatic names, landmarks, live-region metadata, keyboard operation, and 200% text resize/no horizontal overflow. Existing keyboard/mobile tests remain.
- PyPI name: CI directly queried PyPI. Both candidates returned HTTP 404 / no public project JSON. This does not prove claimability or reservation; keep name selection BLOCKED until owner chooses and performs a final claimability check. No release is published.
- Manual accessibility: PARTIAL. Automated checks are added; actual screen-reader/assistive-technology, physical speech-output and device QA still require a human-operated device session.

Acceptance on exact PR head `5fadfcbf8c07b52375e2575b24b16fd8365f8c11`: generator drift check, Node suite, 12-case cross-runtime suite, 14 Python tests on 3.10–3.13, wheel/sdist build, wheel inspection (including CSV, script map, phrase overrides and full ISC notice), isolated clean install/import/CLI smoke test, and 61 browser tests including the new accessibility spec. Quality run [42466148142](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/42466148142) passed all five jobs after retrying a transient Python 3.10 setup failure.


## Final follow-up verification — 2026-11-08 (supersedes earlier snapshot notes)

- **PR #52:** merged by squash. Merge commit: `941d4f2c485e8503df7fcd7b1472bab846f90cd8`.
- **Exact tested PR head:** `5fadfcbf8c07b52375e2575b24b16fd8365f8c11`.
- **Quality run:** [42466148142](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/42466148142), final conclusion SUCCESS. All five jobs passed; Python 3.10 initially failed during `actions/setup-python`, then the failed job was rerun and passed.
- **Python:** 14/14 tests on each of Python 3.10, 3.11, 3.12 and 3.13.
- **Browser:** 61/61 Playwright tests passed, including accessible names, landmarks, ARIA references, live regions, keyboard interactions and 200% text resize.
- **Build/install:** deterministic generated maps; wheel and sdist built; wheel archive inspection passed for `zhua` code, canonical CSV, shared script map, pronunciation override JSON, project LICENSE and full upstream ISC notice; clean virtualenv installation, import from `/tmp` and `chuktrans --json` passed.
- **Cross-runtime:** 12 shared Pinyin/IPA cases and all three Ukrainian outputs passed between JS and Python. One narrow source-backed phrase override handles Traditional `銀行`; this does not establish universal engine parity.
- **Script detection:** shared dictionary and seven-case fixture pass for simplified, traditional, mixed and undetermined; source is not normalized.
- **CSV ownership:** owner confirms original authorship and authorizes inclusion. The CSV remains owner-controlled; project MIT applies to code, not automatically to the CSV.
- **Third-party notice:** `@pinyin-pro/data@1.3.1` script map is bundled with its complete ISC notice.
- **PyPI diagnostic:** both `chinese-ukrainian-transcription` and `chuktrans` returned HTTP 404 / no public project JSON at the time of CI. This is not proof of claimability or reservation; final name selection remains BLOCKED pending maintainer decision and final registry check.
- **Manual accessibility:** automated checks pass; physical screen-reader, assistive-technology and device QA remains BLOCKED pending a real device session.

### Final artifacts

- Wheel SHA-256: `5f881ed7c3d2b6175a43cd93f2ad004924938ecb2ba0cae1d4d1f8e93b112dde`.
- sdist SHA-256: `9817bb130cf81b649a8111d711c24abf66d92c36b3793b51a7e689efc305cb78`.
- CI distribution artifact: `zhua-python-distributions`, ID `13611357984`.
- Visual QA screenshots artifact: `redesign-visual-qa`, ID `13611981526`.

**Release posture:** Python alpha is implementation-, build-, clean-install- and CI-verified, but not published. Do not publish until the owner chooses a final PyPI name and performs the final name-claimability check. The wider web product remains public beta / research preview; manual assistive-technology QA and independent linguistic gold-corpus research remain open.

The exact main documentation head `15c1c201e271c696a440091692806d48592a25e3` also passed Quality run `42466483248` and Pages run `42466483269`.


## Continuation — sdist reproducibility and remaining research gates (2026-11-08)

### PR #53: source distribution test reproducibility

- [PR #53](https://github.com/ClippyFirst/chinese-for-ukrainians/pull/53) merged to main as `7baad88eb2d8a17b6563968dcb99ea7ffbef8d46`.
- Exact tested PR head: `1ddcd190ec7598cf22ea0e447b4cb475d7b914fc`.
- Quality run [42482289127](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/42482289127) completed SUCCESS; all five jobs passed.
- Four Python versions (3.10–3.13) passed. The workflow builds the sdist, verifies test and fixture inclusion, extracts it into a clean directory, installs its test extra in a fresh virtual environment, and runs pytest from the extracted source tree. The full verify job also passed.
- Change: `python/MANIFEST.in` includes Python tests and JSON fixtures; fixture lookup is now relative to the test package; repository-only canonical CSV byte comparison is conditional on the checkout being present, while packaged-data validation always runs.

### Remaining gates classified

| Gate | Status | Current evidence / acceptance |
|---|---|---|
| Manual screen-reader and physical-device QA | BLOCKED | Protocol added at `docs/ACCESSIBILITY-MANUAL-QA-PROTOCOL.md`. NVDA, VoiceOver, TalkBack, keyboard-only, actual clipboard, mobile speech output and zoom still require human-operated devices. No manual pass is claimed. |
| PyPI distribution name | BLOCKED | Preferred recommendation is `chinese-ukrainian-transcription`; `chuktrans` remains CLI name. Earlier anonymous JSON 404 responses do not prove claimability. Requires maintainer confirmation and authenticated PyPI claimability check. No publication authorized or performed. |
| Independent Pinyin gold corpus | PARTIAL | Ten Han Dian lexical examples are source-backed smoke cases only. A representative locked held-out corpus, reviewer/adjudication metadata and separate development partition remain TODO. |
| Independent broad-IPA gold | TODO / evidence-limited | 403 UW inventory is a notation/source snapshot, not universal phonetic truth. Exact target variety, transcription depth and class-specific evidence must be adjudicated. Audio is not an absolute prerequisite, but evidence must support the exact output convention. |
| Independent Ukrainian gold | TODO / evidence-limited | Canonical CSV supports reproduction/coverage only. Each method requires row-level collation against its primary publication/table, independent review and rights/reuse notes. |
| Cross-engine accuracy ranking | BLOCKED | No accuracy percentage or winner until layer-specific held-out gold partitions and reproducible model environments/raw predictions exist. |

See `docs/audits/current/OPEN-RESEARCH-GATES-2026-11-08.md` for the corpus contract, PyPI recommendation/acceptance steps and detailed gate boundaries.

**Current posture:** source distribution and wheel build/test reproducibility are now CI-verified. Python alpha remains unpublished. The wider product remains a public beta/research preview, not research-complete or release-ready. The only way to close manual QA is a real device session; the owner must confirm the public PyPI name; independent linguistic gold requires source-by-source collation and review.


## Continuation — independent Pinyin lexical smoke expansion (2026-11-08)

- Branch: research/expand-independent-pinyin-gold-2026-11-08, based on main d1dc38628bc1d86c4c420245c52c4105b7874f8c.
- Preserved the existing research/accessibility-gold-corpus-pypi-2026-11-08 branch unchanged; it is 3 commits ahead and 1 behind main and contains overlapping historical documentation, so it was not reused or merged blindly.
- Added four source-linked Han Dian lexical cases (重复, 重量, 方便, 快乐) to the existing independent Pinyin fixture; total 10. Added an explicit fixture-size assertion in the existing test.
- Sources and scoped status are recorded in OPEN-RESEARCH-GATES-2026-11-08.md.
- This is a Pinyin G2P smoke-corpus expansion only. It is not an independently adjudicated held-out corpus, does not establish statistical accuracy, and supplies no independent IPA/Ukrainian gold labels.
- Verification: source entries checked against their Han Dian lexical pages; hosted Quality workflow must pass on the exact PR head before this code change is marked DONE_VERIFIED. Local clone/test execution remains unavailable in this environment because DNS resolution for github.com failed.
- Remaining genuine gates: larger phenomenon-balanced corpus with separate development/held-out/challenge partitions; independent broad-IPA and per-method Ukrainian adjudication; human screen-reader/device QA; maintainer decision and authenticated PyPI claimability check.


## One-pass continuation — Pinyin smoke expansion and benchmark source audit (2026-11-08)

- Starting main SHA: `d1dc38628bc1d86c4c420245c52c4105b7874f8c`.
- PR [#55](https://github.com/ClippyFirst/chinese-for-ukrainians/pull/55) expanded the source-linked Han Dian Pinyin fixture from 6 to 10 and added a fixture-size regression assertion. It was merged after exact Quality run [42488650345](https://github.com/ClippyFirst/chinese-for-ukrainians/actions/runs/42488650345) completed successfully on head `8ddd4e7cf43409e550552281ed7a6922d75b0eaf`. Merge commit: `49a5083076edafd71877824b3694bf0fba34f9e2`.
- Successful exact-run gates: Python 3.10–3.13, Python tests, JS unit/integration, benchmark corpus validator tests, benchmark structure/scoring guards, acoustic input guards, production build, generated mapping determinism, conversion performance benchmark, release constraints, browser regression tests and artifact steps. Workflow run conclusion: success.
- Preserved current architecture and all pre-existing data. The four added cases are Pinyin lexical smoke evidence only; they do not validate IPA/Ukrainian outputs or constitute representative gold.
- New source audit: `MANDARIN-BENCHMARK-SOURCE-AUDIT-2026-11-08.md`. CPP/g2pM and CVTE-Poly are benchmark candidates; AISHELL-3 is a possible Apache-2.0 phrase-level Pinyin source, pending archive-level verification. CVTE-Poly data license was not verified; no external data copied.
- Current open gates: locked balanced G2P gold set; independently supported IPA targets; independent row-by-row collation of each Ukrainian method; same-corpus execution of g2pW/g2pM/g2pC; human screen-reader and physical-device QA; authenticated PyPI claimability/name decision.
- Local clone/test execution remained unavailable in this environment due DNS resolution failure for github.com. Exact hosted Quality run supplies CI evidence for PR #55, not a substitute for independent linguistic review.
- Current main SHA at merge: `49a5083076edafd71877824b3694bf0fba34f9e2`. This follow-up research branch is based on that merge commit; its own final SHA and PR Quality status must be recorded after review.

---

## Batch administrative archive continuation — 2026-12-26

**Scope:** bring the Mandarin batch runner into parity with the optimized Cantonese runner without changing the Mandarin pronunciation engine, IPA adapter, three independent Ukrainian mappings, source provenance, or output contract.

**Starting point:** default branch `main` at `bdd124141446ee69c2d7a6ef06ced01212193893`. Reused existing open PR [#58](https://github.com/ClippyFirst/Chinese-Ukrainian-Phonetic-System/pull/58) and its dedicated branch `data/admin-2022-batch-transcription`; no new branch or duplicate PR was created. The branch was 19 commits ahead and 0 behind at initial inspection; at final check it is 24 commits ahead and 0 behind. PR remains open and unmerged.

### Task ledger

| Task | Status | Result / evidence | Remaining acceptance |
|---|---|---|---|
| Preserve the existing Mandarin scanner, supported formats, optional readers, CLI entry point, and provenance contract | DONE_VERIFIED | Existing `python/src/zhua/batch_admin.py`, `scripts/batch_mandarin_admin.py`, `python/pyproject.toml`, and synthetic archive tests were reused; no second runner or parallel engine was introduced. | None for this scope. |
| Remove full-result accumulation | DONE_VERIFIED | CSV and JSONL rows are now serialized inside the source-row iteration; the prior `rows = []` result accumulator is absent. Fixed `ROW_FIELDS` preserves a stable CSV schema. | Measure peak RAM on the real archive. |
| Reuse exact duplicate Mandarin inputs | DONE_VERIFIED | `@lru_cache(maxsize=8192)` caches serialized results; `transcribe()` JSON-decodes a fresh object per call so token/issue structures are not shared. Tests cover one conversion for repeated input, object isolation, and cache metrics. | Observe hit/miss ratios on the real archive. |
| Bound archive hashing and parse XML-family files incrementally | DONE_VERIFIED | SHA-256 uses 1 MiB reads; XML/KML/GML/OSM use `ElementTree.iterparse` and clear processed elements. Dedicated regression tests cover both paths. | Large real-file performance remains unmeasured. |
| Correct cache-stat output/manifest contract | DONE_VERIFIED | CLI and manifest consistently use `transcription_cache_misses`, `duplicate_transcriptions_reused`, and `transcription_cache_max_entries`; regression test verifies CLI output. The stale `unique_texts_transcribed` key is absent from the runner. | None for the key mismatch. |
| Python verification | DONE_VERIFIED | Quality run [51936554619](https://github.com/ClippyFirst/Chinese-Ukrainian-Phonetic-System/actions/runs/51936554619), exact PR head `6622f2652f4f264eea4d8f56767d207778a8b7f9): Python 3.10, 3.11, 3.12 and 3.13 matrix jobs each report 23 passed. The verify job also passed wheel build/install, sdist build/test, and the package test step (22 passed in that job's checkout). | No local run: this environment cannot resolve github.com for clone. |
| Full repository quality workflow | BLOCKED / pre-existing baseline failure | The verify job stopped at `npm test`; the same two failures occur on the exact base `main` SHA `bdd124141446ee69c2d7a6ef06ced01212193893` (Quality run `51846311887`). Failing tests: `methodology page is a static, linked, source-aware page` and `methodology examples match the canonical CSV columns`. Benchmark, production build, release checks and browser steps were skipped after this failure. Do not attribute these failures to the batch-runner changes. | Repair or separately reconcile the two existing methodology-page tests, then rerun the full workflow. |
| Process the real administrative archive | IN_PROGRESS | User reports a local run processed 3,271,240 source fields before the old CLI summary raised a stale-key `KeyError`; that earlier implementation retained all result rows in memory. The optimized code has synthetic/CI evidence only. | User must run the updated branch on the real archive and inspect `complete`, `errors`, `skipped_files`, record count, cache metrics, output sizes and available RAM. |
| Fully stream every input format | DEFERRED | The current optimization intentionally mirrors the successful Cantonese design. Individual text files are still loaded before parsing; JSON/GeoJSON are materialized as complete objects. ZIP members are extracted to temporary disk. | Revisit only if a real individual input file causes memory pressure; then add streaming CSV/TSV/TXT/JSONL readers and a streaming JSON strategy with format-specific tests. |

### Implementation details and limits

- Output files remain `mandarin_transcribed.csv`, `mandarin_transcribed.jsonl`, and `mandarin_manifest.json` under `output/admin-batch/`.
- Pinyin, IPA, Kirnosova, Kirnosova–Tsisar and NANU outputs remain generated by the existing Mandarin `zhua.convert()` engine. No phonetic mappings or linguistic claims were changed.
- The bounded cache stores at most 8,192 serialized result values. Cache misses may include recomputation after eviction; they are deliberately not named “unique texts”.
- Streaming output removes the need to retain millions of transcription result dictionaries, but it does not make all input parsing streaming. Temporary extraction requires enough disk space for the expanded archive.
- No performance percentage or RAM reduction is claimed: no benchmark or peak-memory measurement on the real archive was available.
- The final tested branch head for the latest run is `6622f2652f4f264eea4d8f56767d207778a8b7f9`. Subsequent PR description edits do not change that code SHA.

### Commands and verification evidence

- Local `git clone` was attempted but failed because this runtime could not resolve `github.com`; no local pytest or benchmark command is claimed.
- Hosted CI: [Quality run 51936554619](https://github.com/ClippyFirst/Chinese-Ukrainian-Phonetic-System/actions/runs/51936554619). Python matrix: 23/23 on Python 3.10–3.13. Wheel and sdist build/install/test steps passed. Full workflow conclusion is failure solely at the JavaScript test step described above; later gates were skipped.
- Baseline comparison: [Quality run 51846311887](https://github.com/ClippyFirst/Chinese-Ukrainian-Phonetic-System/actions/runs/51846311887) on the unchanged base `main` SHA fails the same two methodology tests (83 pass, 2 fail), confirming the blocker predates this PR.
- The real 12 GB archive has not been reprocessed by this environment. Synthetic tests are not dataset-level acceptance evidence.

### Next action

Fetch and switch the local checkout to `data/admin-2022-batch-transcription`, pull the latest head, reinstall the editable optional extra, and run the script once against the existing archive. Do not repeat the full transcription if the output files and manifest from the earlier run are already complete; the old exception occurred in the final CLI print stage, after `process_archive()` had written its outputs. The optimized runner is a separate rerun only if the user wants to regenerate outputs with the bounded-memory writer and cache metrics.
