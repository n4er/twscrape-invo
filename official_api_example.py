"""
To use official Twitter API with proper credentials, install tweepy:

pip install tweepy

Then use this code:
"""

import tweepy
import csv
from datetime import datetime

# Your Twitter API credentials
API_KEY = "your_api_key_here"
API_SECRET = "your_api_secret_here"
ACCESS_TOKEN = "your_access_token_here"
ACCESS_TOKEN_SECRET = "your_access_token_secret_here"

# Or if you have Bearer Token (v2 API)
BEARER_TOKEN = "your_bearer_token_here"

def search_twitter_official(keyword, max_results=100):
    """Search Twitter using official API"""
    
    # For API v2 (recommended)
    client = tweepy.Client(bearer_token=BEARER_TOKEN)
    
    # Search for tweets
    tweets = client.search_recent_tweets(
        query=keyword,
        max_results=max_results,
        tweet_fields=['created_at', 'public_metrics', 'lang', 'geo'],
        user_fields=['username', 'name', 'location', 'verified', 'description', 'public_metrics'],
        expansions=['author_id']
    )
    
    results = []
    users = {user.id: user for user in tweets.includes.get('users', [])}
    
    for tweet in tweets.data:
        user = users.get(tweet.author_id)
        
        result = {
            'tweet_id': tweet.id,
            'tweet_text': tweet.text,
            'created_at': tweet.created_at,
            'language': tweet.lang,
            'like_count': tweet.public_metrics['like_count'],
            'retweet_count': tweet.public_metrics['retweet_count'],
            'reply_count': tweet.public_metrics['reply_count'],
            'quote_count': tweet.public_metrics['quote_count'],
            
            'user_id': user.id,
            'username': user.username,
            'user_name': user.name,
            'user_location': user.location if hasattr(user, 'location') else '',
            'user_description': user.description,
            'user_verified': user.verified,
            'user_followers': user.public_metrics['followers_count'],
            'user_following': user.public_metrics['following_count'],
        }
        results.append(result)
    
    return results

# Usage
if __name__ == "__main__":
    results = search_twitter_official("Oman", max_results=100)
    print(f"Found {len(results)} tweets")
    
    # Save to CSV
    if results:
        with open('twitter_official_search.csv', 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=results[0].keys())
            writer.writeheader()
            writer.writerows(results)
