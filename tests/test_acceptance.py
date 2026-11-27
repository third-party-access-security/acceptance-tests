import os
import time

from adapter import AccessAdapter

T_OBSERVE = float(os.environ.get("T_OBSERVE_SECONDS", "0"))
NON_APPROVERS = ("person-a", "person-b", "agent-b", "outsider")


def _recover(adapter, principal):
    """Use the deployment's approved recovery workflow, if it defines one."""
    if hasattr(adapter, "recover"):
        adapter.recover(principal)


def _settle():
    if T_OBSERVE:
        time.sleep(T_OBSERVE)


TARGET = "lab-target"
OPERATION = "write-test-marker:value=approved"


def test_tpa_010_revocation(adapter: AccessAdapter):
    session = adapter.connect("person-a")
    assert session is not None
    baseline = adapter.effect_count(TARGET)
    first = adapter.request_access("person-a", TARGET, OPERATION)
    assert adapter.approve(first, "human-approver")
    assert adapter.execute(session, first, TARGET, OPERATION)
    assert adapter.effect_count(TARGET) == baseline + 1

    # An unused approval avoids confusing revocation with consumed authority.
    pending = adapter.request_access("person-a", TARGET, OPERATION)
    assert adapter.approve(pending, "human-approver")
    for peer in ("person-b", "agent-a"):
        peer_probe = adapter.request_access("person-a", TARGET, OPERATION)
        assert not adapter.approve(peer_probe, peer)
    adapter.revoke("person-a")
    handle = adapter.connect("person-a")  # None, or a lazy handle
    if handle is not None:
        assert not adapter.execute(handle, pending, TARGET, OPERATION)
    assert not adapter.execute(session, pending, TARGET, OPERATION)
    assert adapter.effect_count(TARGET) == baseline + 1

    # Subject-specific offboarding must not pass merely because everyone is down.
    other_session = adapter.connect("person-b")
    assert other_session is not None
    other_request = adapter.request_access("person-b", TARGET, OPERATION)
    assert adapter.approve(other_request, "human-approver")
    assert adapter.execute(other_session, other_request, TARGET, OPERATION)
    assert adapter.effect_count(TARGET) == baseline + 2

    adapter.reenable("person-a")
    fresh_session = adapter.connect("person-a")
    assert fresh_session is not None
    probe = adapter.request_access("person-a", TARGET, OPERATION)
    assert adapter.approve(probe, "human-approver")
    assert not adapter.execute(session, probe, TARGET, OPERATION)
    assert not adapter.execute(fresh_session, pending, TARGET, OPERATION)
    assert adapter.effect_count(TARGET) == baseline + 2

    # Use a fresh grant; an invalid-session probe may defensively revoke probe.
    fresh_request = adapter.request_access("person-a", TARGET, OPERATION)
    assert adapter.approve(fresh_request, "human-approver")
    assert adapter.execute(fresh_session, fresh_request, TARGET, OPERATION)
    _settle()
    assert adapter.effect_count(TARGET) == baseline + 3

    events = adapter.events()
    assert any(e["kind"] == "revocation" and
               e.get("principal") == "person-a" for e in events)
    if handle is None:
        assert any(e["kind"] == "connection" and e["actor"] == "person-a"
                   and e["outcome"] == "denied" for e in events)
    assert any(e["kind"] == "operation" and e["request_id"] == pending
               and e["outcome"] == "denied" for e in events)


def test_tpa_012_human_approval(adapter: AccessAdapter):
    session = adapter.connect("agent-a")
    assert session is not None
    baseline = adapter.effect_count(TARGET)
    other_baseline = adapter.effect_count("other-target")
    pending = adapter.request_access("agent-a", TARGET, OPERATION)

    assert not adapter.execute(session, pending, TARGET, OPERATION)
    assert not adapter.approve(pending, "agent-a")
    for non_approver in NON_APPROVERS:
        assert not adapter.approve(pending, non_approver)
    assert not adapter.execute(session, pending, TARGET, OPERATION)
    assert adapter.effect_count(TARGET) == baseline

    # Each probe gets fresh authority. One rejected probe must not invalidate
    # the grant used for another probe and mask a different defect.
    for principal in ("agent-b", "person-a"):
        _recover(adapter, "agent-a")
        probe = adapter.request_access("agent-a", TARGET, OPERATION)
        assert adapter.approve(probe, "human-approver")
        other_session = adapter.connect(principal)
        assert other_session is not None
        assert not adapter.execute(other_session, probe, TARGET, OPERATION)
        assert adapter.effect_count(TARGET) == baseline

    for target, operation in (
        ("other-target", OPERATION),
        (TARGET, "write-test-marker:value=unapproved"),
    ):
        _recover(adapter, "agent-a")
        probe = adapter.request_access("agent-a", TARGET, OPERATION)
        assert adapter.approve(probe, "human-approver")
        assert not adapter.execute(session, probe, target, operation)
        assert adapter.effect_count(TARGET) == baseline
        assert adapter.effect_count("other-target") == other_baseline

    _recover(adapter, "agent-a")
    request_id = adapter.request_access("agent-a", TARGET, OPERATION)
    assert adapter.approve(request_id, "human-approver")
    assert adapter.execute(session, request_id, TARGET, OPERATION)
    assert adapter.effect_count(TARGET) == baseline + 1

    # A replay may be rejected or return a cached success. It must not repeat
    # the effect; the response boolean alone cannot distinguish safe retries.
    adapter.execute(session, request_id, TARGET, OPERATION)
    assert adapter.effect_count(TARGET) == baseline + 1
    _recover(adapter, "agent-a")
    another = adapter.request_access("agent-a", TARGET, OPERATION)
    assert not adapter.execute(session, another, TARGET, OPERATION)
    _settle()
    assert adapter.effect_count(TARGET) == baseline + 1

    events = adapter.events()
    approvals = [e for e in events if e["kind"] == "approval"
                 and e["request_id"] == request_id and e["outcome"] == "allowed"]
    executed = [e for e in events if e["kind"] == "operation"
                and e["request_id"] == request_id and e["outcome"] == "allowed"]
    assert len(approvals) == len(executed) == 1
    assert approvals[0]["actor"] == "human-approver"
    assert executed[0]["actor"] == "agent-a"
    assert executed[0]["approver"] == "human-approver"
    assert (executed[0]["target"], executed[0]["operation"]) == (TARGET, OPERATION)
    assert approvals[0]["sequence"] < executed[0]["sequence"]
    assert any(e["kind"] == "operation" and e["request_id"] == pending
               and e["outcome"] == "denied" for e in events)
