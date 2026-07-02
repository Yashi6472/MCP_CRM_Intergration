from adapters.salesforce_adapter import SalesforceConnector
from adapters.hubspot_adapter import HubSpotConnector


class ConnectorRouter:

    @staticmethod
    def get_connector(provider):

        if provider == "salesforce":
            return SalesforceConnector()

        elif provider == "hubspot":
            return HubSpotConnector()

        else:
            raise Exception("Unsupported Provider")