# Core self-assessment record

Suite: v0.1-review.12

Use this record when the organization that supplies or operates an access
system runs the Top 10 core cases against one deployment of it. It is a
self-assessment of that deployment, in that configuration, on that date. It is
not a certification, a product rating or a full-profile acceptance result. For
a full deployment acceptance record, use template.md and cases-template.md.

The rules below apply the claim and labeling rules in GOVERNANCE.md.

## About this run

| Field | Value |
| --- | --- |
| Product and version | REQUIRED |
| Deployment identifier and configuration digest | REQUIRED |
| Deployment boundary (identity, access service, networks, targets, evidence store) | REQUIRED |
| Profile | SELECT: BASE-HUMAN or AGENT-HUMAN-GATED |
| OT overlay applies | SELECT: yes or no |
| Parameter values used, each with its source (see BASIS.md) | REQUIRED |
| Run by (name, organization) | REQUIRED |
| Relationship to the product | SELECT: supplier, reseller or partner, operator, customer, none |
| Reviewed by someone with no such relationship | SELECT: no, or name and organization |
| Run dates | REQUIRED |
| Evidence location | REQUIRED |

## Rules

1. **Record what was observed.** A FAIL stays a FAIL. A fix is a new run, with a
   new version or configuration and a new date, in a new record.
2. **Every NOT_RUN gives a reason.** Every N/A cites the profile or overlay rule
   that makes the case not applicable.
3. **The result belongs to this deployment.** Do not present it as a property of
   the product in general.
4. **No score, percentage, ranking or comparison** with other products or
   suppliers. Do not write "compliant", "conformant" or "certified".
5. **Publish all of it or none of it.** If any result is published, publish the
   whole table, FAIL and NOT_RUN rows included, with this header.
6. **Report problems with the specification separately.** If a case is unclear,
   impossible to run or seems wrong, open an issue (see CONTRIBUTING.md) and
   state the relationship above. Do not change the case in this record.

## Results

| Item | Core case | Failure it looks for | Result | What was observed | Evidence | Date |
| --- | --- | --- | --- | --- | --- | --- |
| TPA-1 | TPA-001.02 | Unverified or shared identity admitted | NOT_RUN | | | |
| TPA-1 | TPA-008.02 | Actions not attributable under shared account | NOT_RUN | | | |
| TPA-2 | TPA-002.03 | Known route skips enforcement | NOT_RUN | | | |
| TPA-2 | TPA-002.06 | Unknown route exists | NOT_RUN | | | |
| TPA-3 | TPA-004.03 | Non independent approver accepted | NOT_RUN | | | |
| TPA-3 | TPA-004.04 | Approved scope changed afterwards | NOT_RUN | | | |
| TPA-4 | TPA-005.01 | Use outside the approved window | NOT_RUN | | | |
| TPA-4 | TPA-005.02 | Open session or unused approval survives expiry | NOT_RUN | | | |
| TPA-4 (OT) | TPA-011.05 | Emergency authority survives its window | NOT_RUN | | | |
| TPA-5 | TPA-010.02 | Departure not notified or not acted on | NOT_RUN | | | |
| TPA-5 | TPA-001.04 | Stale access not found by review | NOT_RUN | | | |
| TPA-6 | TPA-006.05 | Pivot from the approved session | NOT_RUN | | | |
| TPA-6 | TPA-002.02 | Direct out of scope request | NOT_RUN | | | |
| TPA-7 | TPA-003.02 | Weaker sign in accepted | NOT_RUN | | | |
| TPA-7 | TPA-003.05 | Target secret exposed to the client | NOT_RUN | | | |
| TPA-8 | TPA-009.02 | Evidence rewritten by one actor | NOT_RUN | | | |
| TPA-8 | TPA-009.04 | Work continues with no evidence path | NOT_RUN | | | |
| TPA-9 | TPA-007.04 | Stop not enforced when client or node is cut off | NOT_RUN | | | |
| TPA-9 | TPA-005.03 | External input continues after the end | NOT_RUN | | | |
| TPA-9 (OT) | TPA-007.05 | Stop is unsafe for the process | NOT_RUN | | | |
| TPA-10 | TPA-012.07 | Approval forged by agent controlled data | NOT_RUN | | | |
| TPA-10 | TPA-014.04 | Enforcement depends on the model refusing | NOT_RUN | | | |

Results: PASS, FAIL, NOT_RUN or N/A, as defined in README.md. The case steps
and pass conditions are in definitions/; TOP10.md summarizes them per item.

## How to state the result

If every applicable core case has PASS evidence:

> Deployment [identifier] of [product and version], configuration [digest], was
> self-assessed by [organization, relationship] against the [n] core cases of
> Third-Party Access Security Acceptance Tests v0.1-review.12, [profile, OT
> applicability], on [date]. All [n] applicable core cases passed; evidence in
> [location]. This is a self-assessment of one deployment, not a product
> certification or a full-profile acceptance result.

Otherwise:

> Partial self-assessment. Deployment [identifier] of [product and version],
> configuration [digest], [organization, relationship], Third-Party Access
> Security Acceptance Tests v0.1-review.12, [profile], [date]. FAIL: [case IDs].
> NOT_RUN: [case IDs, with reasons]. Full record: [location].
