from connectors.base import CRMConnector
from mock_data.deals import deals


class MockCRMConnector(CRMConnector):

    def get_all_deals(self):
        return deals

    def get_deal_by_id(self, deal_id):
        for deal in deals:
            if deal.id == deal_id:
                return deal

        return None