
from typing import Dict, Any, List
from .base import BaseApi

class RiskApi(BaseApi):
    """
    Handles Risk Information endpoints (Section 4).
    """

    def business_exception_count(self, identifier: str) -> Dict[str, Any]:
        """
        4.1.1 Get business exception count (经营异常计数).
        """
        return self._get(f"/DataService/api/v3/company/business/count", identifier)

    def operation_except(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        4.1.2 Get business exception info (经营异常信息).
        """
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/operationExcept", identifier, params=params)

    def punishment(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        4.1.3 Get administrative punishment info (行政处罚信息).
        """
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/punishment", identifier, params=params)

    def judicial_count(self, identifier: str) -> Dict[str, Any]:
        """
        4.2.1 Get judicial information count (司法信息计数).
        """
        return self._get(f"/DataService/api/v3/company/judicial/count", identifier)

    def law_list(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        4.2.2.1 Get law case list (裁判文书列表).
        """
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/lawList", identifier, params=params)

    def law_detail(self, detail_id: str) -> Dict[str, Any]:
        """
        4.2.2.2 Get law case detail (裁判文书详情).
        """
        return self.client.request("GET", f"/DataService/api/v3/company/lawDetail/{detail_id}")

    def court_notice_list(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        4.2.3.1 Get court notice list (法院公告列表).
        """
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/courtNoticeList", identifier, params=params)

    def court_notice_detail(self, detail_id: str) -> Dict[str, Any]:
        """
        4.2.3.2 Get court notice detail (法院公告详情).
        """
        return self.client.request("GET", f"/DataService/api/v3/company/courtNoticeDetail/{detail_id}")

    def court_trial_list(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        4.2.4.1 Get court trial list (开庭公告列表).
        """
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/courtTrialList", identifier, params=params)

    def court_trial_detail(self, detail_id: str) -> Dict[str, Any]:
        """
        4.2.4.2 Get court trial detail (开庭公告详情).
        """
        return self.client.request("GET", f"/DataService/api/v3/company/courtTrialDetail/{detail_id}")

    def cases_info_list(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        4.2.5.1 Get case info list (立案信息列表).
        """
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/casesInfoList", identifier, params=params)

    def cases_info_detail(self, detail_id: str) -> Dict[str, Any]:
        """
        4.2.5.2 Get case info detail (立案信息详情).
        """
        return self.client.request("GET", f"/DataService/api/v3/company/casesInfoDetail/{detail_id}")

    def termination_overview(self, identifier: str) -> Dict[str, Any]:
        """
        4.2.6.1 Get termination case overview (终本案件总览).
        """
        return self._get(f"/DataService/api/v3/company/termination", identifier)

    def termination_case_list(self, identifier: str, case_type: int = 0, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        4.2.6.2 Get termination case list (终本案件信息列表).
        
        Args:
            case_type: 0 for current, 1 for history.
        """
        # POST /DataService/api/v3/company/terminationCaseList/{id}/{type}
        # But wait, usually identifiers are processed.
        # If I use identifier in path, I should handle queryType?
        # The doc example: POST /DataService/api/v3/company/terminationCaseList/5bb6d7aba9ae9a74da9cc332/0
        # It uses ID.
        # Does it support name?
        # "所有支持企业ID入参的接口..."
        # So yes.
        # But for POST, where do I put queryType? In query params? Or in body?
        # The doc says "在url路径新增参数 queryType=1".
        # So I can append queryType to URL.
        
        data = {"pageIndex": page_index, "pageSize": page_size}
        
        # Build URL
        url = f"/DataService/api/v3/company/terminationCaseList/{identifier}/{case_type}"
        params = {}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
            
        return self.client.request("POST", url, json=data, params=params)

    def serious_illegal(self, identifier: str, tag: int = 0, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        4.2.7 Get serious illegal info (严重违法).
        
        Args:
            tag: 0 for serious illegal, 1 for history.
        """
        # POST /DataService/judicial/serious/{id}
        data = {"pageIndex": page_index, "pageSize": page_size, "tag": tag}
        
        url = f"/DataService/judicial/serious/{identifier}"
        params = {}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
            
        return self.client.request("POST", url, json=data, params=params)

    def exec_person(self, identifier: str, tag: int = 0, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        4.2.8 Get executed person info (被执行人).
        """
        data = {"pageIndex": page_index, "pageSize": page_size, "tag": tag}
        url = f"/DataService/judicial/exec-person/{identifier}"
        params = {}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
        return self.client.request("POST", url, json=data, params=params)

    def breach_of_trust(self, identifier: str, tag: int = 0, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        4.2.9 Get breach of trust info (失信被执行人).
        """
        data = {"pageIndex": page_index, "pageSize": page_size, "tag": tag}
        url = f"/DataService/judicial/breach-of-trust/{identifier}"
        params = {}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
        return self.client.request("POST", url, json=data, params=params)

    def high_spending(self, identifier: str, tag: int = 0, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        4.2.10 Get high spending restriction info (限制高消费).
        """
        data = {"pageIndex": page_index, "pageSize": page_size, "tag": tag}
        url = f"/DataService/judicial/high-spending/{identifier}"
        params = {}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
        return self.client.request("POST", url, json=data, params=params)

    def chattel_mortgages(self, identifier: str, tag: int = 0, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        4.2.11.1 Get chattel mortgage list (动产抵押列表).
        """
        data = {"pageIndex": page_index, "pageSize": page_size, "tag": tag}
        url = f"/DataService/judicial/chattel-mortgages/{identifier}"
        params = {}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
        return self.client.request("POST", url, json=data, params=params)

    def mortgages_detail(self, detail_id: str) -> Dict[str, Any]:
        """
        4.2.11.2 Get chattel mortgage detail (动产抵押详情).
        """
        return self.client.request("GET", f"/DataService/judicial/mortgages/{detail_id}")

    def bankruptcy_list(self, identifier: str, page_index: int = 1, page_size: int = 20, sort_field: str = "publicDate", sort_type: int = -1) -> Dict[str, Any]:
        """
        4.2.12.1 Get bankruptcy info list (破产信息列表).
        """
        data = {
            "pageIndex": page_index, 
            "pageSize": page_size,
            "sortField": sort_field,
            "sortType": sort_type
        }
        url = f"/DataService/judicial/bankruptcy/{identifier}"
        params = {}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
        return self.client.request("POST", url, json=data, params=params)

    def bankruptcy_detail(self, detail_id: str) -> Dict[str, Any]:
        """
        4.2.12.2 Get bankruptcy detail (破产信息详情).
        """
        return self.client.request("GET", f"/DataService/judicial/bankruptcy/detail/{detail_id}")
