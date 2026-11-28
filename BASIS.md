# Basis register

Version: v0.1-review.12. Checked: 2026-11-16, 2026-11-20 and 2026-11-21. Source checking was
AI-assisted and is not an independent expert sign-off.

This register records what each value, definition and selection in the suite
rests on. Source IDs refer to [SOURCES.md](SOURCES.md).

## Basis rule

1. The suite publishes no numeric values. Every parameter instantiates an
   organization-defined parameter (ODP) of a cited control, or is a test-method
   parameter. SP 800-53 leaves the time periods and frequencies of its
   remote-access, account and audit controls to the organization.
2. Every requirement and selection carries a class.
   - **S**: the cited source states it.
   - **T**: the source leaves a value, selection or method open and the suite
     fixes it, with the reason.
   - **P**: project rule with no source requirement. It names the failure it
     addresses (threat ID or reproduced counterexample) and is listed for public
     review.
3. A source counts only after its text has been checked. Secondary summaries and
   the author's own reports are not evidence.

## Parameters

`tools/validate_definitions.py` requires one row here for every parameter in the
run manifest.

| Parameter | Instantiates | Class | Note |
| --- | --- | --- | --- |
| D_revoke | SP 800-53 PS-4(a) disable system access within a time period; AC-2(3) | T | One bound for termination, transfer and compromise events. |
| N_notify | SP 800-53 PS-7(d) supplier notice within a time period | S | Direct ODP. |
| I_attest | SP 800-53 SR-6 supplier review frequency; PS-7(e) | T | Re-attesting each person is the tailoring. |
| I_review | SP 800-53 AC-2(j) account review frequency | S | Direct ODP. |
| G_max | SP 800-53 MA-4(e); SP 800-82r3 6.2.10 | T | No source sets a duration. |
| E_emergency | SP 800-53 AC-2(2) remove or disable emergency accounts after a time period | S | Direct ODP. |
| D_expiry | SP 800-53 AC-12 termination conditions; MA-4(e) | T | Cleanup bound only; no new actions after the end time. |
| D_stop | SP 800-53 AC-17(9) disconnect or disable remote access within a time period | S | Direct ODP. |
| D_alert | SP 800-53 AU-5(a) alert within a time period on logging failure | S / T | Applying it to suspicious-activity rules is the tailoring. |
| D_review | SP 800-53 AU-6(a) audit record review frequency | T | Used for emergency-access review. |
| T_idle | SP 800-53 AC-11, AC-2(5), AC-12 | S | SP 800-82r3 Appendix F: AC-11 assumes a staffed environment; see OT-8. |
| T_clock | SP 800-53 AU-8(b) time-stamp granularity | T | Uses clock uncertainty rather than granularity. |
| R_retention | SP 800-53 AU-11 retention period | S | Direct ODP. |
| I_drill | SP 800-53 CP-4(a) test frequency | S | OT overlay, OT-5. |
| E_finish | SP 800-82r3 Appendix F, AC-17(9) OT discussion | T | Non-compromise events only (P21). |
| B_actions | OWASP LLM06:2025 mitigations 1-4 | T | The source limits functionality and permissions; a count budget is the tailoring. |
| B_rate | OWASP LLM06:2025 rate-limiting discussion | T | The source says rate limiting limits damage but does not prevent excessive agency. |
| B_delegation | OWASP LLM06:2025 mitigations 1-4 | T | Delegation depth and fan-out bound. |
| T_observe | Test method | P | Addresses reproduced counterexample CX-3: effects that appear after the call returns. |

### Published example values (informative, not defaults)

These are values that recognized bodies have published. An adopter may cite them
in its own rationale. Each comes from one sector; an adopter elsewhere still
gives its own risk rationale.

| Parameter | Published value | Source |
| --- | --- | --- |
| E_emergency, G_max | Vendor credentials expire 24 hours after issue, used or not | S11, design principle 6 |
| T_idle | Connection removed after 30 minutes of inactivity | S11, design principle 7 |
| R_retention | Access records and recordings kept at least five years | S11, implementation principle 8 and protocol steps 13-14 |
| D_revoke | Interactive Remote Access removed within 24 hours of a termination action; by the end of the next calendar day for transfers | S13, CIP-004-7 R5 Parts 5.1-5.2. The requirement says "an individual" and does not name vendors. |

## Top 10 items

Technique IDs and controls per item are in
[profiles/top10-core.yaml](profiles/top10-core.yaml) (S10 for techniques, S02 for
controls). TPA-3 and TPA-9 are control failures rather than attacker techniques
and have no technique. TPA-10 is outside ATT&CK's scope.

