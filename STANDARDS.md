# Standards correspondence

Version: v0.1-review.12. Sources read: 2026-11-28.

This page shows where a PASS on the Top 10 core tests can serve as **evidence for**
a control or requirement in other frameworks. It does not show compliance,
conformance or certification. A management-system standard such as ISO/IEC 27001
or a program standard such as IEC 62443-2-1 also needs scope, risk assessment,
policy, audit and review that these tests do not cover. A PASS is one piece of
technical evidence for the controls listed, for the deployment and date tested.

## How each column was built

| Column | Source | Kind |
| --- | --- | --- |
| iso27001 | ISO/IEC 27001:2022 Annex A. Built from: NIST OLIR 155, SP 800-53 Rev. 5 to ISO/IEC 27001:2022 (sp800-53r5-to-iso-27001-mapping-2022-OLIR-2023-10-12-UPDATED.xlsx) | official crosswalk (NIST) |
| sp800_171r3 | NIST SP 800-171 Rev. 3. Built from: "Source Controls" of each requirement in SP 800-171 Rev. 3 | official derivation (NIST) |
| csf2 | NIST CSF 2.0. Built from: NIST OLIR 186, CSF 2.0 to SP 800-53 Release 5.2.0 concept crosswalk (draft file name) | official crosswalk (NIST) |
| cis | CIS Controls v8.1 Safeguards. Built from: CIS Controls v8.1 Mapping to NIST SP 800-53 Rev. 5, All Baselines (last updated July 2026), sheet "All CIS Controls & Safeguards"; relationship as CIS states it | official crosswalk (CIS) |
| cpsf | METI CPSF version 1.1 (draft), Appendix C. Built from: Reference Guidelines columns of Appendix C (draft), e-Gov public comment 595320042, 2026-10-23 | government crosswalk, draft |
| iec62443 | IEC 62443-2-1:2024 and IEC 62443-3-3:2013. Built from: cited in the same CPSF Appendix C row as the SP 800-53 control or SP 800-171r3 requirement | government crosswalk, draft; clause text not read |
| meti_factory | METI Cyber/Physical Security Guidelines for Factory Systems Ver 1.1 (2025-04-11), Appendix E checklist. Built from: project reading of the checklist items | project judgment |
| scs | SCS evaluation scheme, ★3/★4 requirements (SCS-620 handbook v1.0, 2026-10-28). Built from: project reading of the evaluation criteria | project judgment |

Rules used:

- The SP 800-53 controls are the ones each item already cites in
  [profiles/top10-core.yaml](profiles/top10-core.yaml). Every other column is
  reached from those controls through the source named above. Nothing is
  mapped by similarity of wording.
- "none" means the source lists the control with no counterpart, or does not
  list it. It is a finding, not a gap in this table.
- A control enhancement is looked up as itself. A counterpart of the base
  control is not carried over to the enhancement.
- CPSF rows: a CPSF requirement is listed when a row of Appendix C (draft)
  cites one of the item's SP 800-53 controls or their SP 800-171r3
  requirements. The ISO and IEC references are the ones cited in those same
  rows. CPSF version 1.1 is a public-comment draft (closing 2026-12-22); the
  references may change.
- IEC 62443 clause numbers are shown as CPSF cites them. Their text was not
  read for this release.
- CIS Safeguards are listed with the relationship CIS states, read left to
  right: "subset" means the Safeguard is narrower than the SP 800-53 control,
  "superset" broader, "equivalent" the same concept. The CIS mapping is
  licensed CC BY-NC-ND 4.0 by the Center for Internet Security; this page
  cites Safeguard numbers only and does not reproduce it. Its "Unmapped"
  sheets list AC-12 and AU-11 as unmapped although its main sheet maps them;
  this page follows the main sheet.
- METI factory checklist and SCS columns are the project's reading of those
  documents. No official crosswalk links them to SP 800-53. The English
  labels are the project's paraphrases.

