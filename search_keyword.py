import asyncio
import sys
import os

# Apply the patch BEFORE importing twscrape
sys.path.insert(0, os.path.dirname(__file__))
import patch_xclid

from twscrape import API, gather
from twscrape.logger import set_log_level

async def search_for_keyword(keyword, accounts_to_check, tweets_per_account=50):
    """Search for a keyword in tweets from specific accounts"""
    api = API()
    set_log_level("WARNING")
    
    print("="*70)
    print(f"Searching for tweets containing: '{keyword}'")
    print("="*70)
    
    all_matching_tweets = []
    
    for username in accounts_to_check:
        try:
            print(f"\n📡 Checking @{username}...")
            
            # Get user
            user = await api.user_by_login(username)
            if not user:
                print(f"  ✗ User not found")
                continue
            
            # Get their tweets
            tweets = await gather(api.user_tweets(user.id, limit=tweets_per_account))
            
            # Filter for keyword
            matching = [t for t in tweets if keyword.lower() in t.rawContent.lower()]
            
            if matching:
                print(f"  ✓ Found {len(matching)} tweets mentioning '{keyword}'")
                
                # Extract data from each matching tweet
                for tweet in matching:
                    tweet_data = {
                        'tweet_id': tweet.id,
                        'tweet_url': f"https://twitter.com/{tweet.user.username}/status/{tweet.id}",
                        'tweet_text': tweet.rawContent,
                        'created_at': str(tweet.date),
                        'language': tweet.lang if hasattr(tweet, 'lang') else 'N/A',
                        'like_count': tweet.likeCount,
                        'retweet_count': tweet.retweetCount,
                        'reply_count': tweet.replyCount,
                        'user_id': tweet.user.id,
                        'username': tweet.user.username,
                        'user_display_name': tweet.user.displayname,
                        'user_location': tweet.user.location if hasattr(tweet.user, 'location') else 'N/A',
                        'user_followers': tweet.user.followersCount,
                        'user_verified': tweet.user.verified if hasattr(tweet.user, 'verified') else False,
                        'keyword': keyword,
                    }
                    all_matching_tweets.append(tweet_data)
            else:
                print(f"  - No mentions of '{keyword}' in last {len(tweets)} tweets")
                
        except Exception as e:
            print(f"  ✗ Error: {e}")
    
    return all_matching_tweets

def save_to_csv(results, keyword):
    """Save results to CSV file"""
    if not results:
        return None
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"twitter_search_{keyword.replace(' ', '_')}_{timestamp}.csv"
    
    # Convert dict results to proper format
    csv_data = []
    for tweet_dict in results:
        csv_data.append(tweet_dict)
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        if csv_data:
            writer = csv.DictWriter(csvfile, fieldnames=csv_data[0].keys())
            writer.writeheader()
            writer.writerows(csv_data)
    
    print(f"\n✅ Results saved to: {filename}")
    return filename

async def main():
    # Expanded list of accounts for better coverage
    accounts_to_check = [
        # Middle East & Oman
        "OmanObserver", "TimesofOman", "Oman_biz", "GulfNews", "Khaleejtimes",
        "TheNationalNews", "ArabianBusiness", "ArabNews", "AlArabiya_Eng",
        # Major News
        "BBCWorld", "CNN", "Reuters", "AP", "AJEnglish", "nytimes",
        "guardian", "washingtonpost", "Telegraph", "FoxNews", "NBCNews",
        # Travel & Business
        "lonelyplanet", "NatGeo", "Bloomberg", "Forbes", "business",
    ]
    
    results = await search_for_keyword("Oman", accounts_to_check, tweets_per_account=50)
    
    if results:
        filename = save_to_csv(results, "Oman")
        print(f"\n\n✅ Search complete! Found {len(results)} tweets about Oman")
        print(f"📁 Data saved to: {filename}")
    else:
        print("\n\n⚠️ No tweets found")

if __name__ == "__main__":
    asyncio.run(main())
