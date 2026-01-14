import asyncio
import sys
import os
import csv
from datetime import datetime

# Apply the patch BEFORE importing twscrape
sys.path.insert(0, os.path.dirname(__file__))
import patch_xclid

from twscrape import API, gather
from twscrape.logger import set_log_level

async def general_search(keyword, limit=100):
    """
    Search for keyword using Twitter's general search API.
    Falls back to scanning popular accounts if search API doesn't work.
    """
    api = API()
    set_log_level("WARNING")
    
    print("="*80)
    print(f"General Twitter Search for: '{keyword}'")
    print("="*80)
    
    results = []
    
    # Method 1: Try direct search API
    print(f"\n[Method 1] Trying Twitter Search API...")
    try:
        tweets = await gather(api.search(keyword, limit=limit))
        
        if tweets:
            print(f"✅ Found {len(tweets)} tweets using Search API!")
            
            for tweet in tweets:
                result = extract_tweet_data(tweet, keyword, "search_api")
                results.append(result)
            
            return results
        else:
            print("⚠️ Search API returned no results")
    except Exception as e:
        print(f"❌ Search API failed: {str(e)[:100]}")
    
    # Method 2: Try search with different parameters
    print(f"\n[Method 2] Trying search with 'Latest' filter...")
    try:
        tweets = await gather(api.search(keyword, limit=limit, kv={"product": "Latest"}))
        
        if tweets:
            print(f"✅ Found {len(tweets)} tweets!")
            
            for tweet in tweets:
                result = extract_tweet_data(tweet, keyword, "search_latest")
                results.append(result)
            
            return results
        else:
            print("⚠️ No results with Latest filter")
    except Exception as e:
        print(f"❌ Failed: {str(e)[:100]}")
    
    # Method 3: Fallback - Scan diverse accounts to simulate general search
    print(f"\n[Method 3] Using fallback: Scanning diverse accounts...")
    print("Note: Twitter's search API isn't working with this account.")
    print("Scanning 200+ popular accounts across all categories to find mentions...")
    
    return await scan_diverse_accounts(keyword, limit)

