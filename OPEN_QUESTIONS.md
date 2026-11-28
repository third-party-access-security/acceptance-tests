# Open questions

These are the points where the draft is weakest or undecided. Comments on
them are the most useful. See CONTRIBUTING.md for how to comment.

## Not yet checked by anyone but the author

1. **Core case selection.** Rules C4 to C6 in BASIS.md are judgments. Only the
   author has applied them to the 22 core cases. Could a deployment pass both
   core cases of an item and still have the problem the item describes?
2. **OT overlay.** OT-1 to OT-8 have not been reviewed by anyone who operates
   or maintains OT. Are they workable on a real site? Could following any of
   them harm safety or availability?
3. **Basis classes.** Each parameter and requirement is marked S, T or P in
   BASIS.md. Is any row marked S where the cited text does not say what the
   row claims?
4. **No run against a real system.** The automated checks cover document
   structure and a small in-memory example. One example run against a small
   OpenSSH lab is in examples/openssh-lab: ten core cases, three passed, seven
   failed. No case has been run against a real deployment. Are the lab's
   pass and fail judgments right?

## Sources not verified

5. ISA/IEC 62443-2-4 and 62443-3-2 are not cited because their text was not
   available to check. Does that leave a gap a practitioner would notice?
6. PCI DSS v4.0.1 requirement 8.2.7 was read from a third-party hosted copy.
7. The reuse terms of cited sources other than MITRE ATT&CK have not been
   reviewed.

## Design choices open to challenge

8. **Are these the right ten?** The Top 10 items are a project selection.
   There is no incident data or practitioner survey behind them yet, so they
   are numbered, not ranked.
9. **No published values.** The suite sets no numeric value for any
   parameter; the adopter declares each one. Does that leave any result
   meaningless?
10. **IT and OT in one specification.** OT is an overlay on a common base,
    not a separate document. Is anything lost that way?
11. **Deferred cases.** Three candidate cases are not written yet: default
    denial of operations not on an allowed list, a change between approval
    and execution, and misleading display of the operation shown to an
    approver. Should any of them be core?

## Relation to other lists

12. RELATED.md compares this draft with three other published lists by item
    title and stated scope only. Their item texts were not read in full. Is
    any mapping there wrong, and is a list missing?
13. Each Top 10 item now carries an illustrative example. The examples are
    invented to show the failure; they are not reported incidents. Is any of
    them unrealistic or misleading?

## Governance

14. Eight items now list real incidents on public record. TPA-3 gained the 2015
    Ukrainian grid attack (CISA alert IR-ALERT-H-16-056-01); it fits because
    stolen credentials alone opened remote control and CISA's lessons ask for
    operator-controlled, time-limited access, but it is not a case of a vendor
    approving its own session. A search on 2026-11-29 of government advisories,
    court records and legislative records found no case for TPA-9 (sessions you
    cannot stop) or TPA-10 (AI agents that skip the human). For TPA-10 the known
    public case is a July 2025 incident in which a vendor's AI coding agent
    deleted a customer's production database during a declared code freeze; it
    is documented only by the people involved and the press, which the
    public_cases rule does not accept. Should that rule admit a supplier's own
    public post-incident statement? Do you know a citable case for TPA-9 or
    TPA-10? Is any listed case a poor fit?
15. The sole maintainer works for a supplier of access products and decides
    alone, including on comments that affect how such products are tested.
    Each such disposition says so. Who should share those decisions is not
    set. See MAINTAINERS.md.
16. No formal comment round is open. The rules for one (length, notice,
    number of rounds, number of reviewers) are not set; see "Not set yet" in
    GOVERNANCE.md.
17. The practitioner survey has no minimum number of responses below which
    a ranking would be withheld. No basis for such a number has been found.
