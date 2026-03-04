
import requests
import hashlib
import base64
import time
from datetime import datetime
from typing import Optional, Dict, Any
from .utils import determine_query_type
from .api.company import CompanyApi
from .api.risk import RiskApi
from .api.internet import InternetApi
from .api.intellectual import IntellectualApi
from .api.other import OtherApi
from .api.license import LicenseApi
from .api.tax import TaxApi

class JingXianSuoClient:
    def __init__(
        self, 
        app_id: str, 
        secret: str, 
        base_url: str = "https://api3.jingxiansuo.com",
        verify_ssl: bool = True
    ):
        """
        Initialize the JingXianSuo API Client.

        Args:
            app_id (str): The App ID provided by JingXianSuo.
            secret (str): The Secret Key provided by JingXianSuo.
            base_url (str, optional): Base URL for the API. Defaults to production URL.
            verify_ssl (bool, optional): Whether to verify SSL certificates. Defaults to True.
        """
        self.app_id = app_id
        self.secret = secret
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.session.verify = verify_ssl
        self.session.headers.update({
            "Content-Type": "application/json"
        })
        
        # Initialize sub-APIs
        self.company = CompanyApi(self)
        self.risk = RiskApi(self)
        self.internet = InternetApi(self)
        self.intellectual = IntellectualApi(self)
        self.other = OtherApi(self)
        self.license = LicenseApi(self)
        self.tax = TaxApi(self)

    def _generate_auth_headers(self) -> Dict[str, str]:
        """
        Generate Authorization and AuthorizationMD5 headers.
        
        Authorization: Base64(sassApi:{appId}:{timestamp})
        AuthorizationMD5: MD5(sassApi{secret}{timestamp}).upper()
        timestamp format: yyyyMMddHHmmss
        """
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        open_account = "sassApi"
        
        # Generate Authorization
        auth_str = f"{open_account}:{self.app_id}:{timestamp}"
        authorization = base64.b64encode(auth_str.encode('utf-8')).decode('utf-8')
        
        # Generate AuthorizationMD5
        md5_str = f"{open_account}{self.secret}{timestamp}"
        authorization_md5 = hashlib.md5(md5_str.encode('utf-8')).hexdigest().upper()
        
        return {
            "Authorization": authorization,
            "AuthorizationMD5": authorization_md5
        }

    def request(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        """
        Make a request to the API.

        Args:
            method (str): HTTP method (GET, POST, etc.)
            endpoint (str): API endpoint (e.g., /DataService/api/v3/company/detail)
            **kwargs: Additional arguments for requests.request

        Returns:
            Dict[str, Any]: The JSON response data.
        """
        if not endpoint.startswith("http"):
            url = f"{self.base_url}{endpoint}"
        else:
            url = endpoint
        
        # Generate fresh auth headers for each request
        auth_headers = self._generate_auth_headers()
        
        # Merge with existing headers if any
        headers = kwargs.pop('headers', {})
        headers.update(auth_headers)
        
        try:
            response = self.session.request(method, url, headers=headers, **kwargs)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            # Handle request errors (connection, timeout, etc.)
            raise e
        except ValueError as e:
            # Handle JSON decode errors
            # Only try to access response.text if response exists
            error_text = response.text if 'response' in locals() else "No response content"
            raise ValueError(f"Invalid JSON response: {error_text}") from e

    def determine_query_type(self, identifier: str) -> Optional[int]:
        """Helper to determine queryType for an identifier."""
        return determine_query_type(identifier)
