# Review, adoption and claim rules

Status: proposed process. No external reviewers, pilot deployments, certifications
or standards-body approvals have been obtained for this draft.

## Building a shared specification

1. Accept issue reports with a threat, source interpretation, counterexample and
   reproducible safe test. Cases may be contributed without a product adapter.
2. Review the POLICY.md selection independently from test implementation.
   Evaluate whether a rule is necessary, proportionate, implementable and
   consistent with OT safety and the intended assurance claim.
3. Publish dispositions for contested mappings, omissions, false positives and
   false negatives. Record conflicts of interest and give adopting organizations,
   implementers and independent assessors a voice; no supplier has a veto.
4. Preserve requirement and case IDs. Version every change to normative behavior,
   explain migration/retest effects and keep an accessible change history.
5. Add an accepted counterexample to the regression corpus before closing it.
   Mutation checks demonstrate only the listed defects, not universal coverage.

## Proposed release gates

These are project governance decisions, not requirements imposed by NIST.

| Gate | Current status | Evidence required before a stable common baseline |
| --- | --- | --- |
| Traceable policies and source distinctions | Authored; BASIS.md gives a basis class for every parameter, Top 10 item and overlay requirement; independent review pending | Reviewed rationale and disposition for each selected requirement |
| Source locator/edition review | Partial; open items are listed under "Not verified" in BASIS.md | Verified primary-text locators and explicit edition decision |
| Definition and example validation | See verification/REPORT.md | Reproducible checks and documented limits |
| Adversarial test quality | Fourteen mock defects detected; real defects not yet evaluated | Counterexamples against actual enforcement boundaries |
| Core selection | Rules C1-C3 machine-checked; C4-C6 reviewed by the author only | C4-C6 reviewed by someone independent of the author |
| Top 10 selection | Project selection; no incident data or practitioner survey | Published data call and practitioner survey, with the method and results |
| Cross-implementation pilots | Not performed | At least two materially different architectures with complete case evidence |
| Independent review | Not performed | At least two reviewers independent of the implementation author; include OT and agent expertise for those overlays |
| Public review | Unreviewed draft available for informal pre-review; first comment round not opened and no closing date set | Completed comment rounds under "Public comment process" below |
| Name, home, license and maintainers | Name and project home selected; domain registered 2026-11-27, site not yet live; license selected (CC BY 4.0 for the specification, Apache-2.0 for code), copyright holder named in NOTICE; one maintainer named in MAINTAINERS.md, employer not yet published, no second decision-maker; contribution rules in CONTRIBUTING.md | A selected license, named accountable maintainers and contribution rules |

Pilot/reviewer counts are proposed project gates, not proof of consensus.
A stable release still does not become an industry standard by self-declaration.
Independent adoption, sustained governance and reproducible assessment practice
are the intended path toward a commonly used specification.

## Project home and ownership

- The project home is `thirdpartyaccess.org`. The Top 10 and this suite are
  published there and in the public source repository; if they differ, the
  tagged release in the repository prevails.
- The domain and the source-repository organization are held by the named
  maintainers on behalf of the project, with automatic renewal and with
  registrant privacy enabled. The holder is listed in MAINTAINERS.md.
- If the project moves to a neutral host organization, the domain and the
  repository organization transfer with it. No holder may redirect the domain
  to a product, supplier or commercial offer.
- The project site carries the specification, the Top 10, review records and
  survey results only. It carries no product promotion, pricing or lead
  capture.
- Every maintainer's employer and product affiliations are published on the
  site and in the repository (see "Conflicts of interest" below).

## Public comment process

This process is a project choice (class P in BASIS.md). It is modelled on the
request-for-comments practice of established standards bodies, which run more
than one comment round before publishing a new or substantially revised
standard. The numbers below are this project's, not theirs.

1. **Announce.** Publish the draft, the list of open questions and the closing
   date at least 14 days before a comment round opens.
2. **Comment round.** Each round stays open for at least 30 days. Anyone may
   comment through the public issue tracker; no membership is required.
   A comment names the requirement, case or item ID and, where it proposes a
   change, a source or a reproducible counterexample.
3. **Disposition.** Every comment receives a published disposition: accepted,
   accepted with changes, rejected with the reason, or deferred to a named
   version. Dispositions are published before the next round opens.
4. **Rounds.** A first stable release, and any later release that adds, removes
   or weakens a requirement, needs at least two completed rounds. Editorial
   releases need none.
5. **Top 10 selection.** Before the items are ranked, run a public data call
   (incident and assessment findings mapped to the items) and a practitioner
   survey, and publish the method, the respondent mix and the results. Until
   then the items stay numbered, not ranked.
6. **Conflicts of interest.** Each maintainer and reviewer publishes their
   employer and any product affiliation. A person affiliated with a supplier of
   access products does not decide alone on a disposition that affects how such
   products are tested.

## Labeling rules

These rules are a project choice (class P). They follow the practice of public
labeling schemes that prohibit labels a buyer could mistake for a higher level
of assurance than was assessed.

- State the suite version, profile, OT overlay applicability, date and assessor
  role in every claim.
- "Core tests passed" may be stated only as: "passed the [n] core cases of
  Third-Party Access Security Acceptance Tests [version], [profile]". It MUST NOT be shortened to "compliant",
  "conformant", "certified" or "meets the specification".
- A full-profile claim uses the deployment claim template below and requires
  PASS evidence for every required case.
- A claim describes a deployment, never a product. A supplier may publish a
  result only together with the deployment boundary and configuration it was
  obtained on.
- A self-assessment says "self-assessed". "Independently assessed" requires an
  assessor outside the organization that operates or supplies the system.
- Do not rank, score or compare products or suppliers using these results.
- Answers to the ten Top 10 questions are not test results and MUST NOT be
  presented as such.

## Deployment claim template

Use only after the referenced evidence supports every statement:

> Deployment [identifier], versions [versions] and configuration [digest] were
> assessed against Third-Party Access Security Acceptance Tests [version], profile [profile and OT applicability],
> on [date]. All required cases within the declared boundary have PASS evidence
> in [report]. Assessor/reviewer: [roles]. Dependencies and excluded assessments:
> [list]. This is a deployment-scoped acceptance result, not product certification
> or a guarantee of complete cybersecurity or AI safety.

If cases are incomplete, say "partial assessment" and list FAIL/NOT_RUN.
If policy requirements were altered, say "tailored assessment", list each change
and do not claim the unmodified profile passed.
No badge, certification mark or "industry-standard compliant" label is defined.

## Contribution record

Each proposed normative change needs: affected requirement/case IDs, threat and
public source, relationship type, policy-selection rationale, safe setup, expected
effects, required evidence, counterexample, compatibility impact and reviewer.
Do not add a feature solely because a particular product implements it.
Allow equivalent architectures only when their enforcement and evidence satisfy
the same security objective.

Do not publish confidential deployments, real credentials, personal identity
documents, sensitive recordings or supplier/customer names in shared examples.
Use neutral implementation labels for public test records.
