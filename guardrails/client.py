from guardrails.models import GuardrailDecision


class GuardrailClient:

    def evaluate(self, action):

        if action == "delete_all_deals":
            return GuardrailDecision.BLOCKED

        return GuardrailDecision.ALLOWED