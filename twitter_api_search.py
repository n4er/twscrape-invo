"""
Twitter Official API - General Search
Ready to use once you get Twitter Developer API credentials

Installation:
    pip install tweepy

After getting approved:
    1. Replace YOUR_BEARER_TOKEN with your actual token
    2. Run this script
    3. It will search ALL of Twitter (not just specific accounts)
"""

import tweepy
import csv
from datetime import datetime
import os

# =============================================================================
# CONFIGURATION - Replace with your credentials after approval
# =============================================================================

BEARER_TOKEN = "YOUR_BEARER_TOKEN_HERE"  # Get this from developer.twitter.com

# Alternative: Load from environment variable (more secure)
# BEARER_TOKEN = os.getenv("TWITTER_BEARER_TOKEN")

# =============================================================================

def search_twitter(keyword, max_results=100):
    """
    Search Twitter for ANY tweet containing the keyword (from ANY user).
    This is TRUE general search across all of Twitter.
    """
    
    print("="*80)
    print(f"Twitter Official API - General Search")
    print("="*80)
    print(f"Keyword: '{keyword}'")
    print(f"Max results: {max_results}")
    print("="*80)
    
    # Initialize Twitter API client
    client = tweepy.Client(bearer_token=BEARER_TOKEN)
    
    # Search for recent tweets (last 7 days)
    print(f"\n🔍 Searching Twitter for tweets mentioning '{keyword}'...")
    
    try:
        response = client.search_recent_tweets(
            query=keyword,
            max_results=min(max_results, 100),  # Max 100 per request with free tier
            tweet_fields=['created_at', 'public_metrics', 'lang', 'geo', 'source'],
            user_fields=['username', 'name', 'location', 'verified', 'description', 
                        'public_metrics', 'created_at', 'profile_image_url'],
            expansions=['author_id', 'geo.place_id'],
            place_fields=['full_name', 'country', 'country_code', 'geo']
        )
        
        if not response.data:
            print("❌ No tweets found")
            return []
        
        print(f"✅ Found {len(response.data)} tweets!\n")
        
        # Create user lookup dictionary
        users = {}
        if response.includes and 'users' in response.includes:
            users = {user.id: user for user in response.includes['users']}
        
        # Create place lookup dictionary
        places = {}
        if response.includes and 'places' in response.includes:
            places = {place.id: place for place in response.includes['places']}
        
        # Extract data from each tweet
        results = []
        for tweet in response.data:
            user = users.get(tweet.author_id)
            place = None
            if hasattr(tweet, 'geo') and tweet.geo and 'place_id' in tweet.geo:
                place = places.get(tweet.geo['place_id'])
            
            result = {
                # Tweet Information
                'tweet_id': tweet.id,
                'tweet_url': f"https://twitter.com/i/web/status/{tweet.id}",
                'tweet_text': tweet.text,
                'created_at': str(tweet.created_at),
                'language': tweet.lang,
                'source': tweet.source if hasattr(tweet, 'source') else 'N/A',
                
                # Tweet Metrics
                'like_count': tweet.public_metrics['like_count'],
                'retweet_count': tweet.public_metrics['retweet_count'],
                'reply_count': tweet.public_metrics['reply_count'],
                'quote_count': tweet.public_metrics['quote_count'],
                'impression_count': tweet.public_metrics.get('impression_count', 0),
                
                # User Information
                'user_id': user.id if user else 'N/A',
                'username': user.username if user else 'N/A',
                'user_name': user.name if user else 'N/A',
                'user_location': user.location if user and hasattr(user, 'location') else 'N/A',
                'user_description': user.description if user else 'N/A',
                'user_verified': user.verified if user else False,
                'user_created_at': str(user.created_at) if user else 'N/A',
                'user_profile_image': user.profile_image_url if user and hasattr(user, 'profile_image_url') else 'N/A',
                
                # User Metrics
                'user_followers_count': user.public_metrics['followers_count'] if user else 0,
                'user_following_count': user.public_metrics['following_count'] if user else 0,
                'user_tweet_count': user.public_metrics['tweet_count'] if user else 0,
                'user_listed_count': user.public_metrics.get('listed_count', 0) if user else 0,
                
                # Location Information
                'geo_place': place.full_name if place else 'N/A',
                'geo_country': place.country if place and hasattr(place, 'country') else 'N/A',
                'geo_country_code': place.country_code if place and hasattr(place, 'country_code') else 'N/A',
                
                # Metadata
                'keyword_searched': keyword,
                'scraped_at': datetime.now().isoformat(),
            }
            results.append(result)
        
        return results
        
    except tweepy.errors.TweepyException as e:
        print(f"❌ Twitter API Error: {e}")
        return []
    except Exception as e:
        print(f"❌ Error: {e}")
        return []

def save_to_csv(results, keyword):
    """Save results to CSV file"""
    if not results:
        print("⚠️ No results to save")
        return None
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"twitter_official_{keyword.replace(' ', '_')}_{timestamp}.csv"
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)
    
    print(f"\n✅ Results saved to: {filename}")
    return filename

def display_results(results, limit=10):
    """Display results"""
    if not results:
        return
    
    print(f"\n{'='*80}")
    print(f"RESULTS (Showing {min(limit, len(results))} of {len(results)})")
    print(f"{'='*80}")
    
    for i, r in enumerate(results[:limit], 1):
        print(f"\n[{i}] @{r['username']} - {r['user_name']}")
        print(f"    {r['tweet_text'][:150]}...")
        print(f"    ❤️ {r['like_count']:,} | 🔁 {r['retweet_count']:,} | 💬 {r['reply_count']:,}")
        print(f"    📍 {r['user_location']}")
        print(f"    🔗 {r['tweet_url']}")

def main():
    # Check if Bearer Token is set
    if BEARER_TOKEN == "YOUR_BEARER_TOKEN_HERE":
        print("\n" + "="*80)
        print("⚠️  BEARER TOKEN NOT SET")
        print("="*80)
        print("\nYou need to:")
        print("1. Apply for Twitter Developer API (see TWITTER_API_APPLICATION_GUIDE.md)")
        print("2. Get your Bearer Token from developer.twitter.com")
        print("3. Replace 'YOUR_BEARER_TOKEN_HERE' in this file with your actual token")
        print("\nOr set environment variable:")
        print("   export TWITTER_BEARER_TOKEN='your_token_here'  # Linux/Mac")
        print("   $env:TWITTER_BEARER_TOKEN='your_token_here'    # Windows PowerShell")
        print("="*80)
        return
    
    # Configuration
    keyword = "Oman"  # Change this to search for different keywords
    max_results = 100  # Max 100 with free tier
    
    # Search
    results = search_twitter(keyword, max_results)
    
    if results:
        # Display
        display_results(results, limit=10)
        
        # Save
        filename = save_to_csv(results, keyword)
        
        # Statistics
        print(f"\n{'='*80}")
        print("SUMMARY")
        print(f"{'='*80}")
        print(f"Total tweets: {len(results)}")
        print(f"Unique users: {len(set(r['username'] for r in results))}")
        print(f"Verified users: {sum(1 for r in results if r['user_verified'])}")
        print(f"Total likes: {sum(r['like_count'] for r in results):,}")
        print(f"Total retweets: {sum(r['retweet_count'] for r in results):,}")
        print(f"Languages: {', '.join(set(r['language'] for r in results))}")
        print(f"{'='*80}")
        
        print(f"\n✅ SUCCESS! Found tweets from {len(set(r['username'] for r in results))} different users")
        print(f"📁 Data saved to: {filename}")

if __name__ == "__main__":
    main()
