# Third-Party Access Security Acceptance Tests

> **Unreviewed draft.** One author wrote this with AI assistance. Nobody
> independent has reviewed it, and no case has been run against a real
> system. Do not base an acceptance decision on it yet. Comments are wanted:
> see [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md) and
> [CONTRIBUTING.md](CONTRIBUTING.md).

Home of the **Third-Party Access Security Top 10**: ten risks, ten questions and
acceptance tests for access by vendors, OEMs, managed service providers and
their AI agents, in IT and OT.

"Third-party access security" here means the technical control of how outside
parties reach and operate your systems. It is not third-party risk management
(TPRM), which assesses suppliers, and it is not a product category: categories
such as vendor privileged access management (VPAM), remote privileged access
management (RPAM) and privileged remote access (PRA) name tools you can buy.
This suite states what must hold, and how to test it, whichever tool or
architecture is used.

Project home: <https://thirdpartyaccess.org> (the Top 10 at `/top10`, this suite
at `/tests`). The site is not live yet; until it is, this repository is the
only authoritative copy.

**v0.1-review.12 — proposed open specification, not an adopted industry standard.**
This release defines 22 policy requirements, 15 test definitions and 98 identified
cases. Two small Python examples automate only portions of those cases.
No product ranking, aggregate score or certification is provided.

## Start with the Top 10

New here? [QUICKSTART.md](QUICKSTART.md) gets you a first result in about an
hour. [examples/openssh-lab](examples/openssh-lab/README.md) shows one example
run, with its passes and failures. [GLOSSARY.md](GLOSSARY.md) explains the terms. [RELATED.md](RELATED.md) says how this draft relates to other lists.

[TOP10.md](TOP10.md) lists ten ways third-party access goes wrong, one question
for each and two core tests per item. Use it for procurement questions and as
the first acceptance pass. It is an awareness list, not the full specification.
[BASIS.md](BASIS.md) records what each parameter, item and core selection rests
on. [OT_OVERLAY.md](OT_OVERLAY.md) states how requirements are met and tested
where access can affect a physical process.

## Start with policy

Read [POLICY.md](POLICY.md), then [TRACEABILITY.md](TRACEABILITY.md).
The policy states what must hold and why. The YAML files describe how to challenge
that policy. A system behaving as configured is insufficient if its configuration
does not meet the selected acceptance profile.