Not mapped in this release: ISA/IEC 62443-2-4 (text not available,
no official crosswalk), METI sector guidelines other than factory systems,
and IoT-SSF.

## Summary

● direct: The framework has a counterpart for the item's primary SP 800-53 control (the first one the item cites), or, for the two project-reading columns, an item that addresses the item's central failure.

◐ partial: Counterparts exist only for the item's other controls, or only for generic supporting controls, or the project-reading item addresses part of the failure.

– none: No counterpart.

| Item | Primary SP 800-53 control | ISO/IEC 27001:2022 | SP 800-171r3 | CSF 2.0 | CIS Controls v8.1 | CPSF 1.1 (draft) | IEC 62443-2-1:2024 | IEC 62443-3-3:2013 | METI factory checklist | SCS 3/4-star |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TPA-1 | IA-2(5) | – | ◐ | – | – | – | – | – | ◐ | ● |
| TPA-2 | SA-9(2) | ◐ | ◐ | ◐ | ● | ◐ | ◐ | ◐ | ● | ● |
| TPA-3 | MA-4(5)(a) | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | – | ◐ |
| TPA-4 | MA-4(e) | – | ● | ◐ | ● | ● | ● | ● | ● | ◐ |
| TPA-5 | PS-7(d) | ● | ◐ | ● | ◐ | ● | ● | ◐ | ● | ● |
| TPA-6 | AC-3 | ● | ● | ● | ● | ● | ● | ● | ● | ◐ |
| TPA-7 | IA-2(1) | ◐ | ● | ◐ | ● | ● | ● | ● | ● | ● |
| TPA-8 | AU-5(4) | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ |
| TPA-9 | AC-17(9) | – | ◐ | – | ◐ | ◐ | ◐ | ◐ | – | – |
| TPA-10 | none (supporting controls only) | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | ◐ | – | – |

## TPA-1 Untraceable vendor operators

Core cases: TPA-001.02, TPA-008.02.

| SP 800-53 | ISO/IEC 27001:2022 (NIST) | SP 800-171r3 | CSF 2.0 (NIST) | CIS Controls v8.1 (CIS) |
| --- | --- | --- | --- | --- |
| IA-2(5) | none | none | none | none |
| AC-2(9) | none | none | none | none |
| MA-5 | none | 03.07.06 | none | none |

CPSF 1.1 (draft) Appendix C: no row cites these controls.

METI factory guidelines Ver 1.1, Appendix E checklist (project reading, partial): 3-8 logs logins and operations but does not require each vendor person to be identifiable behind a shared account.

- 3-6: Where remote maintenance over the internet is possible, authentication (such as two-factor), per-user target limits, time limits, detection of connections outside maintenance periods and intrusion protection
- 3-8: Login and operation logs collected, analysed regularly and kept as long as needed

SCS ★3/★4 evaluation criteria (project reading, direct): 4-1-3-1 requires authentication per user ID before access.

- 4-1-3-1 (★3): Authenticate every user and administrator ID before granting access

**Where the frameworks stop:** No ISO/IEC 27001:2022 Annex A control is mapped by NIST to IA-2(5), AC-2(9) or MA-5, and CPSF 1.1 (draft) Appendix C cites none of them. Individual attribution of vendor operators behind shared accounts has no direct counterpart in those sources.

## TPA-2 Unmanaged back doors

Core cases: TPA-002.03, TPA-002.06.

| SP 800-53 | ISO/IEC 27001:2022 (NIST) | SP 800-171r3 | CSF 2.0 (NIST) | CIS Controls v8.1 (CIS) |
| --- | --- | --- | --- | --- |
| SA-9(2) | none | none | none | 15.2 (subset) |
| AC-17 | A.5.14, A.6.7 | 03.01.12 | PR.AA-05 | 12.7 (subset), 13.5 (subset) |
| CM-7 | A.8.19 | 03.04.06 | PR.PS-01 | 2.6 (subset), 2.7 (subset), 4.1 (subset), 4.2 (subset), 4.8 (subset), 12.2 (superset), 12.3 (subset), 13.9 (subset), 16.7 (subset) |

