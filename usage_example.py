
from jingxiansuo_sdk.client import JingXianSuoClient
import json
import os

def main():
    # Replace with your actual credentials
    # You can set these in your environment variables or replace them here
    app_id = os.getenv("JINGXIANSUO_APP_ID", "YOUR_APP_ID")
    secret = os.getenv("JINGXIANSUO_SECRET", "YOUR_SECRET")
    base_url = os.getenv("JINGXIANSUO_BASE_URL", "https://baize-open-api3.staging.ukuaiqi.com")
    
    if app_id == "YOUR_APP_ID" or secret == "YOUR_SECRET":
        print("Please set your APP_ID and SECRET in the script or environment variables.")
        return

    # Initialize the client
    client = JingXianSuoClient(
        app_id=app_id,
        secret=secret,
        base_url=base_url
    )
    
    # 1. Get Company Details
    # You can use Company Name, Credit Code, or Company ID
    company_name = "成都乐云互动网络技术有限公司"
    print(f"Fetching details for {company_name}...")
    try:
        details = client.company.detail(company_name)
        print("Company Details:")
        print(json.dumps(details, indent=2, ensure_ascii=False))
        
        if details.get('status') == 200 and details.get('data'):
            company_id = details['data']['id']
            print(f"Company ID: {company_id}")
            
            # 2. Get Administrative Licenses
            print(f"\nFetching licenses for {company_id}...")
            licenses = client.license.list(company_id)
            print("Licenses:")
            print(json.dumps(licenses, indent=2, ensure_ascii=False))
            
            # 3. Get Tax Info
            print(f"\nFetching tax info for {company_id}...")
            tax_info = client.tax.detail(company_id)
            print("Tax Info:")
            print(json.dumps(tax_info, indent=2, ensure_ascii=False))
            
            # 4. Get Risk Info (e.g., Judicial Count)
            print(f"\nFetching judicial count for {company_id}...")
            judicial_count = client.risk.judicial_count(company_id)
            print("Judicial Count:")
            print(json.dumps(judicial_count, indent=2, ensure_ascii=False))
            
            # 5. Get Website Info
            print(f"\nFetching website info for {company_id}...")
            website_info = client.internet.website_record(company_id)
            print("Website Info:")
            print(json.dumps(website_info, indent=2, ensure_ascii=False))
            
            # 6. Get Trademark Info
            print(f"\nFetching trademark info for {company_id}...")
            trademarks = client.intellectual.trademark_list(company_id)
            print("Trademarks:")
            print(json.dumps(trademarks, indent=2, ensure_ascii=False))
            
            # 7. Get Recruit Info
            print(f"\nFetching recruit info for {company_id}...")
            recruits = client.other.recruit_list(company_id)
            print("Recruits:")
            print(json.dumps(recruits, indent=2, ensure_ascii=False))
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