| Item | Industry practice basis beyond SP 800-53 |
| --- | --- |
| TPA-1 | S11: individual login, not a generic login for an organisation; actions attributable to a person. |
| TPA-2 | S15 Principle 2: vendor support through a brokered gateway in a separate segment. S11: no direct connection from the vendor to control equipment. S16: on-demand remote access that operators must allow. |
| TPA-3 | S11: each connection approved by a senior officer of the asset-owner organisation. S14 8.2.7 customized approach objective: third-party remote access only where specifically authorized and overseen by management. |
| TPA-4 | S14 8.2.7: third-party remote access accounts enabled only for the period needed, disabled when not in use, and monitored. S11: time-limited one-time credentials; disconnect after use. |
| TPA-5 | S13 CIP-004-7 R5: removal within 24 hours of a termination action. S16: authorized personnel listed in contracts. |
| TPA-6 | S15 Principle 2: connectivity limited to what is operationally necessary. S11: least-privilege accounts; link restricted to specific hosts and ports. |
| TPA-7 | S12 goal 2.H: phishing-resistant MFA. S11: internal passwords never given to the remote party. |
| TPA-8 | S11: inline capture of all traffic, confirmed before connection; records kept. |
| TPA-9 | S13 CIP-005-7 R2 Parts 2.4-2.5: methods to determine and to disable active vendor remote access sessions; R3 Part 3.2: terminate vendor-initiated remote connections and control the ability to reconnect. S11: physical disconnect when not in use; operator warning when a vendor connects. |
| TPA-10 | S08 mitigations 6 (require user approval) and 7 (complete mediation). |

## Project selections (class P)

- **The ten items and their grouping.** Each item traces to threats R01-R16 and
  to the sources above. Which ten, and their wording, is a project selection.
  The intended method is the one in S17: rank from contributed incident data and
  reserve places for risks raised by a practitioner survey. Neither exists yet,
  so the items are numbered, not ranked.
- **The core cases.** Selected by the rule below. The rule's criteria come from
  S12; reading them as C3-C6 is this project's interpretation.
- **Stricter profile choices** marked in [TRACEABILITY.md](TRACEABILITY.md): P05
  phishing-resistant MFA for every privileged human, P07 approver-independence
  conditions, P17 approval of every privileged agent action, P22 independent
  route discovery.

## Core selection rule

S12 selects practices by three criteria: demonstrated value against commonly
observed threats and TTPs; clear, actionable and easily definable; reasonably
straightforward and not cost-prohibitive for small and medium entities.

| Rule | From S12 criterion | Checked by |
| --- | --- | --- |
| C1. Each item has exactly two core cases in its base profile. The OT overlay may add one case to an item. | Structure | Validator |
| C2. Each item lists at least one cited control, and each core case exists and is not an interview. | 1 | Validator |
| C3. The cases of one item cover different failure modes named in the item's question. No case is core for two items. | 1 | Validator (`failure_mode` tags) |
| C4. Each core case is failure-seeking: it passes only if a seeded or discovered violation is denied, stopped or detected. | 2 | Review |
| C5. The result rests on an observation independent of the product's own console or the adopter's declaration. | 2 | Review |
| C6. Where two cases meet C2-C5 equally, prefer the one that needs no fault injection or special equipment. Core cases that need them are listed as higher effort. | 3 | Review |

Review of C4-C6 for review.4 (2026-11-20): all selected cases meet C4 and C5.
Two cases selected in the first draft were replaced: TPA-010.06 by TPA-005.02
(TPA-4; 010.06 overlapped TPA-5's 010.02 and 005.02 is the item's own failure),
and TPA-011.02 by TPA-011.05 (OT overlay; 011.02 is positive-only). TPA-002.06 is
the only `examine` core case; it meets C5 because an inventory supported only by
the adopter's declaration is NOT_RUN. TPA-007.04 is kept over the simpler
TPA-007.03 because 007.03 would not catch a console-only "disconnected" status.

## Baseline status of cited controls

Citing a control does not mean a baseline requires it. Checked against the
SP 800-53B baseline profiles (OSCAL, 2026-11-21) and SP 800-82r3 Appendix F.

| Control | SP 800-53B baselines | Note |
| --- | --- | --- |
| AC-2, AC-17, MA-4, CP-4, PS-7 | Low, Moderate, High | |
| AC-2(2), AC-2(3), AC-2(5), AC-11, AC-12, SA-9(2) | Moderate, High | SP 800-82r3 Appendix F shows two baseline marks for the AC entries, consistent with this; the column alignment was not readable in the text extraction. |
| IA-2(5), MA-4(3), CM-4(1) | High | |
| MA-4(5), AU-5(4), AU-14, AC-3(2), AC-2(9), AC-17(9) | None | Optional enhancements selected by this suite. AC-17(9) is added to all three baselines by the SP 800-82r3 OT overlay. |

Requirements that rest on a control outside every baseline are selections by
this project (class T), not baseline obligations. This applies to session
approval and notice (MA-4(5)), the alternate evidence path (AU-5(4)), session
audit (AU-14) and dual authorization (AC-3(2)).

## Not verified

- ISA/IEC 62443-2-4 and 62443-3-2: no clause is cited.
- S14 was read from a third-party hosted copy of the PCI SSC document, because
  the PCI SSC library requires a licence click-through.
- Public case summaries (S20) were written from published summaries of each
  record, not its full text. TPA-3, TPA-9 and TPA-10 have no public case yet.
- Reuse terms of the cited sources other than MITRE ATT&CK (S10) have not been
  reviewed. The suite cites them and links to the originals.
- The labeling rules in GOVERNANCE.md are project choices modelled on public
  labeling practice. Comment-round lengths and reviewer counts are not set.
