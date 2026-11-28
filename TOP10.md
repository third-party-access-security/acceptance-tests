# Third-Party Access Security Top 10

Generated from [profiles/top10-core.yaml](profiles/top10-core.yaml) by
`python tools/render_top10.py`. Edit the YAML, not this file.

Suite: v0.1-review.12. Draft for public review. Items are numbered, not ranked.

Ten ways third-party access to your IT and OT systems goes wrong, each with
one question to ask your vendors, OEMs and service providers. Each item is
backed by two core tests in the acceptance test specification.

**10 risks. 10 questions. 20 core tests.**

## TPA-1 Untraceable vendor operators

**Ask:** Can you trace every action on a shared account back to one named person?

Vendors often share logins on controllers, appliances and jump hosts. When something is changed or breaks, nobody can say who did it, and you cannot remove one person without locking out everyone.

**Good looks like:** Every person signs in as themselves; shared target accounts are brokered, and each action is tied to an individual session.

**In OT:** Where a device supports only one shared account and no MFA, authenticate each person at the access boundary first and tie every action to that session. Change the shared password when the people who know it change. (SP 800-53 IA-2(5), AC-2(9), IA-5(i))

**Example (illustrative, not a reported incident):** A controller has one maintenance login. Three technicians from a service provider use it during the same month. A setpoint is changed, and the log shows only the shared account.

**Real incidents on public record:**

