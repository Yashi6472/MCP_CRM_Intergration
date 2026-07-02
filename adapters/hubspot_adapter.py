from connectors.base import CRMConnector
from mock_data.deals import deals


class HubSpotConnector(CRMConnector):

    def get_all_deals(self):
        print("Fetching deals from HubSpot...")
        return deals

    def get_deal_by_id(self, deal_id):

        for deal in deals:

            if deal.id == deal_id:
                return deal

        return None