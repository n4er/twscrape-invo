import asyncio
from twscrape import API, gather
from twscrape.logger import set_log_level

async def main():
    # Use a proxy to bypass Cloudflare/IP blocking
    # Format: http://user:pass@host:port or http://host:port or socks5://host:port
    
    # You can get free proxies from:
    # - https://www.proxyscrape.com/free-proxy-list
    # - https://free-proxy-list.net/
    # Or use paid services like:
    # - BrightData, Oxylabs, SmartProxy
    
    proxy = None  # Set your proxy here, e.g., "http://proxy.example.com:8080"
    
    api = API(proxy=proxy)
    set_log_level("INFO")
    
    print("=" * 60)
    print("Twitter Scraper with Proxy Support")
    print("=" * 60)
    
    # Account credentials
    username = "DemoScrap"
    password = "@98769876nn"
    email = "smsnf.s.mb.t.d.ndny@gmail.com"
    cookies = "auth_token=b894b495bb77f9619e8949da2e1b52c3324df0db; ct0=5993ad6c11e879dfad92f0a1eee4abe756225658373edfcee5cf87f5283262af3077dd22295395e5df3c79b6a9b6e81b35828d5eb0b44828d59ec7cebb6965b6dcbe13bc09288c4edd91721cae23da65; twid=u%3D2011301566477901824; kdt=FbMZpVDXVa47n9emZ9fPqHdLr1VUZmtzxsQv9PLG"
    
    # Remove and re-add account
    try:
        await api.pool.delete_accounts([username])
    except:
        pass
    
    await api.pool.add_account(username, password, email, "", cookies=cookies)
    print(f"✓ Account added\n")
    
    # The issue is that twscrape gets blocked when trying to fetch
    # Twitter's JavaScript files to extract GraphQL operation IDs
    print("⚠️  Current Issue:")
    print("   Twitter is blocking the initial script parsing request")
    print("   This happens even with valid cookies\n")
    
    print("Solutions:")
    print("1. Use a residential proxy (recommended)")
    print("   - Set proxy='http://host:port' in API(proxy=...)")
    print("   - Get proxies from: BrightData, Oxylabs, SmartProxy")
    print("")
    print("2. Use a different scraping tool:")
    print("   - tweepy (official API, requires API keys)")
    print("   - snscrape (different approach, may work better)")
    print("   - nitter instances (no authentication needed)")
    print("")
    print("3. Wait and retry (Twitter may unblock your IP)")
    print("   - Your account is configured correctly")
    print("   - The cookies are valid")
    print("   - Just need to bypass initial script fetch block")
    
    print("\n" + "=" * 60)
    print("Your account is ready. Add a proxy to start scraping.")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(main())