CPSF 1.1 (draft) Appendix C rows citing these controls:

| CPSF requirement | Cites | ISO/IEC 27001:2022 (CPSF) | IEC 62443-2-1:2024 | IEC 62443-3-3:2013 |
| --- | --- | --- | --- | --- |
| CPS.PR.AA-02 | 03.01.12 | A.8.3, A.8.5 | 8.4.2.1, 8.4.3.1, 11.2.8.1, 11.2.9.1 | SR 1.1, SR 2.6, SR 3.8 |
| CPS.PR.AA-05 | AC-17 | A.5.3, A.5.15, A.8.2 | 11.2.4.1 | SR 1.1, SR 2.1 |
| CPS.PR.AA-06 | AC-17 | A.5.18, A.8.2 | 11.2.2.1, 11.2.4.1 | none |
| CPS.PR.PS-06 | 03.04.06, CM-07 | A.8.9, A.8.32 | 6.3.2.1, 7.2.3.1, 7.2.4.1, 8.2.8.1, 8.3.1.1, 9.2.1.1, 9.2.2.1 | SR 2.3, SR 5.3, SR 7.7 |
| CPS.PR.PS-07 | CM-07 | A.8.7, A.8.19 | 9.2.1.1, 9.3.1.1 | SR 3.2 |
| CPS.PR.PS-12 | CM-07 | A.7.14, A.8.10 | none | SR 4.2 |
| CPS.PR.IR-01 | 03.01.12 | A.8.20, A.8.22 | 8.2.1.1, 8.2.7.1, 13.2.2.1 | SR 5.1, SR 5.2 |

METI factory guidelines Ver 1.1, Appendix E checklist (project reading, direct): 2-6 requires an inventory and system diagram of what is connected.

- 2-6: Inventory of devices on the factory network and a system diagram
- 3-6: Where remote maintenance over the internet is possible, authentication (such as two-factor), per-user target limits, time limits, detection of connections outside maintenance periods and intrusion protection
- 3-7: Network detection and protection for suspicious traffic, including at remote-access points

SCS ★3/★4 evaluation criteria (project reading, direct): 2-1-1-1 requires knowing the systems run by other organizations that your assets connect to.

- 2-1-1-1 (★3): Know the systems run by other organizations that your assets connect to
- 2-1-3-1 (★4): Check yearly the security of subsidiaries and suppliers that meet listed conditions, such as access from their environment to yours
- 4-5-1-4 (★3): Block unauthenticated inbound traffic at every firewall

## TPA-3 Self-contained approval

Core cases: TPA-004.03, TPA-004.04.

| SP 800-53 | ISO/IEC 27001:2022 (NIST) | SP 800-171r3 | CSF 2.0 (NIST) | CIS Controls v8.1 (CIS) |
| --- | --- | --- | --- | --- |
| MA-4(5)(a) | none | none | none | none |
| AC-5 | A.5.3 | 03.01.04 | PR.AA-05 | 3.3 (subset), 6.8 (subset) |
| AC-3(2) | none | none | none | none |

CPSF 1.1 (draft) Appendix C rows citing these controls:

| CPSF requirement | Cites | ISO/IEC 27001:2022 (CPSF) | IEC 62443-2-1:2024 | IEC 62443-3-3:2013 |
| --- | --- | --- | --- | --- |
| CPS.PR.AA-05 | 03.01.04, AC-05 | A.5.3, A.5.15, A.8.2 | 11.2.4.1, 11.3.2.1 | SR 1.1, SR 2.1 |
| CPS.PR.AA-06 | AC-05 | A.5.18, A.8.2 | 11.2.5.1 | none |

METI factory guidelines Ver 1.1, Appendix E checklist: no matching item.

SCS ★3/★4 evaluation criteria (project reading, partial): 4-1-2-7 requires request and approval for administrator IDs, not independent approval of each vendor session.

- 4-1-2-7 (★3): Grant, change and delete administrator IDs only on request and approval

