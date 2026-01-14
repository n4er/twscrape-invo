import asyncio
from twscrape import API, gather
from twscrape.logger import set_log_level

async def main():
    # Initialize the API
    api = API()
    
    # Set log level to see detailed information
    set_log_level("INFO")
    
    print("=" * 60)
    print("Twitter Scraper - Adding Account & Starting Scraping")
    print("=" * 60)
    
    # Account credentials
    username = "DemoScrap"
    password = "@98769876nn"
    email = "smsnf.s.mb.t.d.ndny@gmail.com"
    email_password = ""  # Email password (if needed for verification codes)
    
    # Add account
    print(f"\n[1] Adding account: {username}")
    try:
        await api.pool.add_account(username, password, email, email_password)
        print(f"✓ Account {username} added successfully")
    except Exception as e:
        print(f"Note: {e}")
        print("Account might already exist, continuing...")
    
    # Try to login
    print(f"\n[2] Attempting to login...")
    try:
        await api.pool.login_all()
        print("✓ Login process completed")
    except Exception as e:
        print(f"Login error: {e}")
    
    # Check account status
    print(f"\n[3] Checking account status...")
    accounts = await api.pool.accounts_info()
    for acc in accounts:
        print(f"  Username: {acc.get('username', 'N/A')}")
        print(f"  Active: {acc.get('active', 'N/A')}")
        print(f"  Error Message: {acc.get('error_msg', 'None')}")
        print(f"  Last Used: {acc.get('last_used', 'Never')}")
    
    # Try some basic scraping
    print(f"\n[4] Testing scraping functionality...")
    
    try:
        # Search for recent tweets about Python
        print("\n📝 Searching for tweets about 'Python programming'...")
        tweets = await gather(api.search("Python programming", limit=5))
        
        if tweets:
            print(f"\n✓ Found {len(tweets)} tweets:\n")
            for i, tweet in enumerate(tweets, 1):
                print(f"{i}. @{tweet.user.username}: {tweet.rawContent[:100]}...")
                print(f"   Likes: {tweet.likeCount}, Retweets: {tweet.retweetCount}")
                print(f"   URL: https://twitter.com/{tweet.user.username}/status/{tweet.id}\n")
        else:
            print("No tweets found")
            
    except Exception as e:
        print(f"⚠️ Error during scraping: {e}")
        print("\nPossible reasons:")
        print("  - Account needs verification")
        print("  - Account is locked or suspended")
        print("  - Invalid credentials")
        print("  - Rate limiting")
        print("\nTry checking account status or adding cookies instead of password")

if __name__ == "__main__":
    asyncio.run(main())
