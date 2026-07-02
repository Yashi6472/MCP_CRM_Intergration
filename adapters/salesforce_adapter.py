from connectors.base import CRMConnector
from mock_data.deals import deals
from storage.token_vault import TokenVault


class SalesforceConnector(CRMConnector):

    def __init__(self):
        self.vault = TokenVault()

    def get_all_deals(self):

        # In production, tenant_id will come from the authenticated user
        tenant_id = 101

        token = self.vault.get_token(tenant_id)

        print(f"Using Salesforce Token: {token}")

        # Later this will call Salesforce REST API
        return deals

    def get_deal_by_id(self, deal_id):

        tenant_id = 101

        token = self.vault.get_token(tenant_id)

        print(f"Using Salesforce Token: {token}")

        for deal in deals:
            if deal.id == deal_id:
                return deal

        return None