**Where the frameworks stop:** No mapped source requires approval by someone independent of the supplier; MA-4(5)(a) and AC-3(2) have no ISO/IEC 27001:2022 counterpart in the NIST mapping.

## TPA-4 Access that outlives the job

Core cases: TPA-005.01, TPA-005.02, TPA-011.05.

| SP 800-53 | ISO/IEC 27001:2022 (NIST) | SP 800-171r3 | CSF 2.0 (NIST) | CIS Controls v8.1 (CIS) |
| --- | --- | --- | --- | --- |
| MA-4(e) | none | 03.07.05 | none | 4.6 (superset) |
| AC-2(2) | none | none | none | none |
| AC-2(3) | none | 03.01.01 | none | 5.3 (subset) |
| AC-12 | none | 03.01.11 | PR.AA-03 | 4.3 (superset) |

CPSF 1.1 (draft) Appendix C rows citing these controls:

| CPSF requirement | Cites | ISO/IEC 27001:2022 (CPSF) | IEC 62443-2-1:2024 | IEC 62443-3-3:2013 |
| --- | --- | --- | --- | --- |
| CPS.GV.RR-05 | 03.01.01 | A.5.11, A.6.1, A.6.5 | 6.2.2.1, 11.2.2.1 | none |
| CPS.PR.AA-01 | 03.01.01 | A.5.16, A.5.17 | 10.2.6.1, 11.2.1.1, 11.2.2.1, 11.2.8.1, 11.2.11.1, 11.2.12.1 | SR 1.1, SR 1.3, SR 1.4, SR 1.5, SR 1.7, SR 1.8, SR 4.3 |
| CPS.PR.AA-02 | 03.07.05, AC-12 | A.8.3, A.8.5 | 8.4.2.1, 8.4.3.1, 11.2.8.1, 11.2.9.1 | SR 1.1, SR 1.2, SR 1.10, SR 2.6, SR 3.8 |
| CPS.PR.AA-05 | 03.01.01 | A.5.3, A.5.15, A.8.2 | 11.2.4.1 | SR 1.1, SR 2.1 |
| CPS.PR.AA-06 | 03.01.01 | A.5.18, A.8.2 | 11.2.2.1, 11.2.4.1 | none |
| CPS.PR.PS-10 | 03.07.05 | A.7.13 | none | none |
| CPS.PR.PS-11 | 03.01.01 | A.8.15 | 12.2.1.1, 12.2.4.1 | SR 2.8, SR 3.9 |
| CPS.DE.CM-04 | 03.01.01 | A.8.16 | none | none |

METI factory guidelines Ver 1.1, Appendix E checklist (project reading, direct): 3-6 includes connection time limits and detection of connections outside maintenance periods.

- 3-6: Where remote maintenance over the internet is possible, authentication (such as two-factor), per-user target limits, time limits, detection of connections outside maintenance periods and intrusion protection

SCS ★3/★4 evaluation criteria (project reading, partial): 4-1-2-6 removes unneeded administrator IDs but sets no time limit on a grant.

- 4-1-2-6 (★3): Delete or disable administrator IDs that are no longer needed

**Where the frameworks stop:** MA-4 (nonlocal maintenance) has no ISO/IEC 27001:2022 counterpart in the NIST mapping. CPSF cites A.7.13 (equipment maintenance) for remote maintenance.

## TPA-5 Departures you never hear about

Core cases: TPA-010.02, TPA-001.04.

| SP 800-53 | ISO/IEC 27001:2022 (NIST) | SP 800-171r3 | CSF 2.0 (NIST) | CIS Controls v8.1 (CIS) |
| --- | --- | --- | --- | --- |
| PS-7(d) | A.5.2, A.5.4 | none | GV.RR-04, DE.CM-06 | none |
| PS-4 | A.5.11, A.6.5 | 03.09.02 | none | none |
| AC-2(h) | A.5.16, A.5.18, A.8.2 | 03.01.01 | PR.AA-01, PR.AA-05, PR.DS-10, DE.CM-01, DE.CM-03 | 5.1 (subset), 5.5 (subset), 6.1 (subset), 6.2 (subset), 6.8 (subset) |

