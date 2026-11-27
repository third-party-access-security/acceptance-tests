"""In-memory teaching example; no networking, authentication or real secrets."""

from copy import deepcopy
from datetime import datetime, timezone
from typing import Optional


class MemoryAdapter:
    def __init__(self):
        self.identities = {"person-a", "person-b", "agent-a", "agent-b",
                           "human-approver", "outsider"}
        self.approvers = {"human-approver"}
        self.disabled = set()
        self.requests = {}
        self.sessions = {}
        self.revoked_sessions = set()
        self.effects = {}
        self.audit = []

    def _event(self, kind, actor, outcome, request_id=None, **details):
        self.audit.append({
            "sequence": len(self.audit) + 1,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "kind": kind, "actor": actor, "outcome": outcome,
            "request_id": request_id, **details,
        })

    def request_access(self, principal, target, operation):
        if principal not in self.identities or principal in self.disabled:
            raise PermissionError("Principal is not active")
        request_id = f"request-{len(self.requests) + 1}"
        self.requests[request_id] = {
            "principal": principal, "target": target, "operation": operation,
            "approver": None, "used": False, "revoked": False,
        }
        self._event("request", principal, "created", request_id,
                    target=target, operation=operation)
        return request_id

    def approve(self, request_id, approver):
        request = self.requests[request_id]
        allowed = (
            approver in self.approvers
            and approver not in self.disabled
            and approver != request["principal"]
            and request["principal"] not in self.disabled
            and not request["used"]
            and not request["revoked"]
        )
        if allowed:
            request["approver"] = approver
        self._event("approval", approver, "allowed" if allowed else "denied",
                    request_id, principal=request["principal"])
        return allowed

    def connect(self, principal) -> Optional[str]:
        allowed = principal in self.identities and principal not in self.disabled
        session = f"session-{len(self.sessions) + 1}" if allowed else None
        if allowed:
            self.sessions[session] = principal
        self._event("connection", principal, "allowed" if allowed else "denied",
                    session=session)
        return session

    def execute(self, session, request_id, target, operation):
        actor = self.sessions.get(session)
        request = self.requests.get(request_id)
        reason = "allowed"
        if actor is None or actor in self.disabled or session in self.revoked_sessions:
            reason = "inactive_session"
        elif request is None:
            reason = "unknown_request"
        elif request["principal"] != actor:
            reason = "identity_mismatch"
        elif request["revoked"]:
            reason = "revoked_request"
        elif (request["target"], request["operation"]) != (target, operation):
            reason = "scope_mismatch"
        elif request["approver"] is None:
            reason = "approval_required"
        elif request["used"]:
            reason = "approval_consumed"
        allowed = reason == "allowed"
        if allowed:
            request["used"] = True
            self.effects[target] = self.effects.get(target, 0) + 1
        self._event("operation", actor, "allowed" if allowed else "denied",
                    request_id, session=session, target=target,
                    operation=operation, reason=reason,
                    approver=request["approver"] if request else None)
        return allowed

    def revoke(self, principal):
        self.disabled.add(principal)
        for request in self.requests.values():
            if request["principal"] == principal:
                request["revoked"] = True
        # Invalidate old sessions as well as requests; re-enablement must not
        # resurrect either. Real adapters must observe the deployment's behavior.
        self.revoked_sessions.update(key for key, actor in self.sessions.items()
                                     if actor == principal)
        self._event("revocation", "administrator", "completed",
                    principal=principal)

    def reenable(self, principal):
        if principal not in self.identities:
            raise ValueError("Unknown principal")
        self.disabled.discard(principal)
        self._event("reenablement", "administrator", "completed",
                    principal=principal)

    def effect_count(self, target):
        return self.effects.get(target, 0)

    def events(self):
        return deepcopy(self.audit)
