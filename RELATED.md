# Relation to other lists

Other published lists touch parts of this scope. This page says how this
draft relates to three of them and how far each was read. It is a comparison
by title and stated scope only. The item texts have not been compared line by
line; see "Not compared" below.

## What is different here

The lists below name risks. This draft names ten risks for one access path
(an outside party reaching systems it does not own) and attaches two
acceptance tests to each, so that a claim can be checked. It is narrower than
those lists and goes further into how to test.

## OWASP Operational Technology Top 10 (S18)

A list of ten OT security risks. The published version describes itself as
an alpha, with items agreed by expert discussion and a ranking its authors
call subjective.

| Their item, by title | Related items here | How they relate |
| --- | --- | --- |
| Unknown Assets and Unmanaged External Access | TPA-2 | Same concern for the external-access half. This draft adds tests for whether a route outside the inventory exists and whether every route enforces the same policy. |
| Inadequate Supplier/Supply Chain Management | All | They cover supplier management broadly. This draft covers only the access a supplier is given. |
| Insufficient Access Control | TPA-1, TPA-3, TPA-4, TPA-6, TPA-7 | They cover access control in OT generally. This draft covers it for outside parties. |
| Missing Incident Detection/Reaction Capabilities | TPA-8, TPA-9 | Overlap is limited to records of outside sessions and the ability to stop one. |
| Broken Zones and Conduits Design | TPA-2, TPA-6; OT-6 | This draft asks where an outside session lands and which conduits it crosses. |

Their other five items (devices with known vulnerabilities, loss of
availability, missing awareness, components with insufficient security
capabilities, missing hardening) are outside this draft's scope.

## OWASP Non-Human Identities Top 10 - 2025 (S19)

A list of ten risks of non-human identities such as service accounts and
access keys, written for application developers and ranked with the OWASP
Risk Rating Methodology.

| Their item, by title | Related items here | How they relate |
| --- | --- | --- |
| NHI1 Improper Offboarding | TPA-5 | Same failure, for a supplier's people and workload identities. |
| NHI3 Vulnerable Third-Party NHI | TPA-10 and the agent profile | They cover third-party non-human identities in software. This draft covers a supplier's automated callers that act on your systems. |
| NHI4 Insecure Authentication | TPA-7 | Same concern, for outside callers. |
| NHI5 Overprivileged NHI | TPA-6 | Related: reach beyond what was approved. |
| NHI7 Long-Lived Secrets | TPA-4 | Related: access that outlives its purpose. |
| NHI10 Human Use of NHI | TPA-1 | Related: actions that cannot be traced to a person. |

Their other items (secret leakage, insecure cloud deployment configurations,
environment isolation, NHI reuse) have no direct counterpart here.

## OWASP Top 10 for LLM Applications 2025 (S08)

TPA-10 and the agent profile draw on LLM06, Excessive Agency. That list
covers risks of applications built on language models. This draft covers one
situation: a supplier's agent acting on your systems, where approval and
enforcement must sit outside the model.

## Not compared

- The item texts of S18 and S19 were not read in full. For S18, only the
  item titles, status, license and method statement were read. For S19, only
  the item titles and the project description were read.
- The mappings above are the author's reading of titles. They are not
  endorsed by the projects named.
- Other lists and frameworks may overlap with this draft and are not listed.

If a mapping here is wrong, please say so. See CONTRIBUTING.md.