CPSF 1.1 (draft) Appendix C rows citing these controls:

| CPSF requirement | Cites | ISO/IEC 27001:2022 (CPSF) | IEC 62443-2-1:2024 | IEC 62443-3-3:2013 |
| --- | --- | --- | --- | --- |
| CPS.GV.RR-05 | 03.01.01, 03.09.02, PS-07 | A.5.11, A.6.1, A.6.5 | 6.2.2.1, 11.2.2.1 | none |
| CPS.PR.AA-01 | 03.01.01, 03.09.02, AC-02 | A.5.16, A.5.17 | 10.2.6.1, 11.2.1.1, 11.2.2.1, 11.2.8.1, 11.2.11.1, 11.2.12.1 | SR 1.1, SR 1.3, SR 1.4, SR 1.5, SR 1.7, SR 1.8, SR 4.3 |
| CPS.PR.AA-05 | 03.01.01, AC-02 | A.5.3, A.5.15, A.8.2 | 11.2.4.1 | SR 1.1, SR 2.1 |
| CPS.PR.AA-06 | 03.01.01, 03.09.02, AC-02 | A.5.18, A.8.2 | 11.2.2.1, 11.2.4.1 | none |
| CPS.PR.DS-04 | AC-02 | A.8.1, A.8.12 | none | SR 4.2 |
| CPS.PR.PS-11 | 03.01.01 | A.8.15 | 12.2.1.1, 12.2.4.1 | SR 2.8, SR 3.9 |
| CPS.DE.CM-01 | AC-02 | A.8.16 | 6.3.2.1 | none |
| CPS.DE.CM-03 | PS-07 | A.8.16 | none | none |
| CPS.DE.CM-04 | 03.01.01, AC-02 | A.8.16 | 8.4.2.1 | SR 1.13 |

METI factory guidelines Ver 1.1, Appendix E checklist (project reading, direct): 2-11 requires prompt removal of leavers' and transferees' accounts.

- 2-11: Prompt removal of unused accounts (leavers, transfers)

SCS ★3/★4 evaluation criteria (project reading, direct): 4-1-1-3 and 4-1-1-4 require prompt removal of unneeded IDs and rights.

- 4-1-1-3 (★3): Delete or disable user IDs that are no longer needed, such as leavers or unused IDs
- 4-1-1-4 (★3): Remove access rights that are no longer needed, such as after a role change
- 4-1-7-2 (★4): Review granted access rights at least yearly
- 2-1-5-1 (★4): Procedure to confirm that information and access rights are returned or destroyed at contract end

## TPA-6 Lateral movement from the maintained asset

Core cases: TPA-006.05, TPA-002.02.

| SP 800-53 | ISO/IEC 27001:2022 (NIST) | SP 800-171r3 | CSF 2.0 (NIST) | CIS Controls v8.1 (CIS) |
| --- | --- | --- | --- | --- |
| AC-3 | A.5.15, A.5.33, A.8.3, A.8.4, A.8.18, A.8.20, A.8.26 | 03.01.02 | PR.AA-05, PR.DS-10, PR.IR-01 | 3.3 (subset), 6.7 (subset) |
| AC-17 | A.5.14, A.6.7 | 03.01.12 | PR.AA-05 | 12.7 (subset), 13.5 (subset) |
| SC-7 | A.5.14, A.8.16, A.8.20, A.8.22, A.8.23 | 03.13.01 | PR.DS-01, PR.DS-02, PR.DS-10, PR.IR-01, DE.CM-01 | 4.4 (subset), 4.5 (subset), 9.5 (subset), 12.2 (superset), 13.4 (subset), 13.5 (subset) |

CPSF 1.1 (draft) Appendix C rows citing these controls:

