# Public sources and interpretation register

Reviewed: 2026-11-13; S10-S17 added 2026-11-20; S13 re-checked 2026-11-21; S18-S28 added 2026-11-28. Source-text review is AI-assisted and is not an independent
expert sign-off. Read the linked source before asserting a compliance obligation.
Source scope, edition and relationship are part of each mapping.

| ID | Public source | Role and checked locators |
| --- | --- | --- |
| S01 | [NIST Cybersecurity Framework 2.0 (2024)](https://doi.org/10.6028/NIST.CSWP.29) | Outcome framework: GV.SC-05/06/07/08/10; PR.AA-01/02/03/05; PR.PS-04; DE.CM-06. |
| S02 | [NIST SP 800-53 Rev. 5, December 2020 update](https://doi.org/10.6028/NIST.SP.800-53r5) | Control catalog: the control IDs listed in each YAML and TRACEABILITY.md. Core emphasis: AC-2/3/5/6/12/17, IA-4/5/8/9/12, AU-3/5/7/8/9/11/12/14, MA-4/5, PS-4/7 and SA-9. Control text for AC-3(2), AU-5(4), PS-4, PS-7 and SA-9(2) checked on 2026-11-14 against the official OSCAL catalog (Release 5.2.0); these controls are not in the 5.2.0 change list. |
| S03 | [NIST SP 800-53A Rev. 5 (2022)](https://doi.org/10.6028/NIST.SP.800-53Ar5) | Assessment methodology: 2.4, 2.4.1, 2.4.2. Additional reviewed assessment procedures: MA-05, MA-04(07), AU-05(04)/(05). |
| S04 | [NIST SP 800-171 Rev. 3 (2024)](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/800-171r3/NIST.SP.800-171r3.html) | CUI-specific requirements: 03.01.12 remote access; 03.07.05 nonlocal maintenance; 03.03.04 audit failures; 03.03.08 audit protection. |
| S05 | [NIST SP 800-171A Rev. 3 (2024)](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/800-171Ar3/NIST.SP.800-171Ar3.html) | CUI-specific assessment methodology, section 2.1; assessment procedure 03.07.05. Used as a companion reference, not a general compliance claim. |
| S06 | [NIST SP 800-82 Rev. 3 (2023)](https://doi.org/10.6028/NIST.SP.800-82r3) | OT remote-access guidance and safety/reliability considerations: section 6.2.10 (Remote Access) and the Appendix F OT overlay entries for AC-12, AC-17(9) and AU-5, checked on 2026-11-14. Rev. 4 is in initial public draft (2026-09-21); this suite stays on Rev. 3 until a final Rev. 4 is reviewed. |
| S07 | [NIST SP 800-63B-4 (2025)](https://pages.nist.gov/800-63-4/sp800-63b.html) | Authentication: 2.2, 3.2.5, 3.2.7 and 4.2. Technical support for authentication choices; no whole-AAL conformance claim. |
| S08 | [OWASP LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) | Public risk guidance: mitigations 1-7 and logging/rate-limiting discussion. This is guidance, not a formal mandatory standard. |
| S09 | [NIST SP 800-207 (2020)](https://doi.org/10.6028/NIST.SP.800-207) | Abstract: resource-focused trust and authentication/authorization before resource access. Supporting architecture principle. |
| S10 | [MITRE ATT&CK, Enterprise and ICS matrices v20.1](https://attack.mitre.org/) | Technique names and IDs used in BASIS.md and profiles/top10-core.yaml, checked against the published STIX data on 2026-11-16. Threat vocabulary only; not a control source. |
| S11 | [ASD/ACSC, Industrial control systems: Remote access protocol (October 2021)](https://www.cyber.gov.au/publication/industrial-control-systems-remote-access-protocol) | Government good-practice protocol for vendor remote access to control systems: design principles 4-8, implementation principles 1-3 and 7-10, protocol steps 2-5 and 11-14. Source of the published example values in BASIS.md. |
| S12 | [CISA Cross-Sector Cybersecurity Performance Goals v1.0.1 (March 2023)](https://www.cisa.gov/sites/default/files/2023-03/CISA_CPG_REPORT_v1.0.1_FINAL.pdf) | Selection criteria on p. 5, used as the method basis for the core selection rule; goal 2.H phishing-resistant MFA. |
| S13 | [NERC CIP-004-7](https://www.nerc.com/pa/Stand/Reliability%20Standards/CIP-004-7.pdf) and CIP-005-7 | Sector regulation (North American bulk electric system): CIP-004-7 R5 Parts 5.1-5.2 access revocation; CIP-005-7 R2 Parts 2.4-2.5 determine and disable active vendor remote access sessions, and R3 Parts 3.1-3.2 determine and terminate vendor-initiated remote connections. Both standards were read from nerc.com. |
| S14 | [PCI DSS v4.0.1 (June 2024)](https://www.pcisecuritystandards.org/document_library/) | Sector standard (payment card data): requirement 8.2.7, defined approach and customized approach objective, pp. 184-185. |
| S15 | [NCSC and partner agencies, Secure connectivity principles for operational technology](https://www.ncsc.gov.uk/collection/operational-technology/secure-connectivity/principle-2) | Principle 2: brokered vendor connections through a gateway in a separate segment; connectivity limited to what is operationally necessary. |
| S16 | [FBI and CISA, Considerations for Critical Infrastructure Operators Working With Third-Party ICS Integrators (2026-09-23)](https://www.ic3.gov/CSA/2026/260923.pdf) | On-demand remote access, monitoring and logging of remote access, authorized personnel listed in contracts. |
| S17 | [OWASP Top 10:2025, Introduction](https://owasp.org/Top10/2025/0x00_2025-Introduction/) | Method only: categories ranked from contributed data with two places reserved for a community survey. |
| S18 | [OWASP Operational Technology Top 10](https://ot.owasp.org/v/2025/the-top-10/) | Related list, used only in RELATED.md. Read on 2026-11-28: item titles, alpha status, CC BY 4.0 license and method statement. Item texts not read. |
| S19 | [OWASP Non-Human Identities Top 10 - 2025](https://owasp.org/www-project-non-human-identities-top-10/2025/) | Related list, used only in RELATED.md. Read on 2026-11-28: item titles and project description. Item texts not read. |
| S20 | Public case reports listed under `public_cases` in [profiles/top10-core.yaml](profiles/top10-core.yaml) | Government advisories, court records and legislative records, each linked. Used only to show that an item's failure has occurred. Read on 2026-11-28 from published summaries and search extracts, not full text. One entry relies on a press report of testimony and one on a press report of a state advisory; both say so. |
| S21 | [CISA and partners, Guide to Securing Remote Access Software (June 2023)](https://www.cisa.gov/sites/default/files/2023-06/Guide%20to%20Securing%20Remote%20Access%20Software_clean%20Final_508c.pdf) | Further reading for TPA-2 only. Read on 2026-11-28 from its table of contents and overview. |
| S22 | [CISA and partner agencies, Protecting Against Cyber Threats to Managed Service Providers and their Customers, AA22-131A (May 2022)](https://www.cisa.gov/ncas/alerts/aa22-131a) | Further reading for TPA-5 and TPA-6 only. Read on 2026-11-28 from its summary. |
| S23 | [NIST OLIR, SP 800-53 Rev. 5 to ISO/IEC 27001:2022 crosswalk](https://csrc.nist.gov/projects/olir/informative-reference-catalog/details?referenceId=155) | Official crosswalk used for the ISO/IEC 27001:2022 column of STANDARDS.md. File read on 2026-11-28: sp800-53r5-to-iso-27001-mapping-2022-OLIR-2023-10-12-UPDATED.xlsx. |
| S24 | [NIST OLIR, CSF 2.0 to SP 800-53 Release 5.2.0 concept crosswalk](https://csrc.nist.gov/projects/olir/informative-reference-catalog/details?referenceId=186) | NIST crosswalk used for the CSF 2.0 column of STANDARDS.md, read in reverse. File name marks it as a draft. Read on 2026-11-28. |
| S25 | [METI, Cyber/Physical Security Framework (CPSF) version 1.1 (draft), Appendix C](https://public-comment.e-gov.go.jp/pcm/detail?CLASSNAME=PCMMSTDETAIL&id=595320042&Mode=0) | Public-comment draft, 2026-10-23, comments close 2026-12-22. Its Reference Guidelines columns (SP 800-171r3, SP 800-53 Release 5.2.0, ISO/IEC 27001:2022, IEC 62443-2-1:2024, IEC 62443-3-3:2013) are the source of the CPSF and IEC 62443 columns of STANDARDS.md. English Appendix C read on 2026-11-28. |
| S26 | [METI, Cyber/Physical Security Guidelines for Factory Systems Ver 1.1 (2025-04-11)](https://www.meti.go.jp/policy/netsecurity/wg1/factorysystems_guideline.html) | Appendix E checklist items used in STANDARDS.md as the project's reading. Checklist items are unchanged from Ver 1.0. Read on 2026-11-28. |
| S27 | [IPA, SCS evaluation scheme, ★3/★4 requirements and evaluation criteria handbook SCS-620 v1.0 (2026-10-28)](https://www.ipa.go.jp/security/scs/details.html) | Evaluation criteria used in STANDARDS.md as the project's reading. Read on 2026-11-28. |
| S28 | [CIS, CIS Controls v8.1 Mapping to NIST SP 800-53 Rev. 5, All Baselines (last updated July 2026)](https://www.cisecurity.org/insights/white-papers/cis-controls-v8-1-mapping-to-nist-sp-800-53-rev-5) | Official CIS crosswalk used for the CIS Controls column of STANDARDS.md. Licensed CC BY-NC-ND 4.0; only Safeguard numbers and the stated relationship are cited. Read on 2026-11-28. |

## Specific anchors

- S02 MA-4 addresses remote-maintenance approval, monitoring, strong
  authentication, records and connection termination. MA-4(5) specifically
  addresses session approval; it does not mandate human approval of every AI action.
- S04 03.07.05 explicitly addresses MFA and replay resistance for remote
  maintenance. Its formal applicability is CUI in the specified nonfederal context.
- S02 AU-5 and S04 03.03.04 address audit-failure notification and selected
  responses. The project's denial of new unrecordable privileged actions is an
  additional selection, not the only response allowed by those sources.
- S03 connects assessment objectives to evidence from examination, interviews
  and testing. The 98 procedures here are project-authored, not copied official
  assessment procedures.
- S08 recommends minimizing tool capability/privilege, human approval of
  high-impact actions and downstream authorization independent of model judgment.
  The project's per-privileged-action gate and budgets are explicit extensions.
- S07 distinguishes phishing resistance from generic MFA. The profile's broad
  requirement to use phishing-resistant MFA is deliberately stronger than merely
  offering such a method.
- S06 supports considering OT safety and reliability alongside access security.
  P21's particular stop/continue contract is the project's implementation choice.

## How sources are used

A source can directly discuss a control objective without prescribing the exact
test. A derived requirement translates principles into a particular threat model.
A project extension deliberately chooses a stricter or more specific policy.
All three need review; none becomes universally correct merely through citation.

CSF is not a prescriptive checklist:
https://www.nist.gov/cyberframework/faqs

NIST does not correctness-test externally submitted CSF mappings or imply
endorsement by listing them:
https://www.nist.gov/cyberframework/informative-references

The suite freezes the S02 December 2020 publication and S03 January 2022 edition.
Later maintenance releases exist on the official publication pages. A future
edition update must review changed controls and assessment procedures explicitly:
https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
https://csrc.nist.gov/pubs/sp/800/53/a/r5/final

ISO/IEC 27001:2022 references in STANDARDS.md come from the NIST crosswalk (S23)
or are cited by CPSF (S25). IEC 62443 clause numbers come only from CPSF (S25);
their text has not been read for this release. CIS Safeguard numbers come
from the CIS crosswalk (S28). No clause numbers or equivalence claims are invented
for these sources.

## Worked derivation: human-gated agent action

Risk R05/R12: a valid approval is reused by another principal or for another action.
General authorization/separation principles support subject and privilege binding;
S08 supports independent human decisions for high-impact actions.
P17 selects the stricter single-use per-privileged-action policy.
TPA-012.03 changes the executing principal and request scope; .04 challenges
replay and concurrency. Evidence must show both the decision and target effects.
The Python example verifies only the sequential subset. Race/expiry/tenant cases
remain manual and cannot be claimed from the mock result.
