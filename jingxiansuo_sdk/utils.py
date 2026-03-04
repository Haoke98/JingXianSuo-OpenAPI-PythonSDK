
import re

def determine_query_type(identifier: str) -> int:
    """
    Determine the queryType based on the input identifier.
    Returns:
        1: Company Name
        2: Unified Social Credit Code
        None: Company ID (MongoDB ID style)
    """
    if not identifier:
        return None
        
    # Check for MongoDB ID (24 hex characters)
    if re.match(r'^[0-9a-fA-F]{24}$', identifier):
        return None
        
    # Check for Unified Social Credit Code (18 alphanumeric characters)
    # Usually starts with 9
    if re.match(r'^[0-9A-Z]{18}$', identifier):
        return 2
        
    # Default to Company Name
    return 1
