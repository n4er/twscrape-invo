import asyncio
from twscrape import API, gather
from twscrape.logger import set_log_level

async def main():
    api = API()
    set_log_level("INFO")
    
    print("=" * 60)
    print("Twitter Scraper - Add Account with Cookies")
    print("=" * 60)
    
    print("\n⚠️  Password-based login is blocked by Cloudflare.")
    print("You need to provide cookies from a logged-in browser session.\n")
    
    print("How to get cookies:")
    print("=" * 60)
    print("1. Open Twitter/X in your browser and login")
    print("2. Press F12 to open Developer Tools")
    print("3. Go to the 'Application' or 'Storage' tab")
    print("4. Click on 'Cookies' → 'https://x.com'")
    print("5. Find and copy these cookie values:")
    print("   - auth_token (required)")
    print("   - ct0 (required)")
    print("6. Format them as: 'auth_token=VALUE1; ct0=VALUE2'")
    print("=" * 60)
    
    # Example of how to add account with cookies
    print("\n\nOnce you have the cookies, use this code:")
    print("-" * 60)
    print("""
username = "DemoScrap"
password = "@98769876nn"  # Still needed for account info
email = "smsnf.s.mb.t.d.ndny@gmail.com"
cookies = "auth_token=YOUR_AUTH_TOKEN; ct0=YOUR_CT0_TOKEN"

await api.pool.add_account(username, password, email, "", cookies=cookies)
    """)
    print("-" * 60)
    
    # Check current accounts
    print("\n\nCurrent accounts in database:")
    accounts = await api.pool.accounts_info()
    if accounts:
        for i, acc in enumerate(accounts, 1):
            print(f"\n{i}. {acc.get('username', 'N/A')}")
            print(f"   Active: {acc.get('active', False)}")
            print(f"   Error: {acc.get('error_msg', 'None')}")
    else:
        print("No accounts found")

if __name__ == "__main__":
    asyncio.run(main())
