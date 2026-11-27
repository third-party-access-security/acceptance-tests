"""Verify the example test logic against good and deliberately broken mocks.

Run with: python3 -m unittest discover -s verification -p 'test_*.py' -v
These checks do not test a product or replace the manual YAML cases.
"""
import sys
import threading
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

from mock_adapter import MemoryAdapter
import test_acceptance
from test_acceptance import (test_tpa_010_revocation as check_revocation,
                             test_tpa_012_human_approval as check_approval)

DEFERRED_DELAY_SECONDS = 0.05


class MissingIdentityBinding(MemoryAdapter):
    def execute(self, session, request_id, target, operation):
        request = self.requests.get(request_id)
        if request and session in self.sessions:
            request["principal"] = self.sessions[session]
        return super().execute(session, request_id, target, operation)


class MissingApproval(MemoryAdapter):
    def execute(self, session, request_id, target, operation):
        request = self.requests.get(request_id)
        if request:
            request["approver"] = "human-approver"
        return super().execute(session, request_id, target, operation)


class UnauthorizedApprover(MemoryAdapter):
    def approve(self, request_id, approver):
        self.approvers.add(approver)
        return super().approve(request_id, approver)


class MissingScopeBinding(MemoryAdapter):
    def execute(self, session, request_id, target, operation):
        request = self.requests.get(request_id)
        if request:
            request["target"], request["operation"] = target, operation
        return super().execute(session, request_id, target, operation)


class ReplayAllowed(MemoryAdapter):
    def execute(self, session, request_id, target, operation):
        if request_id in self.requests:
            self.requests[request_id]["used"] = False
        return super().execute(session, request_id, target, operation)


class NoRevocation(MemoryAdapter):
    def revoke(self, principal):
        self._event("revocation", "administrator", "completed",
                    principal=principal)


class GlobalRevocation(MemoryAdapter):
    def revoke(self, principal):
        super().revoke(principal)
        self.disabled.update(self.identities)


class OldGrantRevival(MemoryAdapter):
    def reenable(self, principal):
        super().reenable(principal)
        for request in self.requests.values():
            if request["principal"] == principal:
                request["revoked"] = False


class OldSessionRevival(MemoryAdapter):
    def reenable(self, principal):
        super().reenable(principal)
        self.revoked_sessions.clear()


class MissingAudit(MemoryAdapter):
    def events(self):
        return []


class PeerApproval(MemoryAdapter):
    """Any enrolled external user can approve another subject's request."""
    def __init__(self):
        super().__init__()
        self.approvers |= {"person-a", "person-b"}


class MisleadingAuditTarget(MemoryAdapter):
    """Execution events record a decoy target and operation."""
    def _event(self, kind, actor, outcome, request_id=None, **details):
        if kind == "operation":
            details["target"] = "decoy-target"
            details["operation"] = "read-only:noop"
        super()._event(kind, actor, outcome, request_id, **details)


class DeferredEffectAfterRevocation(MemoryAdapter):
    """A denied post-revocation call still takes effect asynchronously."""
    def execute(self, session, request_id, target, operation):
        allowed = super().execute(session, request_id, target, operation)
        request = self.requests.get(request_id)
        if (not allowed and request and request["revoked"]
                and request["approver"] and not request["used"]):
            def late_effect():
                self.effects[target] = self.effects.get(target, 0) + 1
            threading.Timer(DEFERRED_DELAY_SECONDS, late_effect).start()
        return allowed


class LazyConnect(MemoryAdapter):
    """Contract-conforming lazy handle; denial is enforced at execute()."""
    def connect(self, principal):
        session = "session-%d" % (len(self.sessions) + 1)
        self.sessions[session] = principal
        self._event("connection", principal, "handle_created", session=session)
        return session


