import asyncio
import sys
import os

# Apply the patch BEFORE importing twscrape
sys.path.insert(0, os.path.dirname(__file__))
import patch_xclid  # This patches the XClIdGen

from twscrape import API, gather
from twscrape.logger import set_log_level

async def main():
    api = API()
    set_log_level("INFO")
    
    print("=" * 60)
    print("Twitter Scraper - Using Pre-configured GraphQL Operations")
    print("=" * 60)
    
    # Account credentials
    username = "DemoScrap"
    password = "@98769876nn"
    email = "smsnf.s.mb.t.d.ndny@gmail.com"
    cookies = "auth_token=b894b495bb77f9619e8949da2e1b52c3324df0db; ct0=5993ad6c11e879dfad92f0a1eee4abe756225658373edfcee5cf87f5283262af3077dd22295395e5df3c79b6a9b6e81b35828d5eb0b44828d59ec7cebb6965b6dcbe13bc09288c4edd91721cae23da65; twid=u%3D2011301566477901824; kdt=FbMZpVDXVa47n9emZ9fPqHdLr1VUZmtzxsQv9PLG"
    
    # Remove and re-add account
    print("\n[1] Setting up account...")
    try:
        await api.pool.delete_accounts([username])
    except:
        pass
    
    await api.pool.add_account(username, password, email, "", cookies=cookies)
    print(f"✓ Account {username} added\n")
    
    # Check account status
    accounts = await api.pool.accounts_info()
    for acc in accounts:
        print(f"Username: {acc.get('username')}")
        print(f"Active: {acc.get('active')}")
    
    # Test scraping
    print(f"\n[2] Testing search (this will use hardcoded GraphQL ops)...")
    print("=" * 60)
    
    try:
        print("\n🔍 Searching for tweets about 'Python'...")
        tweets = await gather(api.search("Python", limit=3))
        
        if tweets:
            print(f"\n✓ Success! Found {len(tweets)} tweets:\n")
            for i, tweet in enumerate(tweets, 1):
                print(f"\n--- Tweet {i} ---")
                print(f"@{tweet.user.username}: {tweet.rawContent[:120]}...")
                print(f"Likes: {tweet.likeCount} | Retweets: {tweet.retweetCount}")
        else:
            print("No tweets found")
            
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return
    
    # Try user lookup
    print(f"\n\n[3] Testing user lookup...")
    try:
        user = await api.user_by_login("elonmusk")
        if user:
            print(f"✓ Found user: @{user.username}")
            print(f"  Name: {user.displayname}")
            print(f"  Followers: {user.followersCount:,}")
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "=" * 60)
    print("✓ Scraping complete!")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(main())
