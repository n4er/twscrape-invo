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
        print(f"\n📝 {result['tweet_text'][:200]}{'...' if len(result['tweet_text']) > 200 else ''}")
        print(f"\n📊 ❤️ {result['like_count']:,} | 🔁 {result['retweet_count']:,} | 💬 {result['reply_count']:,}")
        print(f"📅 {result['tweet_created_at']}")
        print(f"🔗 {result['tweet_url']}")

async def main():
    api = API()
    set_log_level("INFO")
    
    keyword = "Oman"  # Change to search for different keywords
    limit = 100
    
    print("="*80)
    print(f"GENERAL TWITTER SEARCH FOR: '{keyword}'")
    print("="*80)
    print("\nThis will search for tweets from ANY user (not specific accounts)")
    print("Using Twitter's Search API to find all public tweets mentioning the keyword\n")
    
    results = []
    
    # Try search API with different methods
    search_methods = [
        ("Latest tweets", {"product": "Latest"}),
        ("Top tweets", {"product": "Top"}),
        ("Media tweets", {"product": "Media"}),
        ("Default search", {}),
    ]
    
    for method_name, params in search_methods:
        print(f"\n🔍 Trying: {method_name}...")
        print(f"   Parameters: {params if params else 'Default'}")
        
        try:
            if params:
                tweets = await gather(api.search(keyword, limit=limit, kv=params))
            else:
                tweets = await gather(api.search(keyword, limit=limit))
            
            if tweets:
                print(f"   ✅ SUCCESS! Found {len(tweets)} tweets from various users!")
                
                for tweet in tweets:
                    result = extract_tweet_data(tweet, keyword, f"search_api_{method_name}")
                    results.append(result)
                
                break
            else:
                print(f"   ⚪ No results")
                
        except Exception as e:
            print(f"   ❌ Error: {str(e)[:100]}")
    
    if results:
        # Display and save results
        display_results(results, limit=15)
        filename = save_to_csv(results, keyword)
        
        # Statistics
        print(f"\n\n📈 SUMMARY:")
        print(f"{'='*80}")
        print(f"✅ Found tweets from {len(set(r['username'] for r in results))} different users")
        print(f"📊 Total tweets: {len(results)}")
        print(f"👥 Unique users: {len(set(r['user_id'] for r in results))}")
        print(f"❤️ Total likes: {sum(r['like_count'] for r in results):,}")
        print(f"🔁 Total retweets: {sum(r['retweet_count'] for r in results):,}")
        print(f"✅ Verified users: {sum(1 for r in results if r['user_verified'])}")
        print(f"\n📁 Data saved to: {filename}")
        print(f"{'='*80}")
        
    else:
        print("\n\n" + "="*80)
        print("❌ SEARCH FAILED - Twitter's Search API not accessible")
        print("="*80)
        print("\n🔍 What this means:")
        print("   The general Twitter search API (which finds tweets from ANY user)")
        print("   is not available with your current account credentials.")
        print("\n💡 Why this happens:")
        print("   1. Account is too new or has limited permissions")
        print("   2. Account needs email/phone verification")
        print("   3. Twitter restricts search API for certain accounts")
        print("   4. Rate limiting or temporary restrictions")
        print("\n✅ Solutions:")
        print("   1. Use a different Twitter account with full access")
        print("   2. Get verified Twitter API keys (developer.twitter.com)")
        print("   3. Use Twitter's web interface for search")
        print("   4. Try again later (restrictions may be temporary)")
        print("\n⚙️ What DOES work with your account:")
        print("   • Get user profiles by username")
        print("   • Get tweets from specific users")
        print("   • Get user followers/following")
        print("   • Get tweet details by tweet ID")
        print("\n📝 Current workaround:")
        print("   Run 'search_keyword.py' to scan popular accounts")
        print("   (finds tweets from ~50-100 known accounts, not general search)")
        print("="*80)

if __name__ == "__main__":
    asyncio.run(main())
