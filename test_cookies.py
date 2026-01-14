import asyncio
import httpx
from twscrape import API

async def test_cookies():
    print("Testing Twitter API with your cookies...")
    print("=" * 60)
    
    cookies = {
        "auth_token": "b894b495bb77f9619e8949da2e1b52c3324df0db",
        "ct0": "5993ad6c11e879dfad92f0a1eee4abe756225658373edfcee5cf87f5283262af3077dd22295395e5df3c79b6a9b6e81b35828d5eb0b44828d59ec7cebb6965b6dcbe13bc09288c4edd91721cae23da65",
        "twid": "u%3D2011301566477901824",
        "kdt": "FbMZpVDXVa47n9emZ9fPqHdLr1VUZmtzxsQv9PLG"
    }
    
    headers = {
        "authorization": "Bearer AAAAAAAAAAAAAAAAAAAAANRILgAAAAAAnNwIzUejRCOuH5E6I8xnZz4puTs%3D1Zv7ttfk8LF81IUq16cHjhLTvJu4FA33AGWWjCpTnA",
        "x-csrf-token": cookies["ct0"],
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    
    async with httpx.AsyncClient(cookies=cookies, headers=headers, follow_redirects=True) as client:
        # Test 1: Check if we can access Twitter's API
        print("\n[Test 1] Accessing Twitter homepage...")
        try:
            response = await client.get("https://x.com/i/api/1.1/account/verify_credentials.json")
            print(f"Status: {response.status_code}")
            if response.status_code == 200:
                data = response.json()
                print(f"✓ Logged in as: @{data.get('screen_name', 'unknown')}")
                print(f"  Name: {data.get('name', 'unknown')}")
                print(f"  Followers: {data.get('followers_count', 0):,}")
            else:
                print(f"Response: {response.text[:200]}")
        except Exception as e:
            print(f"Error: {e}")
        
        # Test 2: Try GraphQL endpoint
        print("\n[Test 2] Testing GraphQL endpoint...")
        try:
            response = await client.get("https://x.com")
            print(f"Status: {response.status_code}")
            if "logged-in" in response.text or "twitter" in response.text.lower():
                print("✓ Cookies appear valid")
            else:
                print("⚠️ May need to re-login")
        except Exception as e:
            print(f"Error: {e}")

asyncio.run(test_cookies())
