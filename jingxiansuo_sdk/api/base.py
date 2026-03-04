
from ..utils import determine_query_type

class BaseApi:
    def __init__(self, client):
        self.client = client

    def _get(self, endpoint: str, identifier: str = None, params: dict = None, **kwargs):
        """
        Helper method for GET requests with identifier processing.
        """
        if params is None:
            params = {}
            
        url = endpoint
        if identifier:
            # Check queryType
            query_type = determine_query_type(identifier)
            if query_type:
                params['queryType'] = query_type
            
            # Construct URL with identifier
            if identifier:
                # If identifier is passed, it should be appended to the URL
                # But check if URL already ends with slash
                if url.endswith('/'):
                    url = f"{url}{identifier}"
                else:
                    url = f"{url}/{identifier}"
        
        return self.client.request("GET", url, params=params, **kwargs)

    def _post(self, endpoint: str, identifier: str = None, data: dict = None, **kwargs):
        """
        Helper method for POST requests with identifier processing.
        """
        if data is None:
            data = {}
            
        url = endpoint
        if identifier:
            # Check queryType (POST requests usually don't use queryType in URL unless specified)
            # However, some POST requests take ID in path.
            if url.endswith('/'):
                url = f"{url}{identifier}"
            else:
                url = f"{url}/{identifier}"
        
        return self.client.request("POST", url, json=data, **kwargs)
