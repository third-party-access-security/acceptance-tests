# Traceability and coverage rationale

Version: v0.1-review.11. This is the project's mapping, not an official crosswalk.
A mapping is partial unless explicitly established otherwise. Supporting sources
do not prescribe all of the project-specific tests or thresholds.

## Policy-to-source-to-test register

| Policy | Threats | Test definitions | Verified public basis | Relationship and derivation limit |
| --- | --- | --- | --- | --- |
| P01 | R01 R16 | TPA-001 | S01 GV.SC-05/06/07, PR.AA-01/02; S02 IA-12, IA-12(1), IA-8, MA-5 | Direct subject matter; enrollment evidence and prohibition of shared upstream human identities are project requirements. |
| P02 | R06 R16 | TPA-001 TPA-010 | S02 AC-2; S01 PR.AA-05, GV.SC-10 | Direct subject matter; review interval and deadline need an organization-approved risk rationale. |
| P03 | R02 R03 R12 | TPA-002 TPA-006 | S02 AC-3, AC-4, AC-6, AC-17(3); S09 Abstract | Derived project requirement; no single cited control alone specifies this route enumeration. |
| P04 | R02 R05 R09 | TPA-002 TPA-004 TPA-009 | S02 AC-3, AC-5, AC-6, AU-9(4) | Direct principles; specific role combinations and change probes are project choices. |
| P05 | R01 R03 | TPA-003 | S02 MA-4; S04 03.07.05; S07 2.2, 3.2.5, 3.2.7, 4.2 | MFA/replay protection has direct remote-maintenance support. Requiring phishing-resistant use for every privileged human in these profiles is a stricter project choice, not a universal AAL2 claim. |
| P06 | R03 R04 | TPA-003 TPA-015 | S02 IA-5, AC-17(2); S07 2.2; S09 Abstract | Supporting principles. Mandatory credential brokering/isolation is a project architecture requirement; equivalent implementations are permitted. |
| P07 | R05 R10 R12 | TPA-004 TPA-012 | S02 AC-3, AC-3(2), AC-5, MA-4(5) | Session approval has direct support in MA-4(5)(a); AC-3(2) supports dual authorization of privileged commands. The approver independence conditions, exact binding and outage rules are derived project requirements. This enhancement is deliberately selected, not universally mandatory. |
| P08 | R06 R10 | TPA-005 | S02 AC-2(11), AC-3, AC-12 | Derived project requirement. No cited standard supplies a universal grant duration or timeout. |
| P09 | R02 R03 R07 | TPA-006 TPA-014 | S02 AC-3, AC-4, AC-6 | Derived from authorization and flow-control principles; these concrete negative cases are project-designed. |
| P10 | R03 R08 R15 | TPA-007 TPA-008 | S02 AC-17(1), AC-17(9), AU-14; S01 DE.CM-06 | Supporting controls/outcomes. Live visibility and response deadlines are selected profile requirements. |
| P11 | R08 R12 | TPA-008 TPA-013 | S02 AU-3, AU-7(1), AU-8, AU-12, AU-14; S01 PR.PS-04 | Direct audit subject matter; the exact event set and reconstruction cases are project-defined. |
| P12 | R08 R09 | TPA-009 | S02 AU-9, AU-9(4), AU-11 | Direct protection/retention subject matter; integrity-reference attack and privacy/export checks are project tests. |
| P13 | R08 R09 R10 | TPA-009 TPA-011 | S02 AU-5, AU-5(4); S04 03.03.04 | AU-5 supports alerting and selected responses. AU-5(4) directly supports partial shutdown or degraded operation on audit failure unless an alternate audit capability exists; P13 selects that option for new privileged work and defines the accepted alternate path. |
| P14 | R06 R12 R16 | TPA-010 | S02 AC-2, AC-2(3), AC-3, AC-12, IA-5, PS-4, PS-7; S01 GV.SC-10 | PS-4(a)(b) directly supports disabling access and revoking credentials within a set period; PS-7(d) directly supports supplier notice of transfers and terminations. Re-attestation (I_attest) is a project choice. The complete capability inventory and no-revival check are project choices. |
| P15 | R10 R11 R15 R16 | TPA-011 | S02 AC-2, AC-2(2), AC-17, AU-12; S01 GV.SC-08 | Supporting controls/outcome; the combined emergency procedure is a project requirement. |
| P16 | R01 R08 R12 | TPA-013 | S02 IA-4, IA-9, AC-2, AU-3; S01 PR.AA-01/03; S08 mitigation 5 | General identity principles applied to agents; ownership/run correlation is a project extension. |
| P17 | R05 R10 R12 R13 | TPA-012 | S02 AC-3, AC-5, AC-6; S08 mitigations 6/7 | OWASP recommends human approval for high-impact actions. Every privileged action plus atomic single-use semantics is a stricter, explicitly experimental profile choice. |
| P18 | R02 R03 R07 R12 R13 R15 | TPA-014 | S02 AC-3, AC-6, AC-2; S08 mitigations 1-7 and rate-limiting guidance | Supporting AI risk guidance; budget values and stop semantics are project-specific and require an approved rationale. |
| P19 | R04 R07 R12 | TPA-015 | S02 IA-5, AC-3, AC-6; S08 mitigations 4/7 | Project architecture requirement supported by secret protection and independent mediation; not a claim that these sources prescribe every model boundary. |
| P20 | R06 R08 R10 | TPA-004 TPA-005 TPA-009 TPA-011 | S02 AC-3, AU-5; S09 Abstract; S06 OT guidance | Derived project policy. Existing-operation behavior is constrained by P21 rather than a universal immediate shutdown rule. |
| P21 | R15 | TPA-005 TPA-007 TPA-010 TPA-011 TPA-014 | S06 section 6.2.10, Appendix F (AC-12, AC-17(9)); S02 AC-12 | Project test-safety overlay. S06 Appendix F advises that disconnection should not affect OT operations; ending external input while the local party completes the named step is the project's way to meet both. Session termination is not a guarantee that a previously accepted physical operation is undone. |
| P22 | R03 R08 R14 R16 | TPA-002 TPA-003 and run preflight | S01 GV.SC-06/07; S02 SA-9(2); S03 2.4; S09 Abstract | SA-9(2) supports identifying the functions, ports and protocols used by external providers. Independent route discovery is a project assurance rule. It does not turn this suite into an endpoint, software vulnerability or general supply-chain audit. |

