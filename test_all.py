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
    print("Twitter Scraper - Full Test")
    print("="*60)
    
    # Test multiple operations
    operations = [
        ("Search for 'AI'", lambda: gather(api.search("AI", limit=5))),
        ("Search for 'Elon Musk'", lambda: gather(api.search("elon musk", limit=5))),
        ("Get @elonmusk tweets", lambda: gather(api.user_tweets(44196397, limit=5))),
        ("Get @Twitter user info", lambda: api.user_by_login("Twitter")),
    ]
    
    for name, operation in operations:
        print(f"\n[Test] {name}")
        print("-" * 60)
        try:
            result = await operation()
            
            if isinstance(result, list):
                print(f"✓ Found {len(result)} items")
                for i, item in enumerate(result[:3], 1):
                    if hasattr(item, 'rawContent'):
                        print(f"  {i}. Tweet: {item.rawContent[:80]}...")
                    elif hasattr(item, 'username'):
                        print(f"  {i}. User: @{item.username}")
            else:
                if hasattr(result, 'username'):
                    print(f"✓ User: @{result.username} - {result.displayname}")
                    print(f"  Followers: {result.followersCount:,}")
                else:
                    print(f"✓ Result: {result}")
                    
        except Exception as e:
            print(f"✗ Error: {e}")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    asyncio.run(main())
