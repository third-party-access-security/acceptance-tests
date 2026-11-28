# Changelog

## v0.1-review.12 — 2026-11-28

Content for first-time readers and the project page. No requirement, case or
rule changed.

- Standards follow-up, after an independent re-read of the sources: TPA-8 AU-11
  maps to CIS Safeguard 8.10, not 8.1 (the source cell is the number 8.1 shown
  as 8.10); the CPSF row cited for SC-07 (TPA-6) and 03.05.12 (TPA-7) is
  CPS.PR.DS-02, not DS-01; TPA-7 no longer lists 03.07.05 or CPS.PR.PS-10, which
  come from MA-4, not from its own controls; TPA-4 CPS.PR.AA-02 also cites AC-12,
  adding IEC 62443-3-3 SR 1.2 and SR 1.10; TPA-6 CPS.DE.CM-01 adds SR 5.2 (printed
  "SR 5,2" in the source). No mark changed. The standards map's hover text now
  says "has a counterpart" instead of "covers", says the listed references are
  for all of an item's controls, and labels the METI and SCS columns as our
  reading.
- Standards follow-up: TPA-10 now lists the nine CPSF 1.1 (draft) rows that cite
  its supporting controls (AC-2, AC-3, AC-5, AC-6 and their SP 800-171r3
  requirements), with the IEC 62443 references those rows give. Its CPSF and
  both IEC 62443 marks change from – to ◐, as the published rule requires; the
  rows reflect only generic access controls, not human gating of agent actions.
- Site follow-up: links to other sites (the repository, sources, public
  cases, the license) now open in a new tab with rel="noopener noreferrer".
  Two checks cover this (54 total). Pages only; no specification text changed.
- Site follow-up: a site icon (site/favicon.svg, a visitor badge on a lanyard in
  the band navy and tag yellow) and a theme color on every page.
- Site follow-up: link-preview tags (Open Graph and Twitter card) and a
  canonical URL on every page, plus site/og.png, rendered by
  tools/make_og_image.py. One more check (55 total).
- STANDARDS.md and standards/crosswalk.yaml: for each item, the controls in
  ISO/IEC 27001:2022, SP 800-171r3, CSF 2.0, CIS Controls v8.1, CPSF 1.1 (draft), IEC 62443-2-1:2024
  and 62443-3-3:2013 (as cited by CPSF), the METI factory guideline checklist and
  the SCS 3/4-star criteria that a core-test PASS is evidence for, and where those
  frameworks stop. Built from official crosswalks (S23-S25, S28) except the METI
  factory and SCS columns, which are the project's reading (S26, S27). The
  standards map page and a summary table show, per framework, whether it has a
  counterpart for the item's primary control (filled), only for related or
  generic controls (half) or none (dash); counts were dropped because a high
  count read as strong coverage. No requirement, case or rule changed.
  One more check (56 total).
- Blank core-test checklist, site/checklist.xlsx and site/checklist.pdf: the
  22 core cases (20 base, 2 OT overlay) with what to try, when the case passes
  and what it needs, plus empty fields for result, evidence and notes. Built
  from the case definitions by tools/build_checklist.py and linked from the
  home page and every item page. It holds no results. One more check (57
  total); openpyxl and reportlab added to requirements.txt.
- Public cases: TPA-3 lists the 2015 Ukrainian grid attack (CISA alert
  IR-ALERT-H-16-056-01). No government, court or legislative record was found
  for TPA-9 or TPA-10; OPEN_QUESTIONS.md item 14 records the search and a TPA-10
  candidate that the source rule does not admit.
- examples/openssh-lab: three more core cases run, with a second target and a
  second security domain on the host. TPA-002.02 passed; TPA-005.03 and
  TPA-006.05 failed. Ten cases ran in all: three passed, seven failed.
- Site deployment: deploy/worker.js (the Worker that serves
  thirdpartyaccess.org from one pinned commit) and a workflow that deploys it on
  every push to main that changes site/. It needs two repository secrets; see
  deploy/README.md. One more check (58 total): the Worker serves every file in
  site/.

