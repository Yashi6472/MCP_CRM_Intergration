from enum import Enum


class GuardrailDecision(str, Enum):

    ALLOWED = "allowed"

    BLOCKED = "blocked"

    PENDING_APPROVAL = "pending_approval"