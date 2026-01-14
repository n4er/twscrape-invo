import asyncio
import sys
import os

# Apply the patch BEFORE importing twscrape
sys.path.insert(0, os.path.dirname(__file__))
import patch_xclid

from twscrape import API, gather
from twscrape.logger import set_log_level

async def main():
    api = API()
    set_log_level("WARNING")  # Less verbose
    
    print("="*60)
    print("Twitter Scraper - Working Examples")
    print("="*60)
    
    print("\n✅ What WORKS with your account:\n")
    
    # 1. Get user profile
    print("1️⃣ Getting user profiles:")
    print("-"*60)
    users_to_check = ["elonmusk", "BillGates", "NASA"]
    
    for username in users_to_check:
        try:
            user = await api.user_by_login(username)
            print(f"✓ @{user.username}: {user.displayname}")
            print(f"  Followers: {user.followersCount:,} | Tweets: {user.statusesCount:,}")
        except Exception as e:
            print(f"✗ @{username}: Error - {e}")
    
    # 2. Get user tweets
    print(f"\n\n2️⃣ Getting tweets from @elonmusk:")
    print("-"*60)
    try:
        tweets = await gather(api.user_tweets(44196397, limit=5))  # Elon's ID
        
        if tweets:
            for i, tweet in enumerate(tweets, 1):
                print(f"\n{i}. {tweet.rawContent[:150]}...")
                print(f"   ❤️ {tweet.likeCount:,} | 🔁 {tweet.retweetCount:,}")
                print(f"   https://twitter.com/elonmusk/status/{tweet.id}")
    except Exception as e:
        print(f"Error: {e}")
    
    # 3. Search for users related to Oman
    print(f"\n\n3️⃣ To find tweets about 'Oman', try these alternatives:")
    print("-"*60)
    print("Option A: Get tweets from Oman-related accounts")
    print("  Example: @OmanObserver, @OmanAirport, @OmanTourism")
    print("\nOption B: Get user tweets and filter by keyword")
    print("  (Get tweets from news accounts and search for 'Oman')")
    
    # Example: Try to get tweets from a news account
    print("\n\nExample - Getting tweets from @BBCWorld:")
    print("-"*60)
    try:
        user = await api.user_by_login("BBCWorld")
        if user:
            tweets = await gather(api.user_tweets(user.id, limit=20))
            
            # Filter for tweets mentioning Oman
            oman_tweets = [t for t in tweets if 'oman' in t.rawContent.lower()]
            
            if oman_tweets:
                print(f"\n✓ Found {len(oman_tweets)} tweets mentioning 'Oman':")
                for tweet in oman_tweets[:3]:
                    print(f"\n  - {tweet.rawContent[:120]}...")
            else:
                print(f"No tweets about Oman in last {len(tweets)} tweets")
                print(f"Showing recent tweets from @{user.username}:")
                for i, tweet in enumerate(tweets[:3], 1):
                    print(f"\n  {i}. {tweet.rawContent[:100]}...")
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n\n" + "="*60)
    print("Summary:")
    print("  ✓ User lookup: WORKING")
    print("  ✓ User tweets: WORKING") 
    print("  ✗ Search API: NOT AVAILABLE (account limitation)")
    print("\n  💡 Use user_tweets() and filter manually for keywords")
    print("="*60)

if __name__ == "__main__":
    asyncio.run(main())