- TOP10.md: each item now carries an illustrative example, labeled as invented
  and not a reported incident, and a summary of its core tests. The test
  summaries are generated from the case definitions, so they cannot drift.
- Public reports: seven items now list one or two public cases of their
  failure (field `public_cases`), from government advisories, court records and
  legislative records. No victim, vendor or product is named. TPA-3, TPA-9 and
  TPA-10 have none yet. Shown in TOP10.md, on each item page under "Real
  incidents" and as a "Has happened" badge on each overview tile that has
  one. No count is shown: the number reflects what has been found so far, not
  how often the failure happens. Neutral colors, so the badge does not read as
  a warning or a severity. Red is kept for illustrative failures and failed tests.
  SOURCES.md adds S20.
- Further reading: each item names two or three sources to read next (field
  `further_reading`, IDs from SOURCES.md), shown on each item page and in
  TOP10.md. SOURCES.md adds S21 and S22.
- GLOSSARY.md: working definitions of 22 terms, also shown as site/glossary.html.
- site/print.html: all ten items on one page with print styles, for printing
  or saving as PDF from the browser.
- examples/openssh-lab: an example run of seven core cases against a small
  lab of two sshd instances and a user certificate authority on one host.
  Two passed and five failed; nine were not run, each with its reason. The
  script, results and server logs are included. It is labeled as an example
  of applying the suite, not an assessment of the software. The site shows
  each lab result beside its test and links the run from the draft notice.
- QUICKSTART.md: a first-hour guide for one access path.
- RELATED.md: how this draft relates to three other published lists, compared
  by item title and stated scope only. SOURCES.md adds S18 and S19 with what
  was and was not read.
- tools/build_site.py and site/index.html: a self-contained page for
  thirdpartyaccess.org, generated from the same data as TOP10.md. It shows a
  diagram of the access path with each item pinned to the stage where it
  fails (new item field `stage`), then one tile per item showing only its
  number, pictogram, title, question and stage. Each item also has
  its own page (site/tpa-1.html to tpa-10.html): the question, where on the
  path it fails, an illustrative failure beside what good looks like, the OT
  note, each core test as "try" and "passes when", and the controls, ATT&CK
  techniques, requirements and industry sources it draws on. site/mapping.html
  shows the ten items against SP 800-53 control families and ATT&CK
  techniques. All pages are generated from the repository data. No scripts,
  cookies or trackers.
- tools/validate_definitions.py: every page in site/ must match what the
  builder produces, and site/ may hold no other file; each public case needs a
  year, a publisher, an https link and a summary; every further-reading ID must
  exist in SOURCES.md. Five more checks (52 total).
- OPEN_QUESTIONS.md: questions added on the related-list mappings and on the
  illustrative examples.

## v0.1-review.11 — 2026-11-28

Preparation for publishing as an unreviewed draft. No requirement, case or
rule changed.

- README.md opens with an unreviewed-draft notice.
- CONTRIBUTING.md: how to comment, what happens to a comment, disclosure and
  the license terms for contributions.
- OPEN_QUESTIONS.md: the points where the draft is weakest or undecided.
- review/REVIEW_SHEET.md: a structured sheet for reviewing core case
  selection, the basis register and the OT overlay.
- MAINTAINERS.md: the sole maintainer and their affiliation with a supplier
  of access products. The employer's name is not yet published and no second
  decision-maker is named; both are listed as open.
- .github/ISSUE_TEMPLATE/comment.md: issue template for comments.
- GOVERNANCE.md rewritten for a one-maintainer draft. It now states the seven
  commitments that apply today and lists what is not set yet. Removed as
  commitments: the 14-day notice, 30-day rounds and two-round minimum, the
  two-reviewer minimum, the requirement to publish each maintainer's employer,
  and the rule that a supplier-affiliated person does not decide alone. Kept:
  published dispositions, affiliation disclosure, marking of conflicted
  decisions, labeling rules, no ranking without data, no product promotion.
