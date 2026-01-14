import asyncio
from twscrape import API
from twscrape.logger import set_log_level

async def main():
    api = API()
    set_log_level("DEBUG")
    
    print("=" * 60)
    print("Testing Twitter Scraper - User Lookup")
    print("=" * 60)
    
    # Try a simpler request first - user lookup
    print("\n[1] Testing user lookup (simpler API call)...")
    
    try:
        user = await api.user_by_login("twitter")
        print(f"\n✓ Success! Account is working!\n")
        print(f"User: @{user.username}")
        print(f"Name: {user.displayname}")
        print(f"Bio: {user.rawDescription[:100] if user.rawDescription else 'N/A'}...")
        print(f"Followers: {user.followersCount:,}")
        print(f"Following: {user.followingCount:,}")
        print(f"Tweets: {user.statusesCount:,}")
        print(f"Verified: {user.verified}")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print(f"Error type: {type(e)}")
        import traceback
        traceback.print_exc()
        return
    
    # Try getting user by ID
    print(f"\n\n[2] Testing user lookup by ID...")
    try:
        user = await api.user_by_id(44196397)  # Elon Musk's ID
        print(f"\n✓ Success!")
        print(f"User: @{user.username}")
        print(f"Name: {user.displayname}")
        print(f"Followers: {user.followersCount:,}")
        
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    asyncio.run(main())
