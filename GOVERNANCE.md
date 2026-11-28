# Review, adoption and claim rules

Status: draft-stage rules. These are the project's own commitments, not
requirements imposed by any standards body. No external reviewers, pilot
deployments, certifications or standards-body approvals have been obtained.

One person maintains this draft. The rules below are sized for that. Rules
for formal comment rounds are deliberately not set yet; see "Not set yet".

## What applies now

1. **Comments get an answer.** Every comment receives a written disposition:
   accepted, accepted with changes, rejected with the reason, or deferred to a
   named version. Dispositions are published. See CONTRIBUTING.md.
2. **Affiliations are disclosed.** Each maintainer and reviewer states any
   affiliation with a supplier of access products. Naming the employer is
   optional at this stage. See MAINTAINERS.md.
3. **A conflicted decision is marked as such.** When a maintainer affiliated
   with a supplier of access products decides alone on a comment that affects
   how such products are tested, the disposition says so.
4. **Claims follow the labeling rules below.**
5. **No ranking without data.** The Top 10 items stay numbered, not ranked,
   until a public data call and a practitioner survey have been run and their
   method, respondent mix and results published.
6. **No product promotion.** The repository and the project site carry the
   specification, the Top 10, review records and survey results only. The
   project domain is not redirected to a product, supplier or commercial
   offer.
7. **IDs are stable and changes are versioned.** Requirement and case IDs are
   preserved. Every change to normative behavior is recorded in CHANGELOG.md.

## Status

| Gate | Current status | Needed before a stable release |
| --- | --- | --- |
| Traceable policies and source distinctions | Authored; BASIS.md gives a basis class for every parameter, Top 10 item and overlay requirement; independent review pending | Reviewed rationale and disposition for each selected requirement |
| Source locator/edition review | Partial; open items are listed under "Not verified" in BASIS.md | Verified primary-text locators and explicit edition decision |
| Definition and example validation | See verification/REPORT.md | Reproducible checks and documented limits |
| Adversarial test quality | Fourteen mock defects detected; real defects not yet evaluated | Counterexamples against actual enforcement boundaries |
| Core selection | Rules C1-C3 machine-checked; C4-C6 reviewed by the author only | C4-C6 reviewed by someone independent of the author |
| Top 10 selection | Project selection; no incident data or practitioner survey | Published data call and practitioner survey, with the method and results |
| Cross-implementation pilots | Not performed | Complete case evidence from more than one materially different architecture |
| Independent review | Not performed | Review by people independent of the author, including OT expertise for the OT overlay and agent expertise for the agent profile |
| Public review | Unreviewed draft available for informal comment; no formal comment round opened | Formal comment rounds completed under rules still to be set |
| Name, home, license and maintainers | Name and project home selected; domain registered 2026-11-27, site not yet live; license selected (CC BY 4.0 for the specification, Apache-2.0 for code), copyright holder named in NOTICE; one maintainer named in MAINTAINERS.md with affiliation disclosed; contribution rules in CONTRIBUTING.md | More than one accountable maintainer, or a neutral host |

A stable release does not become an industry standard by self-declaration.
Independent adoption, sustained governance and reproducible assessment
practice are the intended path toward a commonly used specification.

## Not set yet

These will be decided, with their reasons, before the first formal comment
round opens. Until then nothing in this file sets them.

- How long a comment round stays open, how far ahead it is announced and how
  many rounds a stable release needs.
- How many independent reviewers a stable release needs.
- Who decides, together with the maintainer, on comments that affect how
  access products are tested.
- The survey method, including whether a ranking is withheld below some number
  of responses.
- Whether the project moves to a neutral host organization. If it does, the
  domain and the repository organization move with it.

## How the specification is built

1. Issue reports are accepted with a threat, source interpretation,
   counterexample and reproducible safe test. Cases may be contributed without
   a product adapter.
2. The POLICY.md selection is reviewed separately from test implementation:
   whether a rule is necessary, proportionate, implementable and consistent
   with OT safety and the intended assurance claim.
3. Dispositions are published for contested mappings, omissions, false
   positives and false negatives. No supplier has a veto.
4. An accepted counterexample is added to the regression corpus before the
   comment is closed. Mutation checks demonstrate only the listed defects, not
   universal coverage.

## Project home

- The project home is `thirdpartyaccess.org`. The site is not live yet; until
  it is, the source repository is the only authoritative copy. If the two ever
  differ, the tagged release in the repository prevails.
- The domain and the source-repository organization are held by the
  maintainer named in MAINTAINERS.md.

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