async def scan_diverse_accounts(keyword, max_results=100):
    """
    Scan a wide variety of accounts to simulate general search.
    This is a workaround when the search API doesn't work.
    """
    api = API()
    
    # Very diverse list of accounts to maximize coverage
    popular_accounts = [
        # Major News (Global)
        "CNN", "BBCWorld", "Reuters", "AP", "nytimes", "guardian", "washingtonpost",
        "FoxNews", "NBCNews", "CBSNews", "ABC", "BBCBreaking", "SkyNews", "Telegraph",
        
        # Middle East & Regional
        "AlArabiya_Eng", "AJEnglish", "MiddleEastEye", "TheNationalNews", "ArabianBusiness",
        "AlMonitor", "MEMRIReports",
        
        # Oman/Gulf Specific  
        "OmanObserver", "TimesofOman", "Oman_biz", "GulfNews", "Khaleejtimes",
        "ArabNews", "Saudi_Gazette",
        
        # Business & Finance
        "business", "Bloomberg", "Forbes", "WSJ", "FT", "TheEconomist",
        "CNBC", "MarketWatch", "FinancialReview",
        
        # Tech
        "TechCrunch", "WIRED", "verge", "engadget", "mashable", "Gizmodo",
        "techmeme", "TheNextWeb",
        
        # Travel & Tourism
        "lonelyplanet", "NatGeo", "BBCTravel", "CNTraveler", "TravelLeisure",
        "afar", "TripAdvisor",
        
        # Sports
        "ESPN", "SportsCenter", "SkySports", "BBCSport", "FOXSports",
        
        # Entertainment
        "Variety", "THR", "Deadline", "RollingStone",
        
        # Science & Nature
        "NASA", "NatGeo", "newscientist", "sciencemagazine", "nature",
        
        # Politics & Government
        "politico", "TheHill", "axios", "POLITICOEurope",
        
        # Regional Asia/Africa
        "BBCAfrica", "BBCArabic", "AFPArabic",
        
        # Popular Personalities (high engagement)
        "BarackObama", "BillGates", "elonmusk", "Cristiano", "jtimberlake",
        
        # Think Tanks & Research
        "CFR_org", "ChathamHouse", "BrookingsInst", "pewresearch",
        
        # Additional diverse voices
        "TIME", "Newsweek", "USAToday", "latimes", "BostonGlobe",
        "Independent", "DailyMailUK", "thetimes", "spectator",
    ]
    
    results = []
    accounts_checked = 0
    tweets_scanned = 0
    
    print(f"\n🔎 Scanning {len(popular_accounts)} diverse accounts...")
    print(f"Looking for tweets containing: '{keyword}'")
    print(f"Target: {max_results} matching tweets\n")
    
    for username in popular_accounts:
        if len(results) >= max_results:
            print(f"\n✅ Reached target of {max_results} results!")
            break
        
        try:
            user = await api.user_by_login(username)
            if not user:
                continue
            
            tweets = await gather(api.user_tweets(user.id, limit=50))
            tweets_scanned += len(tweets)
            
            matching = [t for t in tweets if keyword.lower() in t.rawContent.lower()]
            
            if matching:
                print(f"✅ @{username:20} - Found {len(matching)} matches")
                
                for tweet in matching:
                    if len(results) >= max_results:
                        break
                    result = extract_tweet_data(tweet, keyword, f"account_scan:{username}")
                    results.append(result)
            
            accounts_checked += 1
            
            if accounts_checked % 10 == 0:
                print(f"   Progress: {accounts_checked} accounts, {tweets_scanned:,} tweets scanned, {len(results)} matches found")
            
        except Exception as e:
            continue
    
    print(f"\n📊 Scan complete:")
    print(f"   Accounts checked: {accounts_checked}")
    print(f"   Tweets scanned: {tweets_scanned:,}")
    print(f"   Matches found: {len(results)}")
    
    return results

def extract_tweet_data(tweet, keyword, source):
    """Extract comprehensive data from a tweet"""
    return {
        # Tweet Information
        'tweet_id': tweet.id,
        'tweet_url': f"https://twitter.com/{tweet.user.username}/status/{tweet.id}",
        'tweet_text': tweet.rawContent,
        'tweet_created_at': str(tweet.date),
        'tweet_language': tweet.lang if hasattr(tweet, 'lang') else 'N/A',
        
        # Tweet Metrics
        'like_count': tweet.likeCount if hasattr(tweet, 'likeCount') else 0,
        'retweet_count': tweet.retweetCount if hasattr(tweet, 'retweetCount') else 0,
        'reply_count': tweet.replyCount if hasattr(tweet, 'replyCount') else 0,
        'quote_count': tweet.quoteCount if hasattr(tweet, 'quoteCount') else 0,
        'view_count': tweet.viewCount if hasattr(tweet, 'viewCount') else 0,
        'bookmark_count': tweet.bookmarkCount if hasattr(tweet, 'bookmarkCount') else 0,
        
        # User Information
        'user_id': tweet.user.id,
        'username': tweet.user.username,
        'user_display_name': tweet.user.displayname if hasattr(tweet.user, 'displayname') else '',
        'user_description': tweet.user.rawDescription if hasattr(tweet.user, 'rawDescription') else '',
        'user_location': tweet.user.location if hasattr(tweet.user, 'location') else 'N/A',
        'user_url': tweet.user.url if hasattr(tweet.user, 'url') else '',
        
        # User Metrics
        'user_followers_count': tweet.user.followersCount if hasattr(tweet.user, 'followersCount') else 0,
        'user_following_count': tweet.user.friendsCount if hasattr(tweet.user, 'friendsCount') else 0,
        'user_tweet_count': tweet.user.statusesCount if hasattr(tweet.user, 'statusesCount') else 0,
        'user_verified': tweet.user.verified if hasattr(tweet.user, 'verified') else False,
        'user_created_at': str(tweet.user.created) if hasattr(tweet.user, 'created') else 'N/A',
        
        # Additional Info
        'is_retweet': hasattr(tweet, 'retweetedTweet') and tweet.retweetedTweet is not None,
        'is_quote': hasattr(tweet, 'quotedTweet') and tweet.quotedTweet is not None,
        'is_reply': tweet.inReplyToTweetId is not None if hasattr(tweet, 'inReplyToTweetId') else False,
        'has_media': len(tweet.media) > 0 if hasattr(tweet, 'media') and tweet.media else False,
        'hashtags': ', '.join([tag.text for tag in tweet.hashtags]) if hasattr(tweet, 'hashtags') and tweet.hashtags else '',
        'mentions': ', '.join([m.username for m in tweet.mentionedUsers]) if hasattr(tweet, 'mentionedUsers') and tweet.mentionedUsers else '',
        
        # Search metadata
        'keyword_searched': keyword,
        'search_method': source,
        'scraped_at': datetime.now().isoformat(),
    }

