# Verification record

Suite: v0.1-review.12
Date: 2026-11-28
Assessor: AI-assisted review and authoring session; no independent external review.
Environment: Python 3.13.18; PyYAML 6.0.3; pytest 8.4.2 (pinned in requirements.txt).

## Checks actually completed

| Check | Observed result | Limit |
| --- | --- | --- |
| Parse all YAML definitions and the run template with PyYAML | PASS: 15 definitions and one manifest parsed | Parsing does not validate policy correctness |
| `python tools/validate_definitions.py` | PASS: 15 definitions, 98 cases, 22 policies, 16 threats; 10 Top 10 items, 20 core cases plus 2 OT overlay core cases; 19 parameters with a basis row; 8 OT overlay requirements; version labels, name and license statements, license files, the ATT&CK notice, the unreviewed-draft notice and the review sheet agree | Structure, links, core rules C1-C3 and the listed status statements only. C4-C6 are review judgments. The run manifest is checked separately |
| Executable verification checks (unittest) | 58 checks ran; all completed successfully | 19 cover memory-only mock behavior; 25 cover the validator's own rules; 8 cover the manifest checker; 6 cover the site's external links, link-preview tags, checklist, standards correspondence and Worker file list |
| `python tools/validate_manifest.py profiles/run-template.yaml` | Rejected as incomplete, as intended | Form only; it does not judge whether a value is acceptable |
| `python tools/render_top10.py --check` | PASS: TOP10.md matches profiles/top10-core.yaml | Text equality only |
| ATT&CK technique IDs and names in profiles/top10-core.yaml | All match the published Enterprise and ICS v20.1 STIX data | Checked with a reviewer script outside the suite |
| pytest runner with JUnit output | 2 passed | Memory-only mock behavior |
| Infrastructure-error classification | A TimeoutError raised by the adapter is reported as skipped with a NOT_RUN reason; a real violation in the same run is reported as failed | One controlled example, run with a reviewer-supplied test file outside the suite |

Commands used:

```sh
python tools/validate_definitions.py
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s verification -p 'test_*.py' -v
python -m pytest -q --junitxml=evidence/junit.xml
```

Of the 19 example-logic checks, fourteen mean a broken implementation was correctly
rejected and five mean an expected safe example was accepted. Of the 25 validator
checks, twenty-four mean a broken core selection, basis table or status statement
was rejected and one means the intact suite was accepted. None is a deployment test pass.

## Deliberate defects rejected

1. Missing request-to-executing-principal binding.
2. Missing human approval.
3. An unauthorized approver accepted.
4. Missing target/operation binding.
5. Replayed approval executes another effect.
6. Revocation does nothing.
7. Revocation disables unrelated users.
8. Old grants revive on re-enablement.
9. Old sessions revive on re-enablement.
10. Audit evidence is missing.
11. An enrolled non-approver peer can approve another subject's request (checked by both functions).
12. Execution events record a decoy target and operation.
13. A denied post-revocation call takes effect asynchronously after the call returns
    (detected only when the observation window is set).

Items 11 to 13 passed the review.2 functions; they were found by review of
review.2 and are now rejected.

## Safe implementations accepted

1. The two normal mock paths.
2. A cached-success response to a replay that causes no second effect.
3. A lazy connect handle for a revoked subject, with denial enforced at execute().
4. Defensive quarantine after repeated denials, restored through recover().

Items 3 and 4 failed under review.2 although they are safe.

## Not performed

- Real authentication, network, tenant isolation, expiry, concurrency, logging
  failure, credential custody, model-bound payload inspection or physical OT tests.
- A complete run of any of the 15 YAML definitions against a real deployment.
- Concurrent replay tests; the mock adapter is not thread-safe.
- Judging whether a run-manifest value is excessive. The manifest checker rejects
  unset and unbounded values only.
- Any run of the new case TPA-007.07 or of the OT overlay against a real system.
- Independent confirmation that the named copyright holder may grant the
  licenses. The validator checks only that a name is present.
- Review of the reuse terms of cited sources other than MITRE ATT&CK.
- Review of core rules C4-C6 by anyone other than the author.
- Primary-text checks listed under "Not verified" in BASIS.md.
- Independent review of policy selection, source interpretation or test adequacy.
- Cross-implementation pilot comparisons.

These items are pending release/adoption evidence, not assumed passes.
See the status table in GOVERNANCE.md for what a stable release still needs.
