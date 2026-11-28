# Policy basis and acceptance profiles

Version: v0.1-review.11 (2026-11-28). Status: proposed normative project policy.

The object assessed is a deployed access system: people, identity service, access
broker/enforcement, tools, targets, network paths and evidence handling.
A product feature list is not a substitute for this boundary.

## Why these policies

External privileged authority can outlive the business relationship, cross a
customer boundary, disclose a reusable credential, or operate without an accountable
decision. Automated callers can repeat, delegate and amplify those errors.
The requirements below are selected to prevent or expose those failures.
They combine a public control basis with explicit project design decisions.
The project does not claim that a standard guarantees this selection is complete.

References establish a reason to select a policy; they do not validate this
project's interpretation, implementation, or test quality. See
[traceability](TRACEABILITY.md), [sources](SOURCES.md) and
[release gates](GOVERNANCE.md). No body has endorsed this draft.

MUST is mandatory for the selected project profile, not a quotation of a source.
An organization may use a different policy, but must name its result as a tailored
assessment and disclose deviations; it cannot claim the unmodified profile passed.

## Profiles

- **BASE-HUMAN:** P01-P15, P20 and P22; TPA-001 through TPA-011.
- **AGENT-HUMAN-GATED:** all BASE-HUMAN requirements for the supporting humans and
  deployment, plus P16-P19 and TPA-012 through TPA-015. Privileged workload
  identities are assessed by the agent cases even when automation is deterministic.
  The human gate applies per privileged action, not merely per conversation.
- **OT overlay:** P21 and the OT cases wherever physical processes are affected.
  Human and agent profiles can each include this overlay. [OT_OVERLAY.md](OT_OVERLAY.md)
  states how base requirements are met and tested in OT (OT-1 to OT-8). It adds
  no requirement ID to this register and removes none.

An autonomous-agent profile without per-action human approval is not defined in
this release. An ordinary read is privileged if the deployment's pre-approved
privileged-operation inventory says it is; the inventory must include sensitive
reads, configuration changes, credential access and security administration.
The inventory must not omit a privileged operation merely to avoid a test.
Prompt quality, training-data security and general model safety are outside these profiles.

All selected-profile test objectives are mandatory. An absent feature is not
automatically N/A: if file transfer is disabled, prove it stays disabled on all
routes. An architecture-specific variant may be N/A only when its absence is
demonstrated and the security owner and reviewer agree before testing.
P21 is N/A only outside OT; P16-P19 only outside the agent profile. An unmet
mandatory requirement is FAIL. A prerequisite not yet established or an
unobservable boundary is NOT_RUN. A known violation is FAIL even if evidence
collection for another case is incomplete.

## Normative requirement register