| CPSF requirement | Cites | ISO/IEC 27001:2022 (CPSF) | IEC 62443-2-1:2024 | IEC 62443-3-3:2013 |
| --- | --- | --- | --- | --- |
| CPS.PR.AA-02 | 03.01.12 | A.8.3, A.8.5 | 8.4.2.1, 8.4.3.1, 11.2.8.1, 11.2.9.1 | SR 1.1, SR 2.6, SR 3.8 |
| CPS.PR.AA-05 | 03.01.02, AC-03, AC-17 | A.5.3, A.5.15, A.8.2 | 11.2.4.1 | SR 1.1, SR 2.1 |
| CPS.PR.AA-06 | AC-03, AC-17 | A.5.18, A.8.2 | 11.2.2.1, 11.2.4.1 | none |
| CPS.PR.DS-02 | SC-07 | A.5.33, A.8.12, A.8.24 | none | none |
| CPS.PR.DS-03 | SC-07 | A.5.14, A.8.12, A.8.24 | 10.2.2.1, 10.2.7.1 | SR 3.1, SR 3.8, SR 4.1 |
| CPS.PR.DS-04 | AC-03, SC-07 | A.8.1, A.8.12 | none | SR 4.2 |
| CPS.PR.IR-01 | 03.01.12, 03.13.01, AC-03, SC-07 | A.8.20, A.8.22 | 8.2.1.1, 8.2.7.1, 8.4.2.1, 13.2.2.1 | SR 1.13, SR 5.1, SR 5.2 |
| CPS.DE.CM-01 | 03.13.01, SC-07 | A.8.16, A.8.21 | 6.3.2.1, 13.2.2.1 | SR 1.13, SR 5.2 |

METI factory guidelines Ver 1.1, Appendix E checklist (project reading, direct): 3-6 limits each remote user to their target devices; 3-5 segments the network.

- 3-5: Network segments by security level (for example VLANs)
- 3-6: Where remote maintenance over the internet is possible, authentication (such as two-factor), per-user target limits, time limits, detection of connections outside maintenance periods and intrusion protection

SCS ★3/★4 evaluation criteria (project reading, partial): 4-1-2-3 and 4-5-1-9 cover least privilege and segments, not movement onward from an approved target.

- 4-1-2-3 (★3): Give each administrator ID only the minimum privileges for its purpose
- 4-5-1-9 (★4): Dedicated segments for public and critical servers, with minimal access in and out

## TPA-7 Phishable sign-in and handed-over passwords

Core cases: TPA-003.02, TPA-003.05.

| SP 800-53 | ISO/IEC 27001:2022 (NIST) | SP 800-171r3 | CSF 2.0 (NIST) | CIS Controls v8.1 (CIS) |
| --- | --- | --- | --- | --- |
| IA-2(1) | none | 03.05.03 | none | 6.3 (subset), 6.4 (subset), 6.5 (equivalent) |
| IA-2(8) | none | 03.05.04 | none | none |
| IA-5(e) | A.5.16, A.5.17 | 03.05.12 | PR.AA-01, PR.AA-03 | 3.10 (subset), 4.7 (subset), 6.1 (subset) |

CPSF 1.1 (draft) Appendix C rows citing these controls:

| CPSF requirement | Cites | ISO/IEC 27001:2022 (CPSF) | IEC 62443-2-1:2024 | IEC 62443-3-3:2013 |
| --- | --- | --- | --- | --- |
| CPS.PR.AA-01 | 03.05.12, IA-05 | A.5.16, A.5.17 | 10.2.6.1, 11.2.1.1, 11.2.2.1, 11.2.8.1, 11.2.11.1, 11.2.12.1 | SR 1.1, SR 1.3, SR 1.4, SR 1.5, SR 1.7, SR 1.8, SR 4.3 |
| CPS.PR.AA-02 | 03.05.03, 03.05.04, IA-05 | A.8.3, A.8.5 | 8.4.2.1, 8.4.3.1, 11.2.8.1, 11.2.9.1 | SR 1.1, SR 2.2, SR 2.6, SR 3.8 |
| CPS.PR.DS-02 | 03.05.12 | A.5.33, A.8.12, A.8.24 | none | none |

