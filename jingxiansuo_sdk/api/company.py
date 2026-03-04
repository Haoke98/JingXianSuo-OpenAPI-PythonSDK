
from typing import Optional, Dict, Any
from .base import BaseApi

class CompanyApi(BaseApi):
    """
    Handles Company Basic Information endpoints (Section 1).
    """

    def detail(self, identifier: str) -> Dict[str, Any]:
        """
        1.1 Get company details (工商信息).
        
        Args:
            identifier: Company ID, Name, or Credit Code.
        """
        return self._get(f"/DataService/api/v3/company/detail", identifier)

    def industrial_commercial_change(self, identifier: str, page_index: int = 1, page_size: int = 20, change_item_keywords: str = None) -> Dict[str, Any]:
        """
        1.2 Get industrial and commercial change information (工商变更).
        """
        params = {"pageIndex": page_index, "pageSize": page_size}
        if change_item_keywords:
            params["changeItemKeywords"] = change_item_keywords
        return self._get(f"/DataService/api/v3/company/industrialCommercialChange", identifier, params=params)

    def branch_org_list(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        1.3 Get branch organization list (分支机构).
        """
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/branchOrgList", identifier, params=params)

    def shareholder(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        1.4 Get shareholder information (股东信息).
        """
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/shareholder", identifier, params=params)

    def key_person_count(self, identifier: str) -> Dict[str, Any]:
        """
        1.5.1 Get key person count (主要人员计数).
        """
        return self._get(f"/DataService/api/v3/company/keyPerson/count", identifier)

    def key_person(self, identifier: str, page_index: int = 1, page_size: int = 20, is_history: int = 0) -> Dict[str, Any]:
        """
        1.5.2 Get key person information (主要人员/历史主要人员).
        
        Args:
            is_history: 1 for history, 0 for current.
        """
        params = {"pageIndex": page_index, "pageSize": page_size, "isHistory": is_history}
        return self._get(f"/DataService/api/v3/company/keyPerson", identifier, params=params)

    def juridical_person_company_list(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        1.6 Get list of companies with same legal representative (同法人企业).
        """
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/list/juridicalPersonCompany", identifier, params=params)

    def listed_company(self, identifier: str) -> Dict[str, Any]:
        """
        1.7 Get listed company information (上市信息).
        """
        return self._get(f"/DataService/api/v3/company/listed-company", identifier)

    def account_open(self, identifier: str) -> Dict[str, Any]:
        """
        1.8 Get account opening information (开户信息).
        """
        return self._get(f"/DataService/api/v3/company/accountOpen", identifier)

    def tag(self, identifier: str) -> Dict[str, Any]:
        """
        1.9 Get company tags (标签信息).
        """
        return self._get(f"/DataService/api/v3/company/tag", identifier)
