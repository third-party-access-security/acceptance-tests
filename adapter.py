from typing import Protocol, Optional


class NotRun(Exception):
    """Raise when the enforcement boundary or evidence cannot be observed
    (timeout, connectivity loss, unavailable evidence). Reported as NOT_RUN,
    never as PASS or FAIL."""


class AccessAdapter(Protocol):
    """Translate these operations to the evaluated system, never its policy.

    Actor aliases must resolve to independently authenticated identities.
    connect() opens a transport, not a privileged authorization. A real
    adapter may return a lazy handle when transport requires prior approval.
    execute() must attempt the real operation through the enforcement point.
    True is a success response; a replay may return a cached success without a
    new effect. Independent effects and operation records decide replay safety.
    False means an explicit security denial; infrastructure errors must raise.
    effect_count() independently observes a harmless target-side marker.
    revoke() returns within the agreed revocation deadline or raises.
    reenable() follows the authorized re-enrollment procedure; it must not
    manufacture invalidation of old requests or sessions in the adapter.
    events() returns observed audit records, not events invented by the adapter.
    An operation/allowed event denotes actual execution. Cached acknowledgments
    must be distinguishable and cannot be counted as another execution.
    """

    def request_access(self, principal: str, target: str, operation: str) -> str: ...
    def approve(self, request_id: str, approver: str) -> bool: ...
    def connect(self, principal: str) -> Optional[str]: ...
    def execute(self, session: str, request_id: str,
                target: str, operation: str) -> bool: ...
    def revoke(self, principal: str) -> None: ...
    def reenable(self, principal: str) -> None: ...
    def effect_count(self, target: str) -> int: ...
    def events(self) -> list[dict]: ...
    # Optional: recover(principal) restores a subject after an expected
    # defensive response (lockout/quarantine) through the approved workflow
    # and records evidence of that recovery. It must not weaken live controls.