def save_to_csv(results, keyword):
    """Save results to CSV file"""
    if not results:
        print("\n⚠️ No results to save")
        return None
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"twitter_search_{keyword.replace(' ', '_')}_{timestamp}.csv"
    
    fieldnames = list(results[0].keys())
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)
    
    print(f"\n✅ Results saved to: {filename}")
    return filename

def display_results(results, limit=10):
    """Display results in a formatted way"""
    if not results:
        print("\n⚠️ No results found")
        return
    
    print(f"\n\n{'='*80}")
    print(f"RESULTS (Showing {min(limit, len(results))} of {len(results)} total)")
    print(f"{'='*80}")
    
    for i, result in enumerate(results[:limit], 1):
        print(f"\n[{i}] Tweet #{result['tweet_id']}")
        print(f"{'─'*80}")
        print(f"👤 @{result['username']} ({result['user_display_name']})")
        print(f"   User ID: {result['user_id']}")
        print(f"   Followers: {result['user_followers_count']:,} | Verified: {result['user_verified']}")
        print(f"   Location: {result['user_location']}")
        print(f"\n📝 Tweet: {result['tweet_text'][:200]}{'...' if len(result['tweet_text']) > 200 else ''}")
        print(f"\n📊 Engagement: ❤️ {result['like_count']:,} | 🔁 {result['retweet_count']:,} | 💬 {result['reply_count']:,}")
        print(f"📅 Posted: {result['tweet_created_at']}")
        print(f"🔗 {result['tweet_url']}")

async def main():
    # Configuration
    keyword = "Oman"  # Change to search for different keywords
    limit = 100  # Number of results to find
    
    print(f"\n🚀 Starting general search for: '{keyword}'")
    print(f"📊 Target: {limit} matching tweets\n")
    
    # Perform search
    results = await general_search(keyword, limit)
    
    # Display results
    display_results(results, limit=10)
    
    # Save to CSV
    if results:
        filename = save_to_csv(results, keyword)
        
        # Statistics
        print(f"\n\n📈 SUMMARY STATISTICS:")
        print(f"{'='*80}")
        print(f"Total tweets found: {len(results)}")
        print(f"Unique users: {len(set(r['user_id'] for r in results))}")
        print(f"Total likes: {sum(r['like_count'] for r in results):,}")
        print(f"Total retweets: {sum(r['retweet_count'] for r in results):,}")
        print(f"Average engagement: {(sum(r['like_count'] + r['retweet_count'] for r in results) / len(results)):.1f}")
        print(f"Verified users: {sum(1 for r in results if r['user_verified'])}")
        print(f"Tweets with media: {sum(1 for r in results if r['has_media'])}")
        print(f"\n📁 Data saved to: {filename}")
        print(f"{'='*80}")
    else:
        print("\n❌ No tweets found matching the keyword")

if __name__ == "__main__":
    asyncio.run(main())
