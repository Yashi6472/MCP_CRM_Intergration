from connectors.router import ConnectorRouter
from guardrails.client import GuardrailClient

connector = ConnectorRouter.get_connector("salesforce")

guardrail = GuardrailClient()


def get_all_deals():
    return connector.get_all_deals()


def delete_all_deals():

    decision = guardrail.evaluate("delete_all_deals")

    if decision == "blocked":

        return {
            "status": "Blocked",
            "reason": "Guardrail prevented this action."
        }

    return {
        "status": "Executed"
    }