- tools/validate_definitions.py: README must carry the unreviewed-draft
  notice while GOVERNANCE.md records no independent review; MAINTAINERS.md
  must exist; the review sheet must list exactly the current core cases.
- verification/test_validator_rules.py: three more checks (47 total).

## v0.1-review.10 — 2026-11-28

License selection. No requirement, case or rule changed.

- License selected: CC BY 4.0 for the specification (every .md file and the
  YAML under definitions/ and profiles/), Apache-2.0 for the code. LICENSE and
  LICENSE-CODE added with the official texts; LICENSE-options.md removed.
- Copyright holder named in README.md and NOTICE. The name is the author's
  statement; nobody independent has confirmed entitlement to grant the licenses.
- NOTICE added with the MITRE ATT&CK license and copyright designation, which
  MITRE requires in any copy. Technique names and IDs were already in use
  without it.
- tools/validate_definitions.py: once a license is recorded as selected, both
  license files must hold the selected texts, README must name both licenses,
  NOTICE must carry the ATT&CK designation and the copyright holder must be
  named.
- verification/test_validator_rules.py: three more checks (44 total).
- BASIS.md: reuse terms of cited sources other than ATT&CK listed as not
  reviewed.

## v0.1-review.9 — 2026-11-28

Consistency fix and tooling. No requirement, case or rule changed.

- README.md: the closing section still said the name was undecided and listed
  three earlier candidates, contradicting the title and GOVERNANCE.md. Replaced
  with the selected names and a plain statement that no license is selected.
- tools/validate_definitions.py: new status check. Every version label must
  match the newest CHANGELOG entry; README must not call the name undecided
  once GOVERNANCE.md records it as selected; the LICENSE file, the GOVERNANCE.md
  gate row and the README license statement must agree. The check matches these
  specific statements only and does not read prose for other contradictions.
- verification/test_validator_rules.py: five checks for the new rule (41 total).
- GOVERNANCE.md: release-gate column header changed from "Review.5 status" to
  "Current status".

## v0.1-review.8 — 2026-11-28

Status only. No requirement, case or rule changed.

- thirdpartyaccess.org registered on 2026-11-27. The site is not live yet.

## v0.1-review.7 — 2026-11-22

Project home only. No requirement, case or rule changed.

- Project home set to thirdpartyaccess.org (not yet live).
- GOVERNANCE.md: project home and ownership rules (who holds the domain and
  repository organization, transfer to a neutral host, no product promotion on
  the project site).

## v0.1-review.6 — 2026-11-22

Naming only. No requirement, case or rule changed.

- The list is named "Third-Party Access Security Top 10" and the suite
  "Third-Party Access Security Acceptance Tests". Item and case IDs keep the
  TPA prefix.
- README states how the scope differs from third-party risk management and
  from access-product categories.

## v0.1-review.5 — 2026-11-21

Governance and tooling. No requirement or case changed.

- GOVERNANCE.md: public comment process (announcement, comment rounds, published
  dispositions, data call and survey before ranking the Top 10, conflict-of-
  interest disclosure) and labeling rules that separate "core cases passed"
  from a full-profile claim. Release-gate table updated.
- tools/validate_manifest.py: rejects unfilled fields, unverified routes and
  unset, non-numeric, negative or unbounded parameter values. This closes the
  gap that a manifest could declare an "unlimited" value.
- BASIS.md: baseline status of each cited control. Several cited enhancements
  are in no SP 800-53B baseline and are marked as project selections.
- S13: CIP-005-7 R2 Parts 2.4-2.5 and R3 Parts 3.1-3.2 checked against the
  standard itself.

## v0.1-review.4 — 2026-11-20

Adds an entry point, an OT overlay and a basis register. One case was added
(98 cases); no existing case changed its pass criteria.

- TOP10.md: ten risks, one question each and two core cases per item, rendered
  from profiles/top10-core.yaml. Items are numbered, not ranked.
- BASIS.md: every run-manifest parameter is tied to an organization-defined
  parameter of a cited control or marked as a test-method parameter, with a
  basis class (S, T or P). The suite publishes no values; published example
  values from sector sources are listed as informative.
