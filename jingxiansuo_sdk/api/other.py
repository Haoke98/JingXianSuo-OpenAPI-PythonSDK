
from typing import Dict, Any, List
from .base import BaseApi

class OtherApi(BaseApi):
    """
    Handles other endpoints (Recruit, Bid, Certificate, Honor).
    """

    # --- Recruit (Section 9) ---
    def recruit_count(self, identifier: str) -> Dict[str, Any]:
        """9.1 Get recruit count (招聘整体概览和总计)."""
        return self._get(f"/DataService/api/v3/company/recruit/count", identifier)

    def recruit_list(self, identifier: str, page_index: int = 1, page_size: int = 20, job_keyword: str = None) -> Dict[str, Any]:
        """9.2.1 Get recruit list (招聘信息列表)."""
        data = {"pageIndex": page_index, "pageSize": page_size}
        if job_keyword:
            data["jobKeyword"] = job_keyword
            
        url = f"/DataService/api/v3/company/joblist/{identifier}"
        params = {}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
        return self.client.request("POST", url, json=data, params=params)

    def recruit_detail(self, detail_id: str) -> Dict[str, Any]:
        """9.2.2 Get recruit detail (招聘信息详情)."""
        return self.client.request("GET", f"/DataService/api/v3/company/joblist/detail/{detail_id}")

    # --- Bid (Section 11) ---
    def bid_count(self, identifier: str) -> Dict[str, Any]:
        """11.1 Get bid count (招投标数量总计)."""
        return self._get(f"/DataService/api/v3/company/bid/count", identifier)

    def bid_header(self, identifier: str) -> Dict[str, Any]:
        """11.2.1 Get bid headers (发布渠道)."""
        return self._get(f"/DataService/api/v3/company/bid/header", identifier)

    def bid_list(self, identifier: str, role_type: int = 200, page_index: int = 1, page_size: int = 20, 
                 title_keyword: str = None, roles: List[int] = None, come_from: List[str] = None) -> Dict[str, Any]:
        """
        11.2.2 Get bid list (招投标信息列表).
        
        Args:
            role_type: 100 (Tenderee), 200 (Bidder), 300 (Agency), 400 (Mentioned).
        """
        data = {"pageIndex": page_index, "pageSize": page_size}
        if title_keyword:
            data["titleKeyword"] = title_keyword
        if roles:
            data["role"] = roles
        if come_from:
            data["comeFromArr"] = come_from
            
        url = f"/DataService/api/v3/company/bid/{role_type}/{identifier}"
        params = {}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
        return self.client.request("POST", url, json=data, params=params)

    def bid_detail(self, detail_id: str, company_id: str, role_type: int = 400) -> Dict[str, Any]:
        """11.2.3 Get bid detail (招投标信息详情)."""
        data = {"type": role_type, "company_id": company_id}
        return self.client.request("POST", f"/DataService/api/v3/company/bid/detail/{detail_id}", json=data)

    # --- Certificate (Section 12) ---
    def cert_count(self, identifier: str) -> Dict[str, Any]:
        """12.1 Get certificate count (证书整体概览和总计)."""
        return self._get(f"/DataService/api/v3/company/cert/count", identifier)

    def cert_overview(self, identifier: str) -> Dict[str, Any]:
        """12.2.1 Get certificate overview (证书相关信息)."""
        return self._get(f"/DataService/api/v3/company/certOverviewNew", identifier)

    def cert_list(self, identifier: str, page_index: int = 1, page_size: int = 20,
                  organization_people_min: int = None, organization_people_max: int = None,
                  cert_type_keyword: List[str] = None, cert_name_keyword: List[str] = None,
                  states: List[str] = None) -> Dict[str, Any]:
        """12.2.2 Get certificate list (资质信息列表)."""
        data = {"pageIndex": page_index, "pageSize": page_size}
        if organization_people_min is not None:
            data["organizationPeopleMinCount"] = organization_people_min
        if organization_people_max is not None:
            data["organizationPeopleMaxCount"] = organization_people_max
        if cert_type_keyword:
            data["certTypeKeyword"] = cert_type_keyword
        if cert_name_keyword:
            data["certNameKeyword"] = cert_name_keyword
        if states:
            data["states"] = states
            
        url = f"/DataService/api/v3/company/certListNew/{identifier}"
        params = {}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
        return self.client.request("POST", url, json=data, params=params)

    def cert_detail(self, detail_id: str) -> Dict[str, Any]:
        """12.2.3 Get certificate detail (资质信息详情)."""
        return self.client.request("GET", f"/DataService/api/v3/company/certListNew/detail/{detail_id}")

    def register_header(self, identifier: str) -> Dict[str, Any]:
        """12.3.1 Get register header (人员类别)."""
        return self._get(f"/DataService/api/v3/company/registerHeader", identifier)

    def register_list(self, identifier: str, page_index: int = 1, page_size: int = 20,
                      valid_end: Dict[str, int] = None, register_type_keyword: List[str] = None) -> Dict[str, Any]:
        """12.3.2 Get register list (人员信息列表)."""
        data = {"pageIndex": page_index, "pageSize": page_size}
        if valid_end:
            data["validEnd"] = valid_end
        if register_type_keyword:
            data["registerTypeKeyword"] = register_type_keyword
            
        url = f"/DataService/api/v3/company/registerList/{identifier}"
        params = {}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
        return self.client.request("POST", url, json=data, params=params)

    def register_detail(self, detail_id: str) -> Dict[str, Any]:
        """12.3.3 Get register detail (人员信息详情)."""
        return self.client.request("GET", f"/DataService/api/v3/company/registerList/detail/{detail_id}")

    def review_list(self, identifier: str, page_index: int = 1, page_size: int = 20,
                    review_approve_keyword: List[str] = None) -> Dict[str, Any]:
        """12.4 Get review list (审查信息)."""
        data = {"pageIndex": page_index, "pageSize": page_size}
        if review_approve_keyword:
            data["reviewApproveKeyword"] = review_approve_keyword
            
        url = f"/DataService/api/v3/company/reviewList/{identifier}"
        params = {}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
        return self.client.request("POST", url, json=data, params=params)

    # --- Honor (Section 13) ---
    def honor_count(self, identifier: str) -> Dict[str, Any]:
        """13.1 Get honor count (荣誉数量总计)."""
        return self._get(f"/DataService/api/v3/company/honor/count", identifier)

    def cur_honor_list(self, identifier: str, page_index: int = 1, page_size: int = 20,
                       honor_name: List[str] = None) -> Dict[str, Any]:
        """13.2.1 Get current honor list (当前荣誉列表)."""
        data = {"pageIndex": page_index, "pageSize": page_size}
        if honor_name:
            data["honorName"] = honor_name
            
        url = f"/DataService/api/v3/company/curhonor/{identifier}"
        params = {}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
        return self.client.request("POST", url, json=data, params=params)

    def cur_honor_detail(self, detail_id: str) -> Dict[str, Any]:
        """13.2.2 Get current honor detail (当前荣誉详情)."""
        return self.client.request("GET", f"/DataService/api/v3/company/curhonor/detail/{detail_id}")