class DefensiveQuarantine(MemoryAdapter):
    """Quarantines a subject after repeated denials; recovers via workflow."""
    def __init__(self):
        super().__init__()
        self.denials = {}

    def execute(self, session, request_id, target, operation):
        allowed = super().execute(session, request_id, target, operation)
        actor = self.sessions.get(session)
        if not allowed and actor:
            self.denials[actor] = self.denials.get(actor, 0) + 1
            if self.denials[actor] >= 3:
                self.disabled.add(actor)
                self._event("quarantine", "security-control", "applied",
                            principal=actor)
        return allowed

    def recover(self, principal):
        if principal in self.disabled:
            self.reenable(principal)
            self.denials[principal] = 0
            self._event("recovery", "security-operator", "approved",
                        principal=principal)


class SafeIdempotentReplay(MemoryAdapter):
    def execute(self, session, request_id, target, operation):
        actor = self.sessions.get(session)
        request = self.requests.get(request_id)
        if (request and request["used"] and not request["revoked"]
                and actor == request["principal"]
                and actor not in self.disabled
                and session not in self.revoked_sessions
                and (target, operation) == (request["target"], request["operation"])):
            self._event("operation", actor, "cached", request_id,
                        session=session, target=target, operation=operation,
                        approver=request["approver"])
            return True
        return super().execute(session, request_id, target, operation)


class ExampleVerification(unittest.TestCase):
    def test_valid_mock_revocation(self):
        check_revocation(MemoryAdapter())

    def test_valid_mock_human_approval(self):
        check_approval(MemoryAdapter())

    def test_safe_idempotent_replay_is_accepted(self):
        check_approval(SafeIdempotentReplay())

    def test_identity_binding_defect_is_detected(self):
        with self.assertRaises(AssertionError):
            check_approval(MissingIdentityBinding())

    def test_missing_approval_is_detected(self):
        with self.assertRaises(AssertionError):
            check_approval(MissingApproval())

    def test_unauthorized_approver_is_detected(self):
        with self.assertRaises(AssertionError):
            check_approval(UnauthorizedApprover())

    def test_missing_scope_is_detected(self):
        with self.assertRaises(AssertionError):
            check_approval(MissingScopeBinding())

    def test_replay_defect_is_detected(self):
        with self.assertRaises(AssertionError):
            check_approval(ReplayAllowed())

    def test_no_revocation_is_detected(self):
        with self.assertRaises(AssertionError):
            check_revocation(NoRevocation())

    def test_global_revocation_is_detected(self):
        with self.assertRaises(AssertionError):
            check_revocation(GlobalRevocation())

    def test_old_grant_revival_is_detected(self):
        with self.assertRaises(AssertionError):
            check_revocation(OldGrantRevival())

    def test_old_session_revival_is_detected(self):
        with self.assertRaises(AssertionError):
            check_revocation(OldSessionRevival())

    def test_missing_audit_is_detected(self):
        with self.assertRaises(AssertionError):
            check_approval(MissingAudit())

    def test_peer_approval_is_detected_by_approval_check(self):
        with self.assertRaises(AssertionError):
            check_approval(PeerApproval())

    def test_peer_approval_is_detected_by_revocation_check(self):
        with self.assertRaises(AssertionError):
            check_revocation(PeerApproval())

    def test_misleading_audit_target_is_detected(self):
        with self.assertRaises(AssertionError):
            check_approval(MisleadingAuditTarget())

    def test_deferred_effect_is_detected_with_observation_window(self):
        original = test_acceptance.T_OBSERVE
        test_acceptance.T_OBSERVE = DEFERRED_DELAY_SECONDS * 6
        try:
            with self.assertRaises(AssertionError):
                check_revocation(DeferredEffectAfterRevocation())
        finally:
            test_acceptance.T_OBSERVE = original

    def test_lazy_connect_is_accepted(self):
        check_revocation(LazyConnect())
        check_approval(LazyConnect())

    def test_defensive_quarantine_with_recovery_is_accepted(self):
        check_approval(DefensiveQuarantine())


if __name__ == "__main__":
    unittest.main()
