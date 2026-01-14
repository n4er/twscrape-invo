import asyncio
from twscrape import API, gather
from twscrape.logger import set_log_level

async def main():
    api = API()
    set_log_level("INFO")
    
    print("=" * 60)
    print("Twitter Scraper - Adding Account with Cookies")
    print("=" * 60)
    
    # Account credentials and cookies
    username = "DemoScrap"
    password = "@98769876nn"
    email = "smsnf.s.mb.t.d.ndny@gmail.com"
    cookies = "auth_token=b894b495bb77f9619e8949da2e1b52c3324df0db; ct0=5993ad6c11e879dfad92f0a1eee4abe756225658373edfcee5cf87f5283262af3077dd22295395e5df3c79b6a9b6e81b35828d5eb0b44828d59ec7cebb6965b6dcbe13bc09288c4edd91721cae23da65; twid=u%3D2011301566477901824; kdt=FbMZpVDXVa47n9emZ9fPqHdLr1VUZmtzxsQv9PLG"
    
    # Remove old account if exists and add new one with cookies
    print(f"\n[1] Setting up account with cookies...")
    try:
        # Remove existing account
        await api.pool.delete_accounts([username])
        print(f"  Removed old account entry")
    except:
        pass
    
    try:
        await api.pool.add_account(username, password, email, "", cookies=cookies)
        print(f"✓ Account {username} added with cookies successfully")
    except Exception as e:
        print(f"Error adding account: {e}")
        return
    
    # Check account status
    print(f"\n[2] Checking account status...")
    accounts = await api.pool.accounts_info()
    for acc in accounts:
        print(f"  Username: {acc.get('username', 'N/A')}")
        print(f"  Active: {acc.get('active', False)}")
        print(f"  Error: {acc.get('error_msg', 'None')}")
    
    # Test the account by searching
    print(f"\n[3] Testing account with a search query...")
    print("=" * 60)
    
    try:
        # Search for recent tweets
        print("\n🔍 Searching for tweets about 'AI'...")
        tweets = await gather(api.search("AI", limit=5))
        
        if tweets:
            print(f"\n✓ Successfully scraped {len(tweets)} tweets!\n")
            for i, tweet in enumerate(tweets, 1):
                print(f"\n--- Tweet {i} ---")
                print(f"Author: @{tweet.user.username} ({tweet.user.displayname})")
                print(f"Content: {tweet.rawContent[:150]}{'...' if len(tweet.rawContent) > 150 else ''}")
                print(f"Stats: ❤️ {tweet.likeCount} | 🔁 {tweet.retweetCount} | 💬 {tweet.replyCount}")
                print(f"Date: {tweet.date}")
                print(f"URL: https://twitter.com/{tweet.user.username}/status/{tweet.id}")
        else:
            print("⚠️ No tweets found")
            
    except Exception as e:
        print(f"\n❌ Error during scraping: {e}")
        print("\nThis could mean:")
        print("  - Cookies are invalid or expired")
        print("  - Account is locked/suspended")
        print("  - Rate limiting")
        return
    
    # Try getting user info
    print(f"\n\n[4] Testing user lookup...")
    try:
        user = await api.user_by_login("elonmusk")
        if user:
            print(f"\n✓ User lookup successful!")
            print(f"  Name: {user.displayname}")
            print(f"  Username: @{user.username}")
            print(f"  Followers: {user.followersCount:,}")
            print(f"  Following: {user.followingCount:,}")
            print(f"  Tweets: {user.statusesCount:,}")
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "=" * 60)
    print("✓ Account is working! You can now use the API for scraping.")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(main())