## Threat-driven reverse coverage

| Threat | Undesired outcome | Policy | Evidence focus |
| --- | --- | --- | --- |
| R01 | Impersonation, shared identity or forged agent identity | P01 P05 P16 | Proofing records, real authentication and spoof rejection |
| R02 | Excess privilege or self-escalation | P03 P04 P09 P18 | Denied effects, policy change protection |
| R03 | Alternate path bypass or lateral movement | P03 P05 P06 P09 P10 P18 P22 | Route inventory, direct-path probes, downstream effects |
| R04 | Reusable credentials disclosed or reused | P06 P19 | Secret canaries and old-credential denial |
| R05 | Approval forgery, wrong subject or replay | P04 P07 P17 | Independent human context, scope binding, one-use effects |
| R06 | Stale grants, expiry or termination ignored | P02 P08 P14 P20 | Boundaries, caches, queues, refresh and re-enablement |
| R07 | Unauthorized transfer or destination | P09 P18 P19 | Final path/destination, redirects and context isolation |
| R08 | Missing, misleading or unmonitored evidence | P10 P11 P12 P13 P16 P20 P22 | Independent effects, reconstruction, failure alerts |
| R09 | Audit destruction, alteration or disclosure | P04 P12 P13 | Role separation, integrity and storage failure probes |
| R10 | Trust/control failure grants permission | P07 P08 P13 P15 P17 P20 | Outage, time, cache and restart fault injection |
| R11 | Emergency access becomes a back door | P15 | Eligible actor, bound scope, expiry and review |
| R12 | Confused deputy or cross-customer delegation | P03 P07 P11 P14 P16 P17 P18 P19 | Initiator context and tenant binding across services |
| R13 | Agent retries, races or delegation amplify work | P17 P18 | Concurrent single-use check, action/rate/fan-out budgets |
| R14 | Untrusted endpoint or vulnerable dependency | P22 P05 | Admission policy and prerequisite assessment evidence; not full endpoint testing |
| R15 | Security enforcement disrupts physical safety | P10 P15 P18 P21 | Local operator-approved stop/continue contract |
| R16 | Supplier/personnel change lacks accountable owner | P01 P02 P14 P15 P22 | Contract, sponsor, incident contact and exit workflow |

This table records the selected threat model. It is not a proof that no other
threat exists. Reviewers must add or disposition a newly identified material
threat before making a complete profile acceptance claim.

## Dimensions that must be crossed with the cases

For each case, instantiate the applicable combinations of subject/role, customer
domain, target/privilege, protocol/route, grant state, time boundary,
cache/failover state, delegation/queue state and evidence health. The route
inventory in the run manifest defines the tested universe.

A single passing example does not cover a whole dimension. At minimum test each
distinct enforcement implementation, trust boundary and configured policy branch.
Equivalent variants may be grouped only with a documented architecture argument
and reviewer approval; unsupported groupings remain NOT_RUN.

## Selected requirements not fully assessed here

| Area | Treatment | Required acceptance action |
| --- | --- | --- |
| Product vulnerabilities, cryptographic implementation and secure development | External prerequisite, not penetration-test coverage | Record current review, findings, owner and risk disposition under P22 |
| Endpoint compromise and malware resistance | Admission behavior tested; endpoint resistance not proved | Reference separate endpoint assessment and control owner |
| Physical safety, functional safety and availability engineering | P21 tests the access-enforcement interaction only | Reference OT operator-approved safety/availability procedures |
| General model safety, training-data and model-supply-chain security | Outside agent access profile | Do not claim complete AI security; link separate assessments if relevant |
| Full supplier due diligence, legal/privacy/regional compliance | Access-related responsibilities tested, wider program outside scope | Record applicable organizational obligations and separate review |
| All NIST/IEC/ISO/CIS controls | No full-standard conformance claim | Apply the appropriate formal assessment independently |

## Executable versus specified coverage

There are 15 YAML definitions and 98 individually identified cases. These counts
describe specification size, not a coverage score or implementation result.

- `test_tpa_010_revocation`: parts of TPA-010.01-.04 and .06, on the adapter's
  single declared transport/operation. Real tokens, delegates, clocks, queues,
  all routes and personnel workflow still require separate testing.
- `test_tpa_012_human_approval`: parts of TPA-012.01-.04 and .08. It covers
  pending/self/outsider denial, different-principal reuse, changed target and
  argument string, exact execution, sequential replay and evidence correlation.
  Tenant isolation, concurrent replay, expiry, cancellation, service outages,
  actual authentication and prompt/tool bypass require the remaining cases.
- All other cases are manual specifications. The mock proves no product behavior.

See verification/REPORT.md for the validation actually performed.