METI factory guidelines Ver 1.1, Appendix E checklist (project reading, direct): 3-6 names two-factor authentication for remote maintenance.

- 2-10: Rules for password strength and expiry
- 3-6: Where remote maintenance over the internet is possible, authentication (such as two-factor), per-user target limits, time limits, detection of connections outside maintenance periods and intrusion protection

SCS ★3/★4 evaluation criteria (project reading, direct): 4-1-3-5 requires multi-factor authentication in the listed cases.

- 4-1-3-3 (★3): Multi-factor authentication uses two or more of the listed factor types
- 4-1-3-5 (★4): Always use multi-factor authentication in the listed cases for systems handling important confidential information

## TPA-8 Records that can be lost or rewritten

Core cases: TPA-009.02, TPA-009.04.

| SP 800-53 | ISO/IEC 27001:2022 (NIST) | SP 800-171r3 | CSF 2.0 (NIST) | CIS Controls v8.1 (CIS) |
| --- | --- | --- | --- | --- |
| AU-5(4) | none | none | none | none |
| AU-9 | A.5.33, A.8.15 | 03.03.08 | PR.DS-10 | none |
| AU-11 | A.5.28, A.8.15 | 03.03.03 | PR.PS-04 | 3.1 (superset), 3.4 (subset), 8.10 (equivalent) |
| AU-14 | A.8.15 | none | none | none |

CPSF 1.1 (draft) Appendix C rows citing these controls:

| CPSF requirement | Cites | ISO/IEC 27001:2022 (CPSF) | IEC 62443-2-1:2024 | IEC 62443-3-3:2013 |
| --- | --- | --- | --- | --- |
| CPS.PR.AA-05 | 03.03.08 | A.5.15, A.8.2 | 11.3.2.1 | SR 1.1 |
| CPS.PR.DS-04 | AU-09 | A.8.1, A.8.12 | none | SR 4.2 |
| CPS.PR.PS-11 | 03.03.03, AU-11 | A.8.15 | 12.2.1.1, 12.2.4.1, 12.2.5.2 | SR 2.8, SR 2.12, SR 3.9 |

METI factory guidelines Ver 1.1, Appendix E checklist (project reading, partial): 3-8 collects and keeps logs but says nothing about stopping work when logging fails or about tampering.

- 3-8: Login and operation logs collected, analysed regularly and kept as long as needed

SCS ★3/★4 evaluation criteria (project reading, partial): 4-4-3-1 and 4-4-3-2 collect logs and protect access to them, not behavior on logging failure.

- 4-4-3-1 (★4): Collect and keep the logs needed to investigate incidents
- 4-4-3-2 (★4): Multi-factor authentication for internet access to log storage

## TPA-9 Sessions you cannot stop, or cannot stop safely

Core cases: TPA-007.04, TPA-005.03, TPA-007.05.

| SP 800-53 | ISO/IEC 27001:2022 (NIST) | SP 800-171r3 | CSF 2.0 (NIST) | CIS Controls v8.1 (CIS) |
| --- | --- | --- | --- | --- |
| AC-17(9) | none | none | none | none |
| MA-4(e) | none | 03.07.05 | none | 4.6 (superset) |

CPSF 1.1 (draft) Appendix C rows citing these controls:

| CPSF requirement | Cites | ISO/IEC 27001:2022 (CPSF) | IEC 62443-2-1:2024 | IEC 62443-3-3:2013 |
| --- | --- | --- | --- | --- |
| CPS.PR.AA-02 | 03.07.05 | A.8.3, A.8.5 | 8.4.2.1, 8.4.3.1, 11.2.8.1, 11.2.9.1 | SR 1.1, SR 2.6, SR 3.8 |
| CPS.PR.PS-10 | 03.07.05 | A.7.13 | none | none |

METI factory guidelines Ver 1.1, Appendix E checklist: no matching item.

