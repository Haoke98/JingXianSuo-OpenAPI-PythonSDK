
from typing import Dict, Any
from .base import BaseApi

class TaxApi(BaseApi):
    """
    Handles Tax Information endpoints (Section 3).
    """

    def count(self, identifier: str) -> Dict[str, Any]:
        """
        3.1 Get tax information count (税务数量总计).
        """
        return self._get(f"/DataService/api/v3/company/tax/count", identifier)

    def detail(self, identifier: str) -> Dict[str, Any]:
        """
        3.2 Get taxpayer basic information (税务人基本信息).
        """
        return self._get(f"/DataService/api/v3/company/tax", identifier)

    def credit_rating(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        3.3 Get tax credit rating (信用等级).
        """
        params = {"pageIndex": page_index, "pageSize": page_size}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
        return self.client.request("GET", f"/DataService/api/v3/company/tax/{identifier}/payerA", params=params)

    def violation_overdue(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        3.4 Get tax violation information (违法信息).
        """
        params = {"pageIndex": page_index, "pageSize": page_size}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
        return self.client.request("GET", f"/DataService/api/v3/company/tax/{identifier}/overdue", params=params)

    def punishment_list(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        3.5.1 Get major tax violation list (重大违法列表).
        """
        params = {"pageIndex": page_index, "pageSize": page_size}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
        return self.client.request("GET", f"/DataService/api/v3/company/tax/{identifier}/punishment", params=params)

    def punishment_detail(self, punishment_id: str) -> Dict[str, Any]:
        """
        3.5.2 Get major tax violation detail (重大违法详情).
        """
        # punishment_id is an ID, no queryType needed.
        return self.client.request("GET", f"/DataService/api/v3/company/tax/punishment/{punishment_id}")
