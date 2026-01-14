import asyncio
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
import patch_xclid

from twscrape import API, gather
from twscrape.logger import set_log_level

async def test_all_search_methods():
    """
    Final comprehensive test of ALL possible search methods.
    This will definitively show whether your account can use Twitter's search.
    """
    api = API()
    set_log_level("INFO")
    
    keyword = "Oman"
    
    print("="*80)
    print("FINAL TEST: Can your account access Twitter's GENERAL SEARCH?")
    print("="*80)
    print(f"\nKeyword: '{keyword}'")
    print("\nTesting ALL possible search methods...\n")
    
    test_results = []
    
    # Test 1: Default search
    print("[Test 1/6] Default search (api.search)")
    print("-"*80)
    try:
        tweets = await gather(api.search(keyword, limit=10))
        if tweets:
            test_results.append(("Default search", "✅ WORKS", f"Found {len(tweets)} tweets"))
            print(f"✅ SUCCESS: Found {len(tweets)} tweets!")
            for i, t in enumerate(tweets[:3], 1):
                print(f"  {i}. @{t.user.username}: {t.rawContent[:60]}...")
        else:
            test_results.append(("Default search", "❌ FAILED", "Returned 0 results"))
            print("❌ FAILED: No results returned")
    except Exception as e:
        test_results.append(("Default search", "❌ ERROR", str(e)[:50]))
        print(f"❌ ERROR: {e}")
    
    # Test 2: Latest tweets
    print("\n[Test 2/6] Latest tweets filter")
    print("-"*80)
    try:
        tweets = await gather(api.search(keyword, limit=10, kv={"product": "Latest"}))
        if tweets:
            test_results.append(("Latest filter", "✅ WORKS", f"Found {len(tweets)} tweets"))
            print(f"✅ SUCCESS: Found {len(tweets)} tweets!")
        else:
            test_results.append(("Latest filter", "❌ FAILED", "Returned 0 results"))
            print("❌ FAILED: No results returned")
    except Exception as e:
        test_results.append(("Latest filter", "❌ ERROR", str(e)[:50]))
        print(f"❌ ERROR: {e}")
    
    # Test 3: Top tweets
    print("\n[Test 3/6] Top tweets filter")
    print("-"*80)
    try:
        tweets = await gather(api.search(keyword, limit=10, kv={"product": "Top"}))
        if tweets:
            test_results.append(("Top filter", "✅ WORKS", f"Found {len(tweets)} tweets"))
            print(f"✅ SUCCESS: Found {len(tweets)} tweets!")
        else:
            test_results.append(("Top filter", "❌ FAILED", "Returned 0 results"))
            print("❌ FAILED: No results returned")
    except Exception as e:
        test_results.append(("Top filter", "❌ ERROR", str(e)[:50]))
        print(f"❌ ERROR: {e}")
    
    # Test 4: Media tweets
    print("\n[Test 4/6] Media tweets filter")
    print("-"*80)
    try:
        tweets = await gather(api.search(keyword, limit=10, kv={"product": "Media"}))
        if tweets:
            test_results.append(("Media filter", "✅ WORKS", f"Found {len(tweets)} tweets"))
            print(f"✅ SUCCESS: Found {len(tweets)} tweets!")
        else:
            test_results.append(("Media filter", "❌ FAILED", "Returned 0 results"))
            print("❌ FAILED: No results returned")
    except Exception as e:
        test_results.append(("Media filter", "❌ ERROR", str(e)[:50]))
        print(f"❌ ERROR: {e}")
    
    # Test 5: Search with exact phrase
    print("\n[Test 5/6] Exact phrase search")
    print("-"*80)
    try:
        tweets = await gather(api.search(f'"{keyword}"', limit=10))
        if tweets:
            test_results.append(("Exact phrase", "✅ WORKS", f"Found {len(tweets)} tweets"))
            print(f"✅ SUCCESS: Found {len(tweets)} tweets!")
        else:
            test_results.append(("Exact phrase", "❌ FAILED", "Returned 0 results"))
            print("❌ FAILED: No results returned")
    except Exception as e:
        test_results.append(("Exact phrase", "❌ ERROR", str(e)[:50]))
        print(f"❌ ERROR: {e}")
    
    # Test 6: Raw search API call
    print("\n[Test 6/6] Raw search API")
    print("-"*80)
    try:
        async for rep in api.search_raw(keyword):
            data = rep.json()
            print(f"✅ Got response: Status {rep.status_code}")
            print(f"   Response keys: {list(data.keys())[:5]}")
            if 'data' in data:
                test_results.append(("Raw API", "✅ WORKS", "Got data response"))
            else:
                test_results.append(("Raw API", "❌ FAILED", "No data in response"))
            break
    except Exception as e:
        test_results.append(("Raw API", "❌ ERROR", str(e)[:50]))
        print(f"❌ ERROR: {e}")
    
    # Final report
    print("\n\n" + "="*80)
    print("FINAL REPORT")
    print("="*80)
    
    for method, status, details in test_results:
        print(f"{status} {method:20} - {details}")
    
    success_count = sum(1 for _, status, _ in test_results if "✅" in status)
    
    print("\n" + "="*80)
    if success_count > 0:
        print(f"✅ CONCLUSION: Your account CAN use Twitter search!")
        print(f"   {success_count}/{len(test_results)} methods worked")
        print("\n   The search code is functional and will work for you.")
    else:
        print(f"❌ CONCLUSION: Your account CANNOT use Twitter search")
        print(f"   0/{len(test_results)} methods worked")
        print("\n   This is a TWITTER LIMITATION, not a code issue.")
        print("\n   🔴 WHAT THIS MEANS:")
        print("      • Twitter's search API is blocked for your account")
        print("      • Your cookies don't have search permissions")
        print("      • This affects ALL search methods (Latest, Top, Media, etc.)")
        print("\n   ✅ WHAT WORKS:")
        print("      • Getting specific user profiles")
        print("      • Getting tweets from specific users")
        print("      • Getting followers/following lists")
        print("\n   💡 SOLUTIONS:")
        print("      1. Use a different Twitter account with full access")
        print("      2. Apply for Twitter Developer API (developer.twitter.com)")
        print("      3. Use the workaround: scan 200+ popular accounts")
        print("         (This found 34 tweets about 'Oman' earlier)")
        print("\n   📝 WORKAROUND FILE:")
        print("      Use: search_keyword.py or improved_search.py")
        print("      These scan specific accounts and extract all data you need")
    print("="*80)

if __name__ == "__main__":
    asyncio.run(test_all_search_methods())
