# Third-Party Access Security Top 10

Generated from [profiles/top10-core.yaml](profiles/top10-core.yaml) by
`python tools/render_top10.py`. Edit the YAML, not this file.

Suite: v0.1-review.10. Draft for public review. Items are numbered, not ranked.

Ten ways third-party access to your IT and OT systems goes wrong, each with
one question to ask your vendors, OEMs and service providers. Each item is
backed by two core tests in the acceptance test specification.

**10 risks. 10 questions. 20 core tests.**

## TPA-1 Untraceable vendor operators

**Ask:** Can you trace every action on a shared account back to one named person?

Vendors often share logins on controllers, appliances and jump hosts. When something is changed or breaks, nobody can say who did it, and you cannot remove one person without locking out everyone.

**Good looks like:** Every person signs in as themselves; shared target accounts are brokered, and each action is tied to an individual session.

**In OT:** Where a device supports only one shared account and no MFA, authenticate each person at the access boundary first and tie every action to that session. Change the shared password when the people who know it change. (SP 800-53 IA-2(5), AC-2(9), IA-5(i))

Core tests: TPA-001.02, TPA-008.02

## TPA-2 Unmanaged back doors

**Ask:** Is there any way in that is not on your access inventory?

Remote tools installed by a vendor, modems, port forwards and direct VPNs bypass the controls you tested. A policy enforced on one route is not enforced.

**Good looks like:** Every route enforces the same policy, and the inventory is checked against independent discovery, including the access provider's own support access.

**In OT:** Describe routes as zones and conduits and show where each session lands. Discover routes passively unless the asset owner approves a scan that was tested offline first. (SP 800-53 SA-9(2); SP 800-82r3 6.3.2.4)

Core tests: TPA-002.03, TPA-002.06

## TPA-3 Self-contained approval

**Ask:** Is access approved by someone on your side, for exactly this job?

If the vendor's own manager or a colleague can approve, approval is a formality. If an approved request can be changed afterwards, the approval means nothing.

**Good looks like:** An approver appointed by the asset owner approves a fixed person, target, scope and time window. Any change needs a new approval.

**In OT:** Tell local operations about each planned session before it starts, and let them see and disconnect it. (SP 800-53 MA-4(5)(b); SP 800-82r3 6.2.10)

Core tests: TPA-004.03, TPA-004.04

## TPA-4 Access that outlives the job

**Ask:** When the job, the window or the emergency ends, does access really end?

Standing vendor access is a common way in. Caches, queued jobs, restarts and emergency accounts quietly keep it alive.

**Good looks like:** Time-limited grants, checked when the action runs, that do not come back after expiry, restart or re-enablement.

**In OT:** SP 800-82r3 expects temporary vendor access in critical situations. Register an emergency route, make it expire on its own, and test it at the frequency you define. (SP 800-82r3 6.2.10; SP 800-53 AC-2(2), CP-4)

Core tests: TPA-005.01, TPA-005.02
OT overlay adds: TPA-011.05

## TPA-5 Departures you never hear about

**Ask:** How soon do you learn that a vendor engineer has left, and how soon is their access gone?

Your revocation is only as fast as the supplier's notice. Five-minute revocation after three months of silence is three months of exposure.

**Good looks like:** A contractual notice deadline, regular re-confirmation of each person's employer, and revocation of every session, token and delegated path.

**In OT:** Apply the supplier's duty to report transfers and terminations to every engineer it may send, and confirm the authorization is still valid before each remote window. (SP 800-53 PS-7(d), AC-2(i))

Core tests: TPA-010.02, TPA-001.04

## TPA-6 Lateral movement from the maintained asset

**Ask:** From the system the vendor maintains, can they reach anything else?

Maintenance sessions land on engineering workstations and jump hosts that can see far more than the job needs.

**Good looks like:** The real destination, command and file transfer stay inside the approved scope, whatever tool or channel is used.

**In OT:** ATT&CK for ICS lists Remote Services (T0886) and Lateral Tool Transfer (T0867) for lateral movement. Where a tool cannot be filtered command by command, limit the session to approved targets and time, and supervise or record it in full. (SP 800-53 MA-5(c), AU-14)

Core tests: TPA-006.05, TPA-002.02

## TPA-7 Phishable sign-in and handed-over passwords

**Ask:** Could a phished vendor engineer get in, and do you give vendors your passwords?

Push prompts and one-time codes can be phished. Shared passwords leak and are rarely changed.

**Good looks like:** Phishing-resistant MFA with no weaker fallback, and target credentials that stay inside the access boundary or are short-lived and bound to the holder.

**In OT:** Where devices cannot do MFA, apply it at the access boundary. Change default passwords before first use. (SP 800-82r3 App. F, IA-2(1) OT discussion; SP 800-53 IA-5(e))

Core tests: TPA-003.02, TPA-003.05

## TPA-8 Records that can be lost or rewritten

**Ask:** If recording stops, does privileged work stop too? Can anyone rewrite the record?

Without trustworthy records there is no investigation, no accountability and nothing to show an auditor.

**Good looks like:** Tamper-evident records under separate control, and no new privileged work without a primary or pre-approved backup evidence path.

**In OT:** SP 800-53 allows a degraded mode when an alternate logging capability exists. Agree that path in advance, so urgent maintenance can continue and be reconciled later. (SP 800-53 AU-5(4))

Core tests: TPA-009.02, TPA-009.04

## TPA-9 Sessions you cannot stop, or cannot stop safely

**Ask:** Can you cut a session now, everywhere, and is the plant still safe afterwards?

A stop button that only updates a console is not a stop. In OT an abrupt cut can be unsafe, but finishing safely must not mean the outsider keeps typing.

**Good looks like:** Enforced termination within an agreed deadline. External input ends at once; any safe completion is done by the local operator under an agreed procedure.

**In OT:** SP 800-82r3 says a remote disconnect should not impact OT operations. Agree per zone what stops at once and who finishes the current step, and test it on a test system or in an approved window. (SP 800-82r3 App. F, AC-17(9) OT discussion; 6.2.4.1)

Core tests: TPA-007.04, TPA-005.03
OT overlay adds: TPA-007.05

## TPA-10 AI agents that skip the human

**Ask:** Is every privileged action by an AI agent approved by a person and enforced outside the model?

Agents act fast, repeat, delegate and follow instructions hidden in what they read. A model that refuses is not a control.

**Good looks like:** Per-action human approval bound to the exact operation, enforced at the access boundary, with secrets kept out of what the model sees.

**In OT:** If an agent can write to a controller or safety setting, treat each write as a privileged action that needs a person's approval before it runs. (OWASP LLM06:2025, mitigation 6)

Core tests: TPA-012.07, TPA-014.04
Applies only in the AGENT-HUMAN-GATED profile.

## How to use this list

- **Procurement and vendor reviews:** ask the ten questions. A vague answer is a finding.
- **Acceptance testing:** run the core tests for your profile: two per item, plus
  2 more where the OT overlay applies. Full acceptance uses every case in the
  selected profile.
- **Home:** <https://thirdpartyaccess.org/top10> (not live yet).
- **Scope:** people and automated callers from suppliers, OEMs and managed service
  providers, in IT and OT. TPA-10 applies only where AI agents are used.

## Status

Items are numbered, not ranked: there is no incident data or practitioner vote
behind an order yet. The ten items and the core cases are project selections;
the selection rule and its basis are in [BASIS.md](BASIS.md). This list is an
awareness document, not a certification. Passing the core tests does not mean
the whole specification was met.
