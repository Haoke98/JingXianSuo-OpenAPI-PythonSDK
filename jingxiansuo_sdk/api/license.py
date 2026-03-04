
from typing import Dict, Any
from .base import BaseApi

class LicenseApi(BaseApi):
    """
    Handles Administrative License endpoints (Section 2).
    """

    def count(self, identifier: str) -> Dict[str, Any]:
        """
        2.1 Get administrative license count (许可证计数).
        """
        return self._get(f"/DataService/api/v3/company/license/count", identifier)

    def list(self, identifier: str, license_type: int = 0, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        2.2 Get administrative license list (行政许可/历史行政许可列表).
        
        Args:
            license_type: 0 for current, 1 for history.
        """
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/license/list/{license_type}", identifier, params=params)

    def detail(self, license_id: str) -> Dict[str, Any]:
        """
        2.3 Get administrative license detail (行政许可详情).
        
        Args:
            license_id: The ID of the specific license record (not company ID).
        """
        # Note: This endpoint takes license_id, not company identifier.
        # So we don't use the identifier processing logic for company ID here.
        # But BaseApi._get handles identifier appending.
        # Since license_id is just an ID string, determine_query_type will return None (if 24 chars) or 1 (if not).
        # However, this endpoint likely doesn't support queryType for license_id lookup.
        # It's a direct ID lookup.
        # We should just append the ID directly without queryType parameter.
        
        # We can use _get but need to make sure queryType is not added if it's not a company lookup.
        # BaseApi._get adds queryType if identifier looks like a name or credit code.
        # A license ID is likely a MongoDB ID (24 hex) or similar.
        # If it's 24 hex, determine_query_type returns None, so no queryType added. Correct.
        return self._get(f"/DataService/api/v3/company/license", license_id)