SCS ★3/★4 evaluation criteria: no matching criterion.

**Where the frameworks stop:** No mapped source defines a safe stop for a session that controls a physical process; AC-17(9) has no ISO/IEC 27001:2022 or SP 800-171r3 counterpart, and CPSF 1.1 (draft) cites no IEC 62443 clause for remote maintenance (CPS.PR.PS-10).

## TPA-10 AI agents that skip the human

Core cases: TPA-012.07, TPA-014.04.

The item cites no SP 800-53 control directly. The controls below support
its policies (P17, P18) and are generic access controls.

| SP 800-53 | ISO/IEC 27001:2022 (NIST) | SP 800-171r3 | CSF 2.0 (NIST) | CIS Controls v8.1 (CIS) |
| --- | --- | --- | --- | --- |
| AC-2 | A.5.16, A.5.18, A.8.2 | 03.01.01 | PR.AA-01, PR.AA-05, PR.DS-10, DE.CM-01, DE.CM-03 | 5.1 (subset), 5.5 (subset), 6.1 (subset), 6.2 (subset), 6.8 (subset) |
| AC-3 | A.5.15, A.5.33, A.8.3, A.8.4, A.8.18, A.8.20, A.8.26 | 03.01.02 | PR.AA-05, PR.DS-10, PR.IR-01 | 3.3 (subset), 6.7 (subset) |
| AC-5 | A.5.3 | 03.01.04 | PR.AA-05 | 3.3 (subset), 6.8 (subset) |
| AC-6 | A.5.15, A.8.2, A.8.18 | 03.01.05 | PR.AA-05 | 3.3 (subset), 6.8 (subset) |

CPSF 1.1 (draft) Appendix C rows citing these controls:

| CPSF requirement | Cites | ISO/IEC 27001:2022 (CPSF) | IEC 62443-2-1:2024 | IEC 62443-3-3:2013 |
| --- | --- | --- | --- | --- |
| CPS.GV.RR-05 | 03.01.01 | A.5.11, A.6.1, A.6.5 | 6.2.2.1, 11.2.2.1 | none |
| CPS.PR.AA-01 | 03.01.01, AC-02 | A.5.16, A.5.17 | 10.2.6.1, 11.2.1.1, 11.2.2.1, 11.2.8.1, 11.2.11.1, 11.2.12.1 | SR 1.1, SR 1.3, SR 1.4, SR 1.5, SR 1.7, SR 1.8, SR 4.3 |
| CPS.PR.AA-05 | 03.01.01, 03.01.02, 03.01.04, 03.01.05, AC-02, AC-03, AC-05, AC-06 | A.5.3, A.5.15, A.8.2 | 11.2.4.1, 11.3.2.1 | SR 1.1, SR 2.1 |
| CPS.PR.AA-06 | 03.01.01, 03.01.05, AC-02, AC-03, AC-05, AC-06 | A.5.18, A.8.2 | 11.2.2.1, 11.2.4.1, 11.2.5.1 | none |
| CPS.PR.DS-04 | AC-02, AC-03 | A.8.1, A.8.12 | none | SR 4.2 |
| CPS.PR.PS-11 | 03.01.01 | A.8.15 | 12.2.1.1, 12.2.4.1 | SR 2.8, SR 3.9 |
| CPS.PR.IR-01 | AC-03 | A.8.20, A.8.22 | 8.2.1.1, 8.2.7.1, 13.2.2.1 | SR 5.1, SR 5.2 |
| CPS.DE.CM-01 | AC-02 | A.8.16 | 6.3.2.1 | none |
| CPS.DE.CM-04 | 03.01.01, AC-02 | A.8.16 | 8.4.2.1 | SR 1.13 |

METI factory guidelines Ver 1.1, Appendix E checklist: no matching item.

SCS ★3/★4 evaluation criteria: no matching criterion.

**Where the frameworks stop:** No listed framework addresses human gating of AI-agent actions. The controls shown are generic access-control controls that support P17/P18, and the CPSF rows listed cite only those generic controls.
