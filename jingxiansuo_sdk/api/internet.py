
from typing import Dict, Any, List
from .base import BaseApi

class InternetApi(BaseApi):
    """
    Handles Internet/Digital Presence endpoints (Sections 5, 6, 7, 8).
    """

    # --- Website (Section 5) ---
    def website_count(self, identifier: str) -> Dict[str, Any]:
        """5.1 Get website count (网站备案计数)."""
        return self._get(f"/DataService/api/v3/company/website/count", identifier)

    def website_embody(self, identifier: str) -> Dict[str, Any]:
        """5.2 Get website modules (网站包含模块)."""
        return self._get(f"/DataService/api/v3/company/website/embody", identifier)

    def website_seo(self, identifier: str) -> Dict[str, Any]:
        """5.3 Get website SEO metrics (网站SEO指标)."""
        return self._get(f"/DataService/api/v3/company/website/seo", identifier)

    def website_skill(self, identifier: str) -> Dict[str, Any]:
        """5.4 Get website technical metrics (网站技术指标)."""
        return self._get(f"/DataService/api/v3/company/website/skill", identifier)

    def website_record(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """5.5 Get website record info (网站备案信息)."""
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/website/record", identifier, params=params)

    def website_ip(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """5.6 Get website IP info (网站IP信息)."""
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/website/ip", identifier, params=params)

    # --- Promotion (Section 6) ---
    def promotion_info(self, identifier: str) -> Dict[str, Any]:
        """6.1 Get promotion overview (推广情况总览)."""
        return self._get(f"/DataService/api/v3/company/onlinePromotion/info", identifier)

    def promotion_link(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """6.2 Get promotion links (推广链接)."""
        data = {"pageIndex": page_index, "pageSize": page_size}
        # POST request
        url = f"/DataService/api/v3/company/onlinePromotion/link/{identifier}"
        params = {}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
        return self.client.request("POST", url, json=data, params=params)

    def promotion_competitor(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """6.3 Get promotion competitors (竞品详情)."""
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/onlinePromotion/competitor", identifier, params=params)

    def promotion_keyword(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """6.4 Get promotion keywords (关键词详情)."""
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/onlinePromotion/keyword", identifier, params=params)

    # --- App (Section 7) ---
    def app_count(self, identifier: str) -> Dict[str, Any]:
        """7.1 Get app count (应用数量总计)."""
        return self._get(f"/DataService/api/v3/company/application/count", identifier)

    def app_list(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """7.2.1 Get app list (APP 列表)."""
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/app", identifier, params=params)

    def app_detail(self, detail_id: str) -> Dict[str, Any]:
        """7.2.2 Get app detail (APP 详情)."""
        return self.client.request("GET", f"/DataService/api/v3/company/app/detail/{detail_id}")

    def minapp_list(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """7.3.1 Get mini-app list (小程序列表)."""
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/minapp", identifier, params=params)

    def minapp_detail(self, detail_id: str) -> Dict[str, Any]:
        """7.3.2 Get mini-app detail (小程序详情)."""
        return self.client.request("GET", f"/DataService/api/v3/company/minapp/detail/{detail_id}")

    # --- Media (Section 8) ---
    def media_count(self, identifier: str) -> Dict[str, Any]:
        """8.1 Get media count (媒体数量总计)."""
        return self._get(f"/DataService/api/v3/company/media/count", identifier)

    def wechat_list(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """8.2 Get WeChat official accounts (微信公众号)."""
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/weMedia/wechat", identifier, params=params)

    def sina_list(self, identifier: str, page_index: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """8.3 Get Sina Weibo accounts (机构微博)."""
        params = {"pageIndex": page_index, "pageSize": page_size}
        return self._get(f"/DataService/api/v3/company/weMedia/sina", identifier, params=params)

    def news_header(self, identifier: str) -> Dict[str, Any]:
        """8.4 Get news sources (新闻来源)."""
        return self._get(f"/DataService/api/v3/company/newsHeader", identifier)

    def news_list(self, identifier: str, page_index: int = 1, page_size: int = 20, 
                  title_keyword: str = None, news_keyword: List[str] = None) -> Dict[str, Any]:
        """8.5 Get news list (新闻舆情)."""
        data = {"pageIndex": page_index, "pageSize": page_size}
        if title_keyword:
            data["titleKeyword"] = title_keyword
        if news_keyword:
            data["newsKeyword"] = news_keyword
            
        url = f"/DataService/api/v3/company/newsList/{identifier}"
        params = {}
        query_type = self.client.determine_query_type(identifier)
        if query_type:
            params['queryType'] = query_type
        return self.client.request("POST", url, json=data, params=params)
