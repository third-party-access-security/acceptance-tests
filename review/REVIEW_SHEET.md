# Review sheet

Use this sheet for a structured review of suite version v0.1-review.12.
Copy it, fill it in and attach it to an issue, or answer row by row in
separate issues. See CONTRIBUTING.md.

## How to answer

For each row, answer **Agree**, **Disagree** or **Cannot judge**. For a
Disagree, add the reason and either a source or a counterexample that someone
else can reproduce. Add rows for anything the sheet does not ask about.

## A. Core case selection (rules C4 to C6)

The three rules, from BASIS.md:

- **C4.** The case is failure-seeking. It passes only if a seeded or
  discovered violation is denied, stopped or detected.
- **C5.** The result rests on an observation independent of the product's own
  console or the adopter's declaration.
- **C6.** Where two cases meet the other rules equally, the one needing no
  fault injection or special equipment is preferred.

| Item | Core case | Failure it looks for | C4 | C5 | C6: is there a simpler case that would catch the same failure? |
| --- | --- | --- | --- | --- | --- |
| TPA-1 | TPA-001.02 | Unverified or shared identity admitted | | | |
| TPA-1 | TPA-008.02 | Actions not attributable under shared account | | | |
| TPA-2 | TPA-002.03 | Known route skips enforcement | | | |
| TPA-2 | TPA-002.06 | Unknown route exists | | | |
| TPA-3 | TPA-004.03 | Non independent approver accepted | | | |
| TPA-3 | TPA-004.04 | Approved scope changed afterwards | | | |
| TPA-4 | TPA-005.01 | Use outside the approved window | | | |
| TPA-4 | TPA-005.02 | Open session or unused approval survives expiry | | | |
| TPA-4 (OT) | TPA-011.05 | Emergency authority survives its window | | | |
| TPA-5 | TPA-010.02 | Departure not notified or not acted on | | | |
| TPA-5 | TPA-001.04 | Stale access not found by review | | | |
| TPA-6 | TPA-006.05 | Pivot from the approved session | | | |
| TPA-6 | TPA-002.02 | Direct out of scope request | | | |
| TPA-7 | TPA-003.02 | Weaker sign in accepted | | | |
| TPA-7 | TPA-003.05 | Target secret exposed to the client | | | |
| TPA-8 | TPA-009.02 | Evidence rewritten by one actor | | | |
| TPA-8 | TPA-009.04 | Work continues with no evidence path | | | |
| TPA-9 | TPA-007.04 | Stop not enforced when client or node is cut off | | | |
| TPA-9 | TPA-005.03 | External input continues after the end | | | |
| TPA-9 (OT) | TPA-007.05 | Stop is unsafe for the process | | | |
| TPA-10 | TPA-012.07 | Approval forged by agent controlled data | | | |
| TPA-10 | TPA-014.04 | Enforcement depends on the model refusing | | | |

Five core cases are marked as higher effort: TPA-002.06 and TPA-009.02 need
independent data sources, TPA-005.01 needs a controlled clock, and TPA-007.04
and TPA-009.04 need fault injection.

Questions for the selection as a whole:

1. Is there a failure named in an item's question that neither of its core
   cases would catch?
2. Could a deployment pass both core cases of an item and still have the
   problem the item describes? If so, how?
3. Does any core case favor one architecture over another that would be
   equally safe?

## B. Basis register

BASIS.md marks each parameter and requirement with a class: **S** the source
states it, **T** the source leaves the value or method open and the suite
fixes it, **P** a project rule.

| Question | Answer | Reason, source or counterexample |
| --- | --- | --- |
| Is any row marked S where the cited text does not say what the row claims? | | |
| Is any row marked T or P that a source you know states outright? | | |
| The suite publishes no numeric values; each parameter is set by the adopter. Is there a parameter where that leaves a result meaningless? | | |
| Several cited controls are in no SP 800-53B baseline and are listed as project selections. Is any of them wrongly presented as an obligation elsewhere in the suite? | | |
| Is a source missing that practitioners in your field would expect to see cited? | | |

## C. OT overlay

| Requirement | Workable on a real site? | Could following it harm safety or availability? | Comment |
| --- | --- | --- | --- |
| OT-1 Zone failure behavior | | | |
| OT-2 Local operations involvement | | | |
| OT-3 Shared device accounts | | | |
| OT-4 Supervision where filtering is impossible | | | |
| OT-5 Emergency maintenance route | | | |
| OT-6 Zones, conduits and landing points | | | |
| OT-7 Safe testing | | | |
| OT-8 OT parameters | | | |

Questions for the overlay as a whole:

1. Is there an OT condition the overlay does not cover and that changes how a
   test must be run?
2. Is any core case unsafe to run in the way the suite describes, even with
   OT-7 applied?

## About you

| Field | Your answer |
| --- | --- |
| Name as you want it published, or "do not name me" | |
| Employer (optional) | |
| Any affiliation with a supplier of access products | |
| Parts reviewed (A, B, C) | |
| Suite version reviewed | |