- Core selection rule C1-C6, derived from the selection criteria of a public
  cross-sector goal set (S12). The validator enforces C1-C3.
- OT_OVERLAY.md: OT-1 to OT-8 state how base requirements are met and tested in
  OT. The overlay adds no requirement ID and removes none.
- New case TPA-007.07 (OT-2): advance notice to local operations, and their
  ability to see and disconnect an external session.
- New parameter I_drill (emergency-route test interval, OT-5) and the
  `ot_overlay_manifest` field in the run manifest.
- SOURCES.md: S10-S17 added (threat vocabulary, sector standards and government
  good-practice guidance).
- Validator: core-selection, parameter-basis and overlay checks;
  verification/test_validator_rules.py checks that those rules reject broken
  input.

## v0.1-review.3 — 2026-11-16

Corrections from an independent review of review.2. Case IDs and the 97-case
count are unchanged; eight cases changed their pass criteria.

- P07: defined an independent approver (asset-owner appointed, outside the
  requester's supplier organization unless delegated, not the agent's owner,
  scoped to the domain). TPA-004.03 and TPA-012.01 now probe enrolled peers,
  supplier managers, other-domain approvers and agent owners.
- P13: new privileged work may proceed through a pre-approved, tamper-evident,
  capacity-bounded alternate evidence path (SP 800-53 AU-5(4)). TPA-011.06 tests
  emergency work with and without that path.
- P14: added supplier notice within N_notify and affiliation re-attestation every
  I_attest (SP 800-53 PS-7(d)). TPA-010.02 records event, notice and
  enforcement times and includes an unreported departure.
- P21: external input stops at grant end, revocation or stop on interactive
  protocols; completion is done by the named local party, with E_finish only for
  non-compromise events. TPA-005.03 tests post-event input.
- P22: route inventory must be reconciled with independent discovery evidence,
  including the access-service provider's own access (TPA-002.06).
- TPA-008.05 now maps to P10; TPA-008 covers P10 and P11.
- TPA-012.08 and the executable approval check compare execution-record target
  and operation with the observed effect.
- Executable examples: wait T_OBSERVE_SECONDS before final effect checks; accept
  lazy connect handles when execution is denied; probe enrolled non-approvers;
  call an optional recover() hook; report NotRun/timeout/connection errors as
  NOT_RUN. Added four broken mocks and two safe implementations to verification.
- Added N_notify, I_attest, E_finish, approver roster, route discovery sources,
  alternate evidence path and supplier notification terms to the run manifest.
- Pinned S06 locators to section 6.2.10 and Appendix F; added AC-3(2), AU-5(4),
  PS-4, PS-7 and SA-9(2) to the traceability basis.

review.2 results must be retested for TPA-002.06, TPA-004.03, TPA-005.03,
TPA-008.05, TPA-010.02, TPA-011.06, TPA-012.01 and TPA-012.08 before being reported
as review.3 results.

## v0.1-review.2 — 2026-11-13

- Added 22 explicit policy requirements, BASE-HUMAN and AGENT-HUMAN-GATED profiles,
  an OT overlay and mandatory run prerequisites.
- Expanded the existing 15 stable IDs to 97 identified cases covering changed
  principals/scope, direct paths, recovery, expiry, cache/failover, audit failure,
  credential reuse, delegation, concurrency and safe interruption.
- Added source/derivation distinctions, a reverse threat coverage register,
  applicability rules and a transparent independent-review/adoption process.
- Strengthened the two executable examples with different-principal approval
  reuse, unaffected-user positive controls and old session/grant revival checks.
- Accepted safe cached-success retry responses by verifying effects instead of
  requiring every replay response to be a denial.
- Invalidated mock grants and sessions on revocation without destroying their
  audit identity. Added ten deliberately broken mocks for regression verification.
- Preserved the distinction between specified manual cases, automated subsets,
  mock results and real deployment evidence.

This is a breaking acceptance-criteria revision of the original draft.
Original results must not be relabeled as review.2 results without retesting.