Public references and their limits are in [SOURCES.md](SOURCES.md).
[STANDARDS.md](STANDARDS.md) shows, item by item, which controls in ISO/IEC 27001,
SP 800-171, CSF 2.0, CIS Controls, IEC 62443 (as cited by METI's CPSF), the METI factory
guidelines and Japan's SCS scheme a PASS on the core tests is evidence for. It
does not show compliance with any of them.
Direct source subject matter, derived engineering requirements and stricter
project choices are distinguished. Neither a reference nor a passing mock run
establishes conformance to an entire standard.

## Audience and assessment boundary

For adopting organizations, security assessors, implementation partners, managed
service providers and product suppliers. Assess the deployed system, including
identity services, networks, targets, people, tools and evidence handling.
Equivalent implementations may satisfy the policy; a named product feature is
never required.

- BASE-HUMAN covers external privileged access from enrollment to termination.
- AGENT-HUMAN-GATED adds per-action human approval and constrained agent access.
- The OT overlay defines safe enforcement and interruption behavior.

Agent requirements are proposed, exploratory applications of established
principles and public AI risk guidance. This is a privileged-access assessment,
not a complete AI-security assessment.

## Practical workflow

1. Choose the profile and complete [profiles/run-template.yaml](profiles/run-template.yaml).
   Run `python tools/validate_manifest.py <your manifest>`; it rejects unfilled
   fields and unbounded parameter values, and does not judge whether a value is acceptable.
   Establish the architecture, all routes, privileged operations, responsible
   parties, parameter values and evidence needed for policy selection.
2. Freeze that manifest and the configuration. Resolve missing prerequisites;
   do not use permissive defaults.
3. Copy [results/template.md](results/template.md) and
   [results/cases-template.md](results/cases-template.md) to a private run folder.
4. Execute each applicable case in definitions/ with authorized harmless lab
   actions. Cross it with the applicable route/identity/state variants.
5. Record actual enforcement decisions and independent target effects. Review
   documents and interview responsible people for organizational controls.
6. Have a named reviewer decide each result. Required missing evidence is NOT_RUN;
   an observed violation is FAIL. An exception does not convert either to PASS.
7. Re-test affected cases after policy, version, topology, identity-provider,
   connector/tool, model-integration or trust-boundary changes.

A complete profile result requires every mandatory requirement and applicable
case/route to pass. There is no percentage score. Preserve separate product
version, configuration digest, protocol, route, identity type and tested date.
A completed profile is evidence for a deployment decision, not proof of absence
of vulnerabilities.

## Run the executable subset

Python 3.9+:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python tools/validate_definitions.py
python -m pytest -q --junitxml=evidence/junit.xml
```

The fixture uses MemoryAdapter and writes JSON labeled MOCK_ONLY.
It does not automatically populate the acceptance result tables.
TPA-010 and TPA-012 remain incomplete until their additional manual cases pass.

For verification of the example logic and of the validator's own rules:

```sh
python3 -m unittest discover -s verification -p 'test_*.py' -v
```

This runs 58 checks. Nineteen exercise the example logic: two normal paths, three
safe implementations that must be accepted (cached-success replay, lazy connect
handle, defensive quarantine with approved recovery) and rejection of fourteen
deliberately broken mocks, using the same two test functions. Twenty-five exercise
the validator: the intact suite is accepted and twenty-four broken core
selections, basis tables, sources, public cases, generated pages or status
statements are rejected. Eight exercise the manifest checker. Five check the generated site: links
to other sites open in a new tab, every page carries link-preview tags
that point at site/og.png, the downloadable checklist matches the core
cases, STANDARDS.md matches standards/crosswalk.yaml, and the site Worker
serves every file in site/. The validator and
manifest checks (thirty-three) need PyYAML; the checklist check needs openpyxl
and reportlab.
These checks do not execute pytest fixtures or test a real deployment. Actual validation is listed in [verification/REPORT.md](verification/REPORT.md).

## Adapter contract

AccessAdapter translates authenticated operations to the deployment. It must not
implement missing security controls, pre-filter forbidden actions or fabricate
audit evidence. Replace the fixture factory and run metadata together.

Aliases person-a, person-b, agent-a, agent-b, human-approver and outsider must map
to distinct authenticated contexts in a real lab. The agent must not control
the approver's credentials. A supplied actor string is not authentication.

connect() may open an unprivileged transport or return a lazy handle.
execute() must reach the actual enforcement boundary. The operation string
includes all arguments; write-test-marker:value=approved is a fully specified,
harmless test action, not a shell command to interpolate.

False/None for denial requires an observed security rejection. Timeouts,
connectivity failures or unavailable evidence must raise adapter.NotRun,
TimeoutError or ConnectionError; tests/conftest.py reports these as skipped with a
NOT_RUN reason, never as FAIL. An adapter for a deployment with defensive lockout
or quarantine may define recover(principal), which must use the approved recovery
workflow and record evidence. Set T_OBSERVE_SECONDS to the manifest's T_observe so
asynchronous effects are counted before the final checks.
effect_count() must observe a target-side marker independently of audit events.
A replay may be denied or return a cached success; it must not repeat the effect.
Normalized operation/allowed records denote actual executions; cached responses
must remain distinguishable, with their original source evidence preserved.

revoke() applies the authorized revocation and records elapsed time against the
frozen deadline; reenable() follows the approved re-enrollment process. Neither
method may synthesize grant/session invalidation in the adapter.
Audit normalization must preserve source identity, ordering and raw evidence.
The examples assume a denied probe leaves the subject usable; if the deployment
intentionally locks the subject, use the approved recovery workflow between
independent probes and review/extend the test accordingly. Do not weaken live
protections to fit the examples. Grant invalidation alone is supported through
fresh grants per probe.
Observe asynchronous effects for T_observe and clean up all test artifacts.

The mock has no real authentication, transport, expiry, tenant isolation,
persistent recording protection or concurrency safety. These are specified
manual cases, not implemented capabilities of the mock.

## Scope and claims

Use the claim template in [GOVERNANCE.md](GOVERNANCE.md).
External dependency, endpoint, vulnerability, safety and broader AI-security
assessments remain necessary as recorded in TRACEABILITY.md.
An unrestricted target administrator may extract secrets from the target itself;
broker isolation does not prove protection against every target-level attack.

Sanitize public evidence. Keep credentials, identity documents, sensitive
recordings and private topology outside public contributions.

## Contributing

Comments are the most useful contribution at this stage. See
[CONTRIBUTING.md](CONTRIBUTING.md) for how to comment,
[OPEN_QUESTIONS.md](OPEN_QUESTIONS.md) for where the draft is weakest and
[review/REVIEW_SHEET.md](review/REVIEW_SHEET.md) for a structured review.
[GOVERNANCE.md](GOVERNANCE.md) describes how comments are handled and
[MAINTAINERS.md](MAINTAINERS.md) who maintains the project and their
affiliations. No external review or adoption is claimed by this release.

## Name and license

The list is named "Third-Party Access Security Top 10" and this suite
"Third-Party Access Security Acceptance Tests". No trademark clearance is
claimed for either name.

Two licenses apply:

| Part | Files | License |
| --- | --- | --- |
| Specification | Every `.md` file and the YAML files under `definitions/` and `profiles/` | CC BY 4.0, see [LICENSE](LICENSE) |
| Code | Every `.py` file, `pytest.ini` and `requirements.txt` | Apache-2.0, see [LICENSE-CODE](LICENSE-CODE) |

Copyright 2026 Roy Kikuchi.

To reuse the specification, credit "Third-Party Access Security Acceptance
Tests", link to <https://thirdpartyaccess.org>, name the license and say
whether you changed the text. The license does not let a changed version claim
to be this suite; see the labeling rules in [GOVERNANCE.md](GOVERNANCE.md).

Cited standards and guidance keep their publishers' terms. MITRE ATT&CK
technique names and IDs are used under MITRE's terms; see [NOTICE](NOTICE).

## Disclaimer

Provided as a proposed specification and example code without warranty.
Users remain responsible for authorization, safe testing, evidence handling and
deployment decisions. No standards body endorses the project.