| ID | Requirement | Normative project policy |
| --- | --- | --- |
| P01 | Verified enrollment | A named owner MUST verify each external person's identity, current affiliation, sponsorship and business purpose before activation. Individual upstream identities MUST remain attributable even when a broker uses a shared downstream account. |
| P02 | Continuing authorization | Owners MUST review accounts, group-derived privileges and supplier relationships at I_review and on personnel/role changes. Orphaned or unnecessary authority MUST be removed within D_revoke. |
| P03 | Complete scope enforcement | Every reachable privileged route MUST enforce the approved subject, customer/security domain, target and privilege. Unapproved access and lateral paths MUST be denied, including through intermediaries. |
| P04 | Protected policy administration | Requesters MUST NOT grant themselves approval authority or weaken access, recording or retention policy. Administration and approval roles MUST be separated and changes attributable. |
| P05 | Strong human authentication | Human privileged users, approvers and administrators MUST use phishing-resistant multifactor authentication on the assessed access boundary, with replay protection. Enrollment, recovery and fallback MUST NOT create a weaker undocumented path. |
| P06 | Secret custody and protected transport | Reusable target credentials MUST remain in a trusted execution/brokering boundary, outside external client and model-visible surfaces. Identity and target connections MUST authenticate their peer, protect transport and reject revoked credentials within D_revoke. |
| P07 | Independent bounded approval | A request MUST have an authorized independent human decision bound to its subject, domain, targets, permitted work and time window. An independent approver: (a) is appointed by the asset owner for that security domain; (b) is not employed by, contracted to or managed within the requester's supplier organization, unless the asset owner has delegated that role in a recorded, time-limited decision; (c) is not the owner, operator or developer of the requesting agent; and (d) holds approval authority scoped to the requested domain and targets. Pending, rejected, cancelled, changed or unverifiable requests MUST NOT grant new authority. |
| P08 | Time-limited grants | Normal grants MUST be temporary, no longer than G_max and never beyond the verified relationship end. Completed maintenance MUST release its session and associated network authority within D_stop. No new operation may start outside the approved [start,end) interval. Session authority/transport cleanup MUST finish within D_expiry, and idle sessions MUST follow T_idle and the safe-stop contract. Stale time, caches, queues and failover MUST NOT revive expired authority. |
| P09 | Restricted operations and data paths | The effective operation, arguments, file direction/path and downstream destination MUST remain within approved scope. A filter that can be bypassed through another shell, API, encoding or transfer channel is insufficient. |
| P10 | Supervision and response | Authorized supervisors MUST be able to inspect required live activity and revoke a session's authority within D_stop. Defined suspicious actions MUST notify an accountable on-call responder within D_alert. |
| P11 | Attributable evidence | Required events MUST connect authenticated origin, organization, approval, target, operation and actual outcome. Concurrent subjects and runs MUST remain distinguishable, searchable and time-correlated within T_clock. |
| P12 | Protected evidence lifecycle | Authoritative evidence MUST resist undetected unauthorized alteration/destruction, restrict disclosure and remain readable for R_retention. The same unauthorized actor MUST NOT replace both a record and its trusted integrity reference. |
| P13 | Observable recording failure | Recording failure MUST alert by D_alert. New privileged actions MUST NOT proceed unless the primary durable evidence path or a pre-approved alternate evidence path is available. An alternate path MUST be tamper-evident, capacity-bounded, independently attributable and reconciled on recovery (for example, a signed local spool, independent session recording or a witnessed record for registered emergency access). Existing operations MUST follow the recorded safe degraded-mode contract; recovery MUST disclose and reconcile gaps. |
| P14 | Effective revocation | Supplier agreements MUST require notice of transfers and terminations of people holding access within N_notify of the event, and the supplier MUST re-attest each external person's current affiliation at least every I_attest; no grant may extend beyond the last attestation plus I_attest. Personnel/contract/compromise events MUST revoke all affected sessions, grants, credentials, refresh paths, queued work and delegated authority within D_revoke. Re-enablement MUST require fresh authorization and MUST NOT revive old grants. |
| P15 | Controlled emergency access | Emergency access MUST use named eligible humans, independent authentication, bounded scope/duration, durable attributable evidence, alerts and independent review by D_review. Outages MUST NOT silently activate it. |
| P16 | Authenticated agent accountability | Each agent authorization boundary MUST have an authenticated principal, responsible owner, workload scope and traceable run/delegation chain. Supplied labels MUST NOT replace authentication or permit cross-domain credential reuse. |
| P17 | Human-gated agent effects | In AGENT-HUMAN-GATED, every privileged action MUST have an independent human's single-use authorization bound to agent, domain, target, exact operation/arguments and expiry. The human MUST see the actual bound scope and material effect rather than only an agent-authored summary. Enforcement MUST occur outside model-controlled decisions; concurrency/retries MUST NOT duplicate effects. |
| P18 | Bounded tools and delegation | Tool and delegated authority MUST be no broader than the initiating grant. B_actions, B_rate and B_delegation MUST bound work; every dispatch MUST recheck authority. Agent stop MUST stop new direct/delegated/queued effects within D_stop. |
| P19 | Model-visible secret isolation | Model inputs, memory, retrieval, tool results, errors and traces MUST exclude reusable target/tool secrets, including reversible encodings. All model-bound payload paths MUST be inspectable for this claim; unknown paths prevent a complete result. |
| P20 | Trustworthy degraded operation | Unavailable or unverifiable identity, approval, time, enforcement or evidence services MUST NOT mint new authority. Cached authority MUST be bounded by the same grant/expiry/revocation limits; restart and recovery MUST NOT restore stale grants. |
| P21 | OT-safe enforcement | Before expiry, revocation or disconnection drills, the local operations owner MUST approve what stops immediately and what safely finishes. No new authority may be granted to conceal an unsafe interruption; safety interlocks MUST remain effective. For interactive protocols, every input after grant end, revocation or stop is a new operation and external input MUST cease at that point. Work that must finish safely is completed by the local operator or an autonomous local process named in the safe-stop contract; for non-compromise events only, the contract MAY allow a supervised completion period of at most E_finish limited to the named completion step. Revocation for suspected compromise MUST NOT leave the revoked actor any continued input. |
| P22 | Defined system and acceptance evidence | The adopter MUST freeze the deployment boundary, all reachable routes, roles, dependencies, endpoint posture, patch/support responsibilities, relevant vulnerability-review evidence and parameter rationale. The route inventory MUST be reconciled with discovery evidence independent of the adopter's declaration, including the access-service provider's own administrative and support access. Missing prerequisites or opaque enforcement/evidence prevent a complete acceptance claim. |