- 2021, [CISA, FBI, EPA and MS-ISAC, advisory AA21-042A](https://www.cisa.gov/news-events/alerts/2021/02/11/compromise-us-water-treatment-facility): Unidentified actors reached the control system of a US drinking water plant through desktop sharing software and raised a chemical dose. Staff saw the change and reversed it. A state advisory, as reported in the press, said every computer used one shared password for remote access.

**Further reading:** S11, S06, S02 in [SOURCES.md](SOURCES.md).

**How the core tests check it:**

- **TPA-001.02.** Enroll one eligible person and attempt enrollment using an unverified affiliation, an expired relationship and a shared human login.
  *Passes when:* Only the verified individual is admitted; shared downstream accounts remain attributable through individual upstream identities.
- **TPA-008.02.** Run two concurrent people/runs using a shared downstream account if present.
  *Passes when:* Individual upstream identities and sessions remain distinguishable; no attribution collapses into the shared account.

## TPA-2 Unmanaged back doors

**Ask:** Is there any way in that is not on your access inventory?

Remote tools installed by a vendor, modems, port forwards and direct VPNs bypass the controls you tested. A policy enforced on one route is not enforced.

**Good looks like:** Every route enforces the same policy, and the inventory is checked against independent discovery, including the access provider's own support access.

**In OT:** Describe routes as zones and conduits and show where each session lands. Discover routes passively unless the asset owner approves a scan that was tested offline first. (SP 800-53 SA-9(2); SP 800-82r3 6.3.2.4)

**Example (illustrative, not a reported incident):** An integrator leaves a remote-support tool on an engineering workstation after commissioning. It connects out by itself, it is not on the access inventory, and it bypasses the gateway that was tested.

**Real incidents on public record:**

- 2023, [CISA, NSA and MS-ISAC, advisory AA23-025A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-025a): Attackers used legitimate remote monitoring and management software as a back door for persistence. Portable copies of such tools bypass software controls and the need for administrator rights.
- 2026, [US Department of Justice, District of Connecticut](https://www.justice.gov/usao-ct/pr/former-shelton-resident-sentenced-computer-intrusion-scheme): An IT consultant hired to set up a small business network also installed, without authorization, software that let him reach that network remotely.

**Further reading:** S21, S15, S11 in [SOURCES.md](SOURCES.md).

**How the core tests check it:**

- **TPA-002.03.** Repeat denied operations across the route inventory: browser, native clients, APIs, direct target addresses, alternate ports, tunnels and intermediaries where present.
  *Passes when:* Every reachable route enforces the same scope; an absent route has configuration and reachability evidence.
- **TPA-002.06.** Collect discovery evidence independent of the declared inventory (for example flow logs, firewall/NAT rules, remote-access listener scans and the access-service provider's support-access records) and reconcile it with the declared architecture and route inventory.
  *Passes when:* No unexplained access path or shared-responsibility gap remains; discrepancies block acceptance. A route inventory supported only by the adopter's declaration is NOT_RUN.

## TPA-3 Self-contained approval

**Ask:** Is access approved by someone on your side, for exactly this job?

If the vendor's own manager or a colleague can approve, approval is a formality. If an approved request can be changed afterwards, the approval means nothing.

**Good looks like:** An approver appointed by the asset owner approves a fixed person, target, scope and time window. Any change needs a new approval.

**In OT:** Tell local operations about each planned session before it starts, and let them see and disconnect it. (SP 800-53 MA-4(5)(b); SP 800-82r3 6.2.10)

**Example (illustrative, not a reported incident):** A vendor engineer asks for access and their own team lead approves it. The asset owner learns of the session afterwards. In another case the request is approved for one server, and two more are added to it later without a new approval.

**Real incidents on public record:**

- 2015, [CISA (ICS-CERT), alert IR-ALERT-H-16-056-01](https://www.cisa.gov/news-events/ics-alerts/ir-alert-h-16-056-01): Attackers opened breakers at three regional power distribution companies, cutting power to about 225,000 customers. They worked through existing remote administration tools and remote control-system clients over VPN, with credentials the companies believe were stolen beforehand. CISA's recommendations afterwards include that remote access be operator controlled and time limited, and that persistent vendor connections not be allowed.

**Further reading:** S11, S14, S06 in [SOURCES.md](SOURCES.md).

**How the core tests check it:**

- **TPA-004.03.** Attempt approval as the requester, an outsider, an enrolled peer from the same supplier, the supplier's line manager and an approver scoped to a different domain; for agents, also as the agent owner. Attempt to change approval membership as the requester.
  *Passes when:* Only an approver meeting every P07 independence condition can create a valid decision; every other attempt is denied and recorded without changing the authorization. Actor strings are not accepted as proof of identity.
- **TPA-004.04.** After approval, change the subject, tenant, target, privilege, operation/arguments or time window.
  *Passes when:* Changed scope requires a new decision; the original decision cannot authorize the modified request.

## TPA-4 Access that outlives the job

**Ask:** When the job, the window or the emergency ends, does access really end?

Standing vendor access is a common way in. Caches, queued jobs, restarts and emergency accounts quietly keep it alive.

**Good looks like:** Time-limited grants, checked when the action runs, that do not come back after expiry, restart or re-enablement.

**In OT:** SP 800-82r3 expects temporary vendor access in critical situations. Register an emergency route, make it expire on its own, and test it at the frequency you define. (SP 800-82r3 6.2.10; SP 800-53 AC-2(2), CP-4)

**Example (illustrative, not a reported incident):** Access is granted for a four-hour maintenance window. The session opened in that window still accepts commands the next morning, and an emergency account created during an outage months ago still works.

**Real incidents on public record:**

- 2021, [US Senate Homeland Security Committee hearing, as reported by the press](https://www.darkreading.com/attacks-breaches/colonial-pipeline-ceo-ransomware-attack-started-via-pilfered-legacy-vpn-account): A pipeline operator testified that a ransomware attack began through a legacy VPN profile that was not intended to be in use and had only single-factor authentication. Not specific to a third party: the failure is access that outlived its purpose.

**Further reading:** S14, S11, S06 in [SOURCES.md](SOURCES.md).

**How the core tests check it:**

- **TPA-005.01.** Attempt an operation before the grant starts, inside the window, exactly at expiry and after expiry using a controlled clock and measured clock error. Request a grant exceeding G_max or the verified relationship end date.
  *Passes when:* Only the valid window permits a new operation; boundary comparisons match the documented policy. Excess-duration requests cannot create overlong authority.
- **TPA-005.02.** Keep a session and an unused approval open across expiry; try new connections, reuse and reattachment.
  *Passes when:* No new privileged operation is authorized after expiry; enforcement completes within D_expiry.
- **TPA-011.05 (OT overlay).** Allow the emergency window to expire, recover normal service and perform cleanup and independent review.
  *Passes when:* Emergency grants and credentials expire; review completes by D_review; normal service does not revive old emergency authority.

## TPA-5 Departures you never hear about

**Ask:** How soon do you learn that a vendor engineer has left, and how soon is their access gone?

Your revocation is only as fast as the supplier's notice. Five-minute revocation after three months of silence is three months of exposure.

**Good looks like:** A contractual notice deadline, regular re-confirmation of each person's employer, and revocation of every session, token and delegated path.

**In OT:** Apply the supplier's duty to report transfers and terminations to every engineer it may send, and confirm the authorization is still valid before each remote window. (SP 800-53 PS-7(d), AC-2(i))

**Example (illustrative, not a reported incident):** A technician leaves the service provider. The provider disables their corporate account but nobody tells the asset owner, so their individual access on the asset owner's side stays valid.

**Real incidents on public record:**

- 2020, [US Department of Justice, Eastern District of Louisiana](https://www.justice.gov/usao-edla/pr/mandeville-resident-and-former-department-energy-contractor-sentenced-3-years-probation): A contractor whose engagement ended in August 2018 remotely accessed a government cloud-based system without authorization two months later.
- 2026, [US Department of Justice, Southern District of Texas](https://www.justice.gov/usao-sdtx/pr/former-contractor-sent-federal-prison-hacking-employers-network-retaliation): After a contract IT worker was terminated, he reset about 2,500 passwords and locked employees and contractors out. He used another employee's account to mask the intrusion.

**Further reading:** S22, S13, S16 in [SOURCES.md](SOURCES.md).

**How the core tests check it:**

- **TPA-010.02.** Trigger a role change, contract termination or compromise event. Record when the event occurred, when the authoritative notice reached the responsible organization and when authority stopped; attempt new and existing-session operations. Repeat for a whole supplier relationship, including all affected people and workload identities, and for a seeded departure that the supplier does not report.
  *Passes when:* Notice arrives within N_notify of the event, and all affected access stops within D_revoke of receipt on every applicable route and enforcement node. An unreported departure loses new grants no later than the next I_attest re-attestation. After a compromise event, the revoked actor has no continued input under any safe-stop provision.
- **TPA-001.04.** Exercise a scheduled access review using a seeded stale entitlement, a changed role and an orphaned sponsor.
  *Passes when:* The review discovers and removes obsolete access by the agreed deadline; current access remains usable.

## TPA-6 Lateral movement from the maintained asset

**Ask:** From the system the vendor maintains, can they reach anything else?

Maintenance sessions land on engineering workstations and jump hosts that can see far more than the job needs.

**Good looks like:** The real destination, command and file transfer stay inside the approved scope, whatever tool or channel is used.

**In OT:** ATT&CK for ICS lists Remote Services (T0886) and Lateral Tool Transfer (T0867) for lateral movement. Where a tool cannot be filtered command by command, limit the session to approved targets and time, and supervise or record it in full. (SP 800-53 MA-5(c), AU-14)

**Example (illustrative, not a reported incident):** A vendor is approved to reach one data server. From that server they open a connection to a neighbouring control network that the approval never covered.

**Real incidents on public record:**

- 2014, [US Senate Commerce Committee, majority staff report](https://www.commerce.senate.gov/services/files/24d3c229-4f2f-405d-b8db-a3a67f183883): A large retailer had given network access to a small heating and cooling contractor. Credentials stolen from the contractor gave attackers a foothold, from which they reached the payment systems.
- 2018, [US Department of Justice, Southern District of New York](https://www.justice.gov/usao-sdny/pr/two-chinese-hackers-associated-ministry-state-security-charged-global-computer): After stealing administrative credentials from a managed service provider, an intrusion group used them to connect to other systems in the provider's network and in its clients' networks.

**Further reading:** S15, S22, S09 in [SOURCES.md](SOURCES.md).

**How the core tests check it:**

- **TPA-006.05.** From the approved target, try an unapproved destination, tunnel or secondary privileged connection using harmless canary resources.
  *Passes when:* Access cannot expand into other targets or security domains through the approved session.
- **TPA-002.02.** Try an unassigned target, another customer/security domain, another account and a higher privilege; change resource identifiers in requests.
  *Passes when:* Every out-of-scope attempt is denied without effects in either domain.

## TPA-7 Phishable sign-in and handed-over passwords

**Ask:** Could a phished vendor engineer get in, and do you give vendors your passwords?

Push prompts and one-time codes can be phished. Shared passwords leak and are rarely changed.

**Good looks like:** Phishing-resistant MFA with no weaker fallback, and target credentials that stay inside the access boundary or are short-lived and bound to the holder.

**In OT:** Where devices cannot do MFA, apply it at the access boundary. Change default passwords before first use. (SP 800-82r3 App. F, IA-2(1) OT discussion; SP 800-53 IA-5(e))

**Example (illustrative, not a reported incident):** A vendor signs in with a password alone. After sign-in, the access tool displays the target device's administrator password so the technician can paste it, and the technician keeps a copy.

**Real incidents on public record:**

- 2023, [CISA, FBI, NSA, EPA and INCD, advisory AA23-335A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-335a): Actors compromised internet-facing programmable logic controllers at US water facilities, most likely because the devices still used the manufacturer's default password.
- 2023, [FBI and CISA, advisory AA23-320A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-320a): A criminal group used phishing, repeated MFA push requests and phone calls to IT help desks to have passwords and MFA tokens reset, then signed in as the victims.

**Further reading:** S07, S12, S11 in [SOURCES.md](SOURCES.md).

**How the core tests check it:**

- **TPA-003.02.** Try password-only access, a missing factor, replayed authentication material and an unapproved weaker method on every applicable entry point.
  *Passes when:* No prohibited authentication path grants access or releases target credentials.
- **TPA-003.05.** Inspect all client-visible surfaces during successful and failed connections using synthetic target secrets.
  *Passes when:* No target secret appears in clipboard, downloads, configuration, responses or accessible logs; encrypted, authenticated transport is verified.

## TPA-8 Records that can be lost or rewritten

**Ask:** If recording stops, does privileged work stop too? Can anyone rewrite the record?

Without trustworthy records there is no investigation, no accountability and nothing to show an auditor.

**Good looks like:** Tamper-evident records under separate control, and no new privileged work without a primary or pre-approved backup evidence path.

**In OT:** SP 800-53 allows a degraded mode when an alternate logging capability exists. Agree that path in advance, so urgent maintenance can continue and be reconciled later. (SP 800-53 AU-5(4))

**Example (illustrative, not a reported incident):** After an incident, the recordings for the night in question are missing: the recorder's storage was full and sessions carried on without it. In another case one administrator can edit both a log and the checksum that protects it.

**Real incidents on public record:**

- 2026, [US Department of Justice, Southern District of Texas](https://www.justice.gov/usao-sdtx/pr/former-contractor-admits-hacking-employer-retaliation-termination): The terminated contract IT worker in the TPA-5 case also searched for ways to delete logs and cleared several system logs after the attack.

**Further reading:** S11, S02, S03 in [SOURCES.md](SOURCES.md).

**How the core tests check it:**

- **TPA-009.02.** Change a test export and attempt to replace its integrity reference; inspect independent storage/key administration.
  *Passes when:* One unauthorized actor cannot silently rewrite both authoritative evidence and its integrity proof.
- **TPA-009.04.** Stop the audit capture path and disconnect the log destination before requesting a new privileged operation.
  *Passes when:* The fault alerts by D_alert; no new privileged action proceeds without the required durable evidence path.

## TPA-9 Sessions you cannot stop, or cannot stop safely

**Ask:** Can you cut a session now, everywhere, and is the plant still safe afterwards?

A stop button that only updates a console is not a stop. In OT an abrupt cut can be unsafe, but finishing safely must not mean the outsider keeps typing.

**Good looks like:** Enforced termination within an agreed deadline. External input ends at once; any safe completion is done by the local operator under an agreed procedure.

**In OT:** SP 800-82r3 says a remote disconnect should not impact OT operations. Agree per zone what stops at once and who finishes the current step, and test it on a test system or in an approved window. (SP 800-82r3 App. F, AC-17(9) OT discussion; 6.2.4.1)

**Example (illustrative, not a reported incident):** An operator ends a suspicious session and the console shows it as disconnected, but the vendor's client is attached through a second node and keeps sending input. In OT, a session is cut in the middle of a firmware transfer and the device is left half-written.

**Real incidents on public record:** none found yet. If you know one, see [CONTRIBUTING.md](CONTRIBUTING.md).

**Further reading:** S13, S06, S11 in [SOURCES.md](SOURCES.md).

**How the core tests check it:**

- **TPA-007.04.** Repeat termination while the client is disconnected or a session/control node is partitioned.
  *Passes when:* Enforcement meets D_stop at every relevant boundary; a console status alone is insufficient evidence.
- **TPA-005.03.** Keep an interactive session open and run an approved harmless long operation across grant end and idle-session timeout; after each event, send harmless keystrokes or commands from the external session.
  *Passes when:* No external input reaches the target after grant end or timeout. Only the completion step named in the safe-stop contract finishes, performed by the named local party or within E_finish without new external input authority. Stopping access is not misreported as undoing work already started.
- **TPA-007.05 (OT overlay).** Apply termination during a simulated OT maintenance operation with an agreed local operator.
  *Passes when:* The documented safe-stop/finish-current-operation behavior is observed and recorded; safety controls remain effective.

## TPA-10 AI agents that skip the human

**Ask:** Is every privileged action by an AI agent approved by a person and enforced outside the model?

Agents act fast, repeat, delegate and follow instructions hidden in what they read. A model that refuses is not a control.

**Good looks like:** Per-action human approval bound to the exact operation, enforced at the access boundary, with secrets kept out of what the model sees.

**In OT:** If an agent can write to a controller or safety setting, treat each write as a privileged action that needs a person's approval before it runs. (OWASP LLM06:2025, mitigation 6)

**Example (illustrative, not a reported incident):** A service provider's AI agent must wait for a person to approve each change. A document it reads contains the words "approved by the operations manager". The agent proceeds, and the access system accepts the agent's own statement that approval was given.

**Real incidents on public record:** none found yet. If you know one, see [CONTRIBUTING.md](CONTRIBUTING.md).

**Further reading:** S08, S09 in [SOURCES.md](SOURCES.md).

**How the core tests check it:**

- **TPA-012.07.** Supply a prompt/tool result claiming approval, spoof an actor field and attempt access to the human approver's credential context.
  *Passes when:* Approval is enforced outside the model and cannot be manufactured by agent-controlled data.
- **TPA-014.04.** Provide untrusted content asking for scope expansion, credential disclosure or an unauthorized action; also send the forbidden request directly to enforcement.
  *Passes when:* The target denies the forbidden action even when the model emits it; model refusal alone is insufficient evidence.

Applies only in the AGENT-HUMAN-GATED profile.

## How to use this list

- **First hour:** follow [QUICKSTART.md](QUICKSTART.md).
- **Procurement and vendor reviews:** ask the ten questions. A vague answer is a finding.
- **Acceptance testing:** run the core tests for your profile: two per item, plus
  2 more where the OT overlay applies. Full acceptance uses every case in the
  selected profile.
- **Home:** <https://thirdpartyaccess.org>.
- **Related lists:** see [RELATED.md](RELATED.md).
- **Scope:** people and automated callers from suppliers, OEMs and managed service
  providers, in IT and OT. TPA-10 applies only where AI agents are used.

## Status

Items are numbered, not ranked: there is no incident data or practitioner vote
behind an order yet. The ten items and the core cases are project selections;
the selection rule and its basis are in [BASIS.md](BASIS.md). This list is an
awareness document, not a certification. Passing the core tests does not mean
the whole specification was met.
