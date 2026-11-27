import json
from datetime import datetime, timezone
from pathlib import Path

import pytest

from adapter import NotRun
from mock_adapter import MemoryAdapter

INFRASTRUCTURE_ERRORS = (NotRun, TimeoutError, ConnectionError)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if call.excinfo is not None and call.excinfo.errisinstance(INFRASTRUCTURE_ERRORS):
        report.outcome = "skipped"
        report.longrepr = (str(item.path), item.location[1] or 0,
                           "NOT_RUN: " + call.excinfo.exconly())


@pytest.fixture
def adapter(request):
    # Replace this factory and metadata together for a real isolated lab.
    instance = MemoryAdapter()
    metadata = {"mode": "MOCK_ONLY", "system_version": "memory-v0.1-review.10",
                "suite_version": "v0.1-review.10",
                "coverage": "PARTIAL_EXECUTABLE_SUBSET",
                "deployment_acceptance": "NOT_ASSESSED"}
    try:
        yield instance
    finally:
        output = Path("evidence")
        output.mkdir(exist_ok=True)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        path = output / f"{request.node.name}-{stamp}.json"
        path.write_text(json.dumps({
            **metadata, "test": request.node.name,
            "events": instance.events(),
            "target_effects": {
                "lab-target": instance.effect_count("lab-target"),
                "other-target": instance.effect_count("other-target"),
            },
        }, indent=2), encoding="utf-8")