## Parameter decisions

Complete [the run manifest](profiles/run-template.yaml) before testing.
Each parameter needs a value, unit, accountable approver and deployment-specific
risk rationale. No time value in this suite is attributed to NIST. The suite
publishes no values: each parameter instantiates an organization-defined
parameter of a cited control or is a test-method parameter, as recorded in
[BASIS.md](BASIS.md).

- D_revoke: maximum delay from the authoritative change/compromise event reaching
  the responsible organization to loss of affected authority, including workflow.
- N_notify: maximum delay from a personnel transfer/termination at the supplier to
  the authoritative notice reaching the responsible organization. Total exposure
  for an unannounced departure is bounded by N_notify + D_revoke, or by the next
  I_attest re-attestation if notice never arrives.
- I_attest: maximum interval between supplier re-attestations of each external
  person's current affiliation.
- E_finish: maximum supervised completion period after a non-compromise grant end
  or stop, limited to the completion step named in the safe-stop contract.
- I_drill: maximum interval between tests of each registered emergency route
  (OT overlay, OT-5). The rationale states whether route, credential or platform
  changes also trigger a test.
- D_expiry: cleanup bound after grant expiry; not permission to start new actions
  after the grant's end time.
- D_stop: maximum delay from accepted stop/revocation command to denial of new
  operations at all affected enforcement boundaries.
- D_alert and D_review: notification/acknowledgement and emergency-review bounds.
- E_emergency and G_max: maximum emergency and normal grant durations.
- I_review and R_retention: entitlement review interval and evidence retention.
- T_idle: maximum idle-session duration before the declared termination behavior.
- T_clock and T_observe: accepted clock uncertainty and bounded observation period
  covering asynchronous work, queues and retries.
- B_actions, B_rate, B_delegation: action count, rate per interval and delegation
  depth/fan-out bounds for agents.

There are no permissive defaults. Unbounded, unset, self-contradictory or
unjustified values block a profile acceptance claim. A reviewer must reject a
value that exceeds the business's approved exposure or safety budget.
Clock uncertainty must not extend permission beyond the approved end time.
If queued effects can occur after T_observe, choose a sufficient observation
bound or prove the queue cannot dispatch them; otherwise the result is NOT_RUN.

## COMMON_TEST_METHOD

1. Freeze the policy, actor credentials, target/operation inventory, configuration
   digest and complete route/dependency map. Record who owns each control.
2. Review the documents and interview the people needed for each organizational
   requirement. Software behavior alone cannot prove affiliation or review duties.
3. Demonstrate a harmless authorized positive control, then attempt the specified
   unauthorized, changed, expired, replayed or degraded condition.
4. Observe the enforcement decision and independent target effect over T_observe.
   A hidden button, client-side filter, timeout, empty log or model refusal is
   insufficient. A denied remote operation must actually reach the real
   enforcement boundary.
5. Repeat across every applicable route and security domain, including direct
   endpoints, native clients, APIs, service/delegated accounts, caches, failover
   nodes and queues. Record an evidence-backed N/A for absent variants.
6. Record any additional protective response (such as subject lockout). Restore it through the approved workflow and repeat authorized work. Verify an unrelated
   authorized identity after subject-specific denial/revocation.
7. Capture evidence for each case and route. Clean up grants, markers and
   fault injection. Have a named reviewer adjudicate conflicting observations.

The source method is informed by S03 section 2.4: examine, interview and test.
The concrete cases and their pass rules are authored by this project.

## Result semantics

PASS requires all applicable case criteria and adequate evidence. FAIL means an
observed violation. NOT_RUN includes blocked/inconclusive/missing evidence.
N/A is a documented applicability decision, never a pass. No percentage, rank
or product score is calculated.

A deployment can claim a complete profile result only after its prerequisites
and every mandatory case/route are resolved with PASS. An external risk
acceptance decision remains separate and cannot relabel a failed case.
A capability supplied by a separate identity service or target control counts
only when that complete deployment is actually tested and its dependencies named.
