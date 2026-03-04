
from typing import Dict, Any, List
from .base import BaseApi

class IntellectualApi(BaseApi):
    """
    Handles Intellectual Property endpoints (Section 10).
    """

    def count(self, identifier: str) -> Dict[str, Any]:
        """10.1 Get IP count (知产数量总计)."""
        return self._get(f"/DataService/api/v3/company/intellectual/count", identifier)

    # --- Trademark ---
    def trademark_header(self, identifier: str) -> Dict[str, Any]:
        """10.2.1 Get trademark status and class headers (商标状态和国际分类号)."""
        return self._get(f"/DataService/api/v3/company/trademark/header", identifier)

    def trademark_list(self, identifier: str, page_index: int = 1, page_size: int = 20,
                       intl_classification: List[str] = None, trade_states: List[str] = None,
                       keywords: str = None, **kwargs) -> Dict[str, Any]:
        """10.2.2 Get trademark list (商标信息列表)."""
        data = {"pageIndex": page_index, "pageSize": page_size}
        if intl_classification:
            data["intlClassification"] = intl_classification
        if trade_states:
            data["tradeStates"] = trade_states
        if keywords:
            data["keywords"] = keywords
        data.update(kwargs)
        
        url = f"/DataService/api/v3/company/trademark/{identifier}"
        params = {}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
        return self.client.request("POST", url, json=data, params=params)

    def trademark_detail(self, detail_id: str) -> Dict[str, Any]:
        """10.2.3 Get trademark detail (商标信息详情)."""
        return self.client.request("GET", f"/DataService/api/v3/company/trademark/detail/{detail_id}")

    def trademark_type_count(self, identifier: str) -> Dict[str, Any]:
        """10.3 Get trademark count by class (商标国际分类分布排行)."""
        return self._get(f"/DataService/trademark/v3/typeCountInfoCount", identifier)

    def trademark_status_count(self, identifier: str) -> Dict[str, Any]:
        """10.4 Get trademark count by status (商标状态排行)."""
        return self._get(f"/DataService/trademark/v3/statusInfoCount", identifier)

    def trademark_apply_trend(self, identifier: str) -> Dict[str, Any]:
        """10.5 Get trademark application trend (商标申请年份趋势)."""
        return self._get(f"/DataService/trademark/v3/applyInfoCount", identifier)

    def trademark_register_trend(self, identifier: str) -> Dict[str, Any]:
        """10.6 Get trademark registration trend (商标注册年份趋势)."""
        return self._get(f"/DataService/trademark/v3/registerInfoCount", identifier)

    # --- Patent ---
    def patent_header(self, identifier: str) -> Dict[str, Any]:
        """10.7.1 Get patent headers (专利最新法律状态和专利类型)."""
        return self._get(f"/DataService/api/v3/company/patent/header", identifier)

    def patent_list(self, identifier: str, page_index: int = 1, page_size: int = 20,
                    legal_states: List[str] = None, patent_type_keyword: List[str] = None,
                    keywords: str = None, **kwargs) -> Dict[str, Any]:
        """10.7.2 Get patent list (专利信息列表)."""
        data = {"pageIndex": page_index, "pageSize": page_size}
        if legal_states:
            data["legalStates"] = legal_states
        if patent_type_keyword:
            data["patentTypeKeyword"] = patent_type_keyword
        if keywords:
            data["keywords"] = keywords
        data.update(kwargs)
        
        url = f"/DataService/api/v3/company/patent/{identifier}"
        params = {}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
        return self.client.request("POST", url, json=data, params=params)

    def patent_detail(self, detail_id: str) -> Dict[str, Any]:
        """10.7.3 Get patent detail (专利信息详情)."""
        return self.client.request("GET", f"/DataService/api/v3/company/patent/detail/{detail_id}")

    def patent_type_count(self, identifier: str) -> Dict[str, Any]:
        """10.8 Get patent count by type (专利类型分布)."""
        return self._get(f"/DataService/patents/v3/patentTypeCount", identifier)

    def patent_law_count(self, identifier: str) -> Dict[str, Any]:
        """10.9 Get patent count by legal status (专利法律状态排行)."""
        return self._get(f"/DataService/patents/v3/patentLawCount", identifier)

    def patent_apply_trend(self, identifier: str) -> Dict[str, Any]:
        """10.10 Get patent application trend (专利申请年份趋势)."""
        return self._get(f"/DataService/patents/v3/patentApplyCount", identifier)

    def patent_pub_trend(self, identifier: str) -> Dict[str, Any]:
        """10.11 Get patent publication trend (专利发布年份趋势)."""
        return self._get(f"/DataService/patents/v3/patentPubCount", identifier)

    # --- Software ---
    def software_list(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """10.12 Get software copyright list (软件著作信息)."""
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/software", identifier, params=params)

    # --- Work ---
    def work_list(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """10.13 Get work copyright list (作品信息)."""
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/work", identifier, params=params)
