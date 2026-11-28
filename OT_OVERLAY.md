# OT overlay

Version: v0.1-review.10. Status: proposed; open for public review.

The OT overlay applies on top of BASE-HUMAN or AGENT-HUMAN-GATED wherever external
access can affect a physical process. It states how base requirements in
[POLICY.md](POLICY.md) are met and tested in OT. It never removes a base
requirement, and it sets no numeric values: every value is an
organization-defined parameter recorded in the run manifest.

**Applicability.** The overlay applies to every route that lands in, or can reach,
a zone containing control, safety or field devices. A route cannot be taken out of
scope by labelling it IT.

**Basis classes** (defined in [BASIS.md](BASIS.md)): **S** the cited source states
the requirement; **T** the source leaves a value, selection or method to the
organization and this overlay fixes it; **P** project rule with no source
requirement.

## Requirements

| ID | Requirement | Class | Modifies | Basis | Cases |
| --- | --- | --- | --- | --- | --- |
| OT-1 | **Zone failure behavior.** For each zone and conduit, the asset owner MUST record which audit-failure response applies when identity, approval, policy, time or evidence services fail. A failure MUST NOT grant new external authority (P20). Where stopping work is unsafe, only the registered emergency route (OT-5) may proceed, and only with a primary or pre-approved alternate evidence path. | T | P13, P20, P21 | SP 800-53 AU-5(4): full shutdown, partial shutdown or degraded mode on audit failure unless an alternate audit logging capability exists. SP 800-82r3 Appendix F, AC-17(9) OT discussion: remote access disconnect should not impact OT operations. | TPA-009.04, TPA-011.06 |
| OT-2 | **Local operations involvement.** Each planned external session to a control or safety zone MUST be notified to local operations before it starts. Local operations MUST be able to see active external sessions and disconnect them. Where the safe-stop contract names a local operator, that operator MUST be designated to supervise the session. | S | P07, P10, P21 | SP 800-53 MA-4(5)(b) and MA-5(c). SP 800-82r3 6.2.10. ASD/ACSC remote access protocol: an authorised employee of the asset owner attends and witnesses all actions; operators are warned when a vendor connects. MA-4(5) is adopted from SP 800-53; the SP 800-82r3 overlay baseline lists only MA-4(1) and (3). | TPA-007.05, TPA-007.07 |
| OT-3 | **Shared device accounts.** Where a device cannot support individual accounts or MFA, users MUST be individually authenticated at the enforcement boundary before reaching the shared account. Every action MUST be attributed to that individual session. Default credentials MUST be changed before first use. The shared credential MUST be changed when the set of people who know it changes; an external party that has seen it counts as a change at session end unless the broker kept it hidden. | S / T | P01, P05, P06, P11 | SP 800-53 IA-2(5), AC-2(9), IA-5(e), IA-5(i), AC-2(k). ASD/ACSC remote access protocol: no generic login for an organisation; internal passwords are never given to the remote party. The session-end rule is the tailoring. | TPA-001.02, TPA-008.02, TPA-003.05 |
| OT-4 | **Supervision where filtering is impossible.** Where operations cannot be constrained command by command, the adopter MUST declare the affected targets and tools. Those sessions MUST be limited to approved targets and time and MUST be supervised live by designated personnel or recorded in full. This replaces the command-filter variants of TPA-006.02 and TPA-006.04 for those tools only; route and destination cases still apply. It never applies to AI agents: agent actions on such tools need per-action human approval under P17. | T | P09, P10, P11 | SP 800-53 MA-4(a), MA-5(c), AU-14. SP 800-82r3 Appendix F, AC-12 OT discussion (compensating controls such as increased auditing). For agents: OWASP LLM06:2025 mitigations 6 and 7. | TPA-006.05, TPA-006.02, TPA-006.04, TPA-007.01 |
| OT-5 | **Emergency maintenance route.** A zone that may need urgent vendor support MUST have a registered emergency route that meets P15, expires after E_emergency, and is tested at I_drill. The adopter MUST state in the I_drill rationale whether route, credential or platform changes trigger a test, and whether emergency activation is on its dual-authorization list. | T | P13, P15 | SP 800-82r3 6.2.10 (temporary remote access in critical situations or when vendor support is needed). SP 800-53 AC-2(2), CP-4(a), CP-2(e), AC-3(2). SP 800-82r3 notes AC-2(2) does not apply where field devices cannot support temporary accounts; enforcement then sits at the boundary. | TPA-011.02, TPA-011.04, TPA-011.05, TPA-011.06 |
| OT-6 | **Zones, conduits and landing points.** The route inventory MUST name the zone where each external session lands and every conduit it crosses. Direct landing in a control or safety zone MUST have a recorded justification by the asset owner. Route discovery MUST use passive methods unless the asset owner approves active scanning, tested offline first, for a defined window. | T | P03, P22 | SP 800-53 SA-9(2), SC-7(a),(c). SP 800-82r3 6.2.10 (remote access only if justified and limited to what is required) and 6.3.2.4 (scanning tools tested offline before production). NCSC and partner agencies, secure connectivity principles for OT, Principle 2. Zone and conduit are ISA/IEC 62443 terms; no clause is cited. | TPA-002.02, TPA-002.03, TPA-002.06 |
| OT-7 | **Safe testing.** A case that could affect a physical process MUST run on a representative test system, or within an approved maintenance window with the designated local operator present. Each result MUST state whether it ran on production, a test system or a simulation. | T / P | P21, P22 | SP 800-53 CM-4(1). SP 800-82r3 6.2.4.1 and 6.3.2.1-6.3.2.4. Applying this to acceptance cases is tailoring; recording the environment is a project evidence rule. | All cases on OT routes |
| OT-8 | **OT parameters.** OT uses the same parameters as IT; this overlay publishes no separate values or ceilings. Where idle-session termination cannot apply or T_idle is relaxed, the T_idle rationale MUST name the compensating control. E_finish applies only to non-compromise events (P21). | T | P08, P21 | SP 800-82r3 Appendix F: AC-11 OT discussion (assumes a staffed environment), AC-12 OT discussion, AC-17(9) OT discussion. | TPA-005.01, TPA-005.03 |

## Run manifest

Complete `ot_overlay_manifest` and `I_drill` in
[profiles/run-template.yaml](profiles/run-template.yaml) before testing.

## Core cases

The overlay adds one core case to TPA-4 (TPA-011.05) and one to TPA-9 (TPA-007.05);
see [TOP10.md](TOP10.md).

## Open for public review

- OT-7's rule to record the test environment (class P) and the OT core selection.
- ISA/IEC 62443-2-4 (edition 2.0, 2023) and 62443-3-2: alignment is by topic only.
  No clause is cited until its primary text has been checked.
- Not included because no source was found: a published I_drill value, a
  two-person rule for emergency activation, and OT-specific parameter ceilings.
