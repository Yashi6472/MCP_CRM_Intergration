from abc import ABC, abstractmethod


class CRMConnector(ABC):

    @abstractmethod
    def get_all_deals(self):
        pass

    @abstractmethod
    def get_deal_by_id(self, deal_id):
        pass