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
    set_log_level("INFO")
    
    print("="*60)
    print("Searching Twitter for: Oman")
    print("="*60)
    
    try:
        print("\n🔍 Searching for tweets about 'Oman'...\n")
        
        # Try with different search parameters
        tweets = await gather(api.search("Oman", limit=10))
        
        if tweets:
            print(f"✓ Found {len(tweets)} tweets about Oman:\n")
            
            for i, tweet in enumerate(tweets, 1):
                print(f"\n{'='*60}")
                print(f"Tweet #{i}")
                print(f"{'='*60}")
                print(f"Author: @{tweet.user.username} ({tweet.user.displayname})")
                print(f"Posted: {tweet.date}")
                print(f"\nContent:\n{tweet.rawContent}")
                print(f"\nStats: ❤️ {tweet.likeCount:,} | 🔁 {tweet.retweetCount:,} | 💬 {tweet.replyCount:,}")
                print(f"URL: https://twitter.com/{tweet.user.username}/status/{tweet.id}")
                
        else:
            print("⚠️ No tweets found for 'Oman'")
            print("\nPossible reasons:")
            print("  - Account has limited search permissions")
            print("  - Search API requires different authentication")
            print("  - Try searching with specific user tweets instead")
            
            # Alternative: Search user tweets
            print("\n" + "-"*60)
            print("Trying alternative: Get tweets from a specific user...")
            print("-"*60)
            
            # Get tweets from Twitter official account as example
            user = await api.user_by_login("twitter")
            if user:
                tweets = await gather(api.user_tweets(user.id, limit=5))
                print(f"\n✓ Found {len(tweets)} tweets from @{user.username}")
                
                for i, tweet in enumerate(tweets[:3], 1):
                    print(f"\n  {i}. {tweet.rawContent[:100]}...")
            
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
    
    print("\n" + "="*60)

if __name__ == "__main__":
    asyncio.run(main())
