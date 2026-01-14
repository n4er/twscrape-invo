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

async def search_keyword_comprehensive(keyword, max_accounts=100, tweets_per_account=50):
    """
    Search for a keyword across many Twitter accounts and extract comprehensive data.
    Returns detailed information about each tweet and user.
    """
    api = API()
    set_log_level("WARNING")
    
    print("="*80)
    print(f"Comprehensive Twitter Search for: '{keyword}'")
    print("="*80)
    print(f"Strategy: Scanning tweets from popular/active accounts")
    print(f"Looking for tweets containing: '{keyword}'")
    print("="*80)
    
    # Popular accounts across different categories to maximize coverage
    accounts_to_check = [
        # News & Media
        "BBCWorld", "CNN", "Reuters", "AP", "AJEnglish", "BBCBreaking",
        "guardian", "nytimes", "washingtonpost", "Telegraph", "SkyNews",
        
        # Middle East News
        "AlArabiya_Eng", "ArabianBusiness", "GulfNews", "TheNationalNews",
        "MiddleEastEye", "AlMonitor",
        
        # Regional/Oman specific
        "OmanObserver", "TimesofOman", "Oman_biz", "OmanNews", 
        
        # International News
        "BBCNews", "abcnews", "NBCNews", "CBSNews", "FoxNews",
        "business", "WSJ", "Forbes", "Bloomberg", "FT",
        
        # Tech & Business
        "TechCrunch", "WIRED", "TheEconomist", "FinancialTimes",
        
        # Travel & Culture  
        "lonelyplanet", "NatGeo", "BBCTravel",
    ]
    
    results = []
    total_tweets_checked = 0
    accounts_checked = 0
    
    for username in accounts_to_check[:max_accounts]:
        try:
            print(f"\n[{accounts_checked + 1}/{len(accounts_to_check[:max_accounts])}] 📡 Checking @{username}...", end=" ")
            
            # Get user info
            user = await api.user_by_login(username)
            if not user:
                print("❌ Not found")
                continue
            
            # Get their tweets
            tweets = await gather(api.user_tweets(user.id, limit=tweets_per_account))
            total_tweets_checked += len(tweets)
            
            # Filter for keyword
            matching_tweets = [t for t in tweets if keyword.lower() in t.rawContent.lower()]
            
            if matching_tweets:
                print(f"✅ Found {len(matching_tweets)} matches!")
                
                # Extract detailed information
                for tweet in matching_tweets:
                    result = {
                        # Tweet Information
                        'tweet_id': tweet.id,
                        'tweet_url': f"https://twitter.com/{tweet.user.username}/status/{tweet.id}",
                        'tweet_text': tweet.rawContent,
                        'tweet_created_at': str(tweet.date),
                        'tweet_language': tweet.lang if hasattr(tweet, 'lang') else 'N/A',
                        
                        # Tweet Metrics
                        'like_count': tweet.likeCount,
                        'retweet_count': tweet.retweetCount,
                        'reply_count': tweet.replyCount,
                        'quote_count': tweet.quoteCount if hasattr(tweet, 'quoteCount') else 0,
                        'view_count': tweet.viewCount if hasattr(tweet, 'viewCount') else 0,
                        'bookmark_count': tweet.bookmarkCount if hasattr(tweet, 'bookmarkCount') else 0,
                        
                        # User Information
                        'user_id': tweet.user.id,
                        'username': tweet.user.username,
                        'user_display_name': tweet.user.displayname,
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
                        'found_in_account': username,
                        'scraped_at': datetime.now().isoformat(),
                    }
                    results.append(result)
            else:
                print(f"⚪ No matches in {len(tweets)} tweets")
            
            accounts_checked += 1
            
        except Exception as e:
            print(f"❌ Error: {str(e)[:50]}")
            continue
    
    print(f"\n\n{'='*80}")
    print(f"Search Complete!")
    print(f"{'='*80}")
    print(f"Accounts checked: {accounts_checked}")
    print(f"Total tweets scanned: {total_tweets_checked:,}")
    print(f"Tweets matching '{keyword}': {len(results)}")
    print(f"{'='*80}")
    
    return results

def save_to_csv(results, keyword):
    """Save results to CSV file"""
    if not results:
        print("\n⚠️ No results to save")
        return
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"twitter_search_{keyword.replace(' ', '_')}_{timestamp}.csv"
    
    # Get all possible field names from results
    fieldnames = list(results[0].keys())
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)
    
    print(f"\n✅ Results saved to: {filename}")
    print(f"📊 Total records: {len(results)}")
    return filename

def display_results(results, limit=5):
    """Display results in a formatted way"""
    if not results:
        print("\n⚠️ No results found")
        return
    
    print(f"\n\n{'='*80}")
    print(f"DETAILED RESULTS (Showing first {min(limit, len(results))} of {len(results)})")
    print(f"{'='*80}")
    
    for i, result in enumerate(results[:limit], 1):
        print(f"\n[{i}] Tweet ID: {result['tweet_id']}")
        print(f"{'─'*80}")
        print(f"👤 User: @{result['username']} ({result['user_display_name']})")
        print(f"   ID: {result['user_id']} | Followers: {result['user_followers_count']:,}")
        print(f"   Location: {result['user_location']}")
        print(f"   Verified: {result['user_verified']}")
        print(f"\n📝 Tweet:")
        print(f"   {result['tweet_text'][:200]}{'...' if len(result['tweet_text']) > 200 else ''}")
        print(f"\n📊 Engagement:")
        print(f"   ❤️ {result['like_count']:,} | 🔁 {result['retweet_count']:,} | 💬 {result['reply_count']:,}")
        print(f"\n🔗 URL: {result['tweet_url']}")
        print(f"📅 Posted: {result['tweet_created_at']}")
        print(f"{'─'*80}")

async def main():
    # Configuration
    keyword = "Oman"  # Change this to search for different keywords
    max_accounts = 50  # Number of accounts to check
    tweets_per_account = 50  # Number of tweets to check per account
    
    print(f"\n🔍 Starting search for: '{keyword}'")
    print(f"⚙️ Settings: {max_accounts} accounts, {tweets_per_account} tweets each")
    print(f"📈 Maximum tweets to scan: {max_accounts * tweets_per_account:,}\n")
    
    # Search
    results = await search_keyword_comprehensive(keyword, max_accounts, tweets_per_account)
    
    # Display results
    display_results(results, limit=10)
    
    # Save to CSV
    if results:
        save_to_csv(results, keyword)
        
        # Print summary statistics
        print(f"\n\n📈 STATISTICS:")
        print(f"{'─'*80}")
        print(f"Total tweets found: {len(results)}")
        print(f"Unique users: {len(set(r['user_id'] for r in results))}")
        print(f"Total engagement: {sum(r['like_count'] + r['retweet_count'] + r['reply_count'] for r in results):,}")
        print(f"Average likes per tweet: {sum(r['like_count'] for r in results) / len(results):.1f}")
        print(f"Verified users: {sum(1 for r in results if r['user_verified'])}")
        print(f"{'─'*80}")

if __name__ == "__main__":
    asyncio.run(main())
