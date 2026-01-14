import asyncio
import sys
import os
import csv
from datetime import datetime

sys.path.insert(0, os.path.dirname(__file__))
import patch_xclid

from twscrape import API, gather
from twscrape.logger import set_log_level

# Massive list of diverse accounts to maximize keyword discovery
DIVERSE_ACCOUNTS = [
    # == MIDDLE EAST & GULF REGION ==
    "OmanObserver", "TimesofOman", "Oman_biz", "OmanAirport", "omantel", "OmanAir",
    "GulfNews", "Khaleejtimes", "TheNationalNews", "ArabianBusiness", "ArabNews",
    "AlArabiya_Eng", "AJEnglish", "MiddleEastEye", "AlMonitor", "MEMRIReports",
    "Saudi_Gazette", "UAEembassyUS", "QatarTribune", "BahrainNewsAgency",
    
    # == MAJOR WORLD NEWS ==
    "CNN", "BBCWorld", "BBCBreaking", "Reuters", "AP", "AFP", 
    "nytimes", "guardian", "washingtonpost", "WSJ", "FT",
    "Telegraph", "Independent", "DailyMailUK", "thetimes", "SkyNews",
    "NBCNews", "CBSNews", "ABC", "FoxNews", "MSNBC",
    "AlJazeera", "RT_com", "FRANCE24", "DW", "CCTV",
    
    # == BUSINESS & ECONOMICS ==
    "business", "Bloomberg", "Forbes", "FT", "TheEconomist",
    "CNBC", "MarketWatch", "WSJmarkets", "FinancialReview", "Reuters_Biz",
    "BusinessInsider", "FastCompany", "Inc", "entrepreneur",
    
    # == TRAVEL & TOURISM ==
    "lonelyplanet", "NatGeo", "BBCTravel", "CNTraveler", "TravelLeisure",
    "afar", "TripAdvisor", "Expedia", "Booking", "lonelyplanet",
    "TravelChannel", "fodorstravel", "RoughGuides",
    
    # == INTERNATIONAL ORGANIZATIONS ==
    "UN", "UNICEF", "WHO", "UNESCO", "UNFAO", "WorldBank", "IMFNews",
    "wto", "ILO", "UNHCR", "WFP", "UNDP",
    
    # == TECH & INNOVATION ==
    "TechCrunch", "WIRED", "verge", "engadget", "mashable", "Gizmodo",
    "techmeme", "TheNextWeb", "VentureBeat", "Recode",
    
    # == ENERGY & ENVIRONMENT ==
    "IEA", "OPEC_FUND", "Reuters_Energy", "EnergyIntel", "OilPrice",
    "RenewableEnergy", "CleanTechnica", "GreenBiz",
    
    # == SPORTS ==
    "ESPN", "SportsCenter", "SkySports", "BBCSport", "FOXSports",
    "FIFAcom", "Olympics", "UFC", "Formula1",
    
    # == CULTURE & LIFESTYLE ==
    "Variety", "THR", "Deadline", "RollingStone", "Billboard",
    "TIME", "Newsweek", "VanityFair", "GQ", "Vogue",
    
    # == SCIENCE & EDUCATION ==
    "NASA", "NatGeo", "newscientist", "sciencemagazine", "nature",
    "Space_Station", "SpaceX", "MIT", "Harvard", "Stanford",
    
    # == POLITICS & GOVERNMENT ==
    "politico", "TheHill", "axios", "POLITICOEurope", "WhiteHouse",
    "StateDept", "UNHumanRights", "EUCouncil", "NATO",
    
    # == AVIATION ==
    "flightradar24", "airlivenet", "AviationWeek", "FlightGlobal",
    "Boeing", "Airbus", "IATA", "ICAONews",
    
    # == SHIPPING & MARITIME ==
    "lloydslist", "MarineTraffic", "Maersk", "IMOorganisation",
    
    # == ASIA-PACIFIC ==
    "BBCAsia", "straits_times", "SCMPNews", "JapanTimes", "TheKoreaHerald",
    "BangkokPostNews", "ChannelNewsAsia", "timesofindia", "dawn_com",
    
    # == AFRICA ==
    "BBCAfrica", "AfricaNews", "News24", "Daily_Nation", "TheStarKenya",
    
    # == EUROPE ==
    "euronews", "FRANCE24", "DW", "elpais_english", "TheLocalEurope",
    
    # == LATIN AMERICA ==
    "LatAmHerald", "BuenosAiresHrld", "MexicoDaily",
    
    # == RELIGIOUS & CULTURAL ==
    "VaticanNews", "IslamicReliefUK", "ISESCO", "AKDNNews",
    
    # == HUMANITARIAN ==
    "RedCross", "MSF", "Oxfam", "SavetheChildren", "CareIntl",
    
    # == FINANCE & CRYPTO ==
    "CoinDesk", "Cointelegraph", "Bitcoin", "ethereum",
    
    # == FOOD & DINING ==
    "Eater", "BonAppetit", "foodandwine", "Michelin_Guide",
    
    # == FASHION ==
    "voguemagazine", "harpersbazaarus", "ELLE", "wwd",
    
    # == GAMING ==
    "IGN", "Polygon", "Kotaku", "GameSpot",
    
    # == AUTOMOTIVE ==
    "Motor_Trend", "Autoweek", "RoadandTrack", "caranddriver",
    
    # == REAL ESTATE ==
    "Inman", "RealTrends", "HousingWire",
    
    # == RETAIL ==
    "RetailDive", "ChainStoreAge", "NRFnews",
    
    # == HEALTHCARE ==
    "NEJM", "TheLancet", "WHO", "CDCgov", "NIH",
    
    # == REGIONAL US NEWS ==
    "latimes", "BostonGlobe", "sfchronicle", "dallasnews", "HoustonChron",
    "azcentral", "USATODAY", "ChicagoTribune", "MiamiHerald",
    
    # == POPULAR PERSONALITIES (high engagement) ==
    "BarackObama", "BillGates", "elonmusk", "Cristiano", "KingJames",
    "TheRock", "justinbieber", "taylorswift13", "jtimberlake",
    
    # == INFLUENCERS & BLOGGERS ==
    "garyvee", "neilpatel", "randfish", "mattcutts", "dannysullivan",
    
    # == PHOTOGRAPHY & VISUAL ==
    "NatGeoPhotos", "magnum_photos", "Instagram", "500px",
    
    # == WEATHER & CLIMATE ==
    "weatherchannel", "NWS", "WMO", "NOAA",
    
    # == ADDITIONAL POPULAR ==
    "9GAG", "BuzzFeed", "HuffPost", "Slate", "Vox", "VICE",
    "theatlantic", "NewYorker", "Smithsonian", "NPR", "PBS",
]

def extract_tweet_data(tweet, keyword):
    """Extract all data from tweet"""
    return {
        'tweet_id': tweet.id,
        'tweet_url': f"https://twitter.com/{tweet.user.username}/status/{tweet.id}",
        'tweet_text': tweet.rawContent,
        'tweet_created_at': str(tweet.date),
        'tweet_language': tweet.lang if hasattr(tweet, 'lang') else 'N/A',
        'like_count': tweet.likeCount if hasattr(tweet, 'likeCount') else 0,
        'retweet_count': tweet.retweetCount if hasattr(tweet, 'retweetCount') else 0,
        'reply_count': tweet.replyCount if hasattr(tweet, 'replyCount') else 0,
        'quote_count': tweet.quoteCount if hasattr(tweet, 'quoteCount') else 0,
        'view_count': tweet.viewCount if hasattr(tweet, 'viewCount') else 0,
        'user_id': tweet.user.id,
        'username': tweet.user.username,
        'user_display_name': tweet.user.displayname if hasattr(tweet.user, 'displayname') else '',
        'user_description': tweet.user.rawDescription if hasattr(tweet.user, 'rawDescription') else '',
        'user_location': tweet.user.location if hasattr(tweet.user, 'location') else 'N/A',
        'user_followers_count': tweet.user.followersCount if hasattr(tweet.user, 'followersCount') else 0,
        'user_following_count': tweet.user.friendsCount if hasattr(tweet.user, 'friendsCount') else 0,
        'user_verified': tweet.user.verified if hasattr(tweet.user, 'verified') else False,
        'hashtags': ', '.join([tag.text for tag in tweet.hashtags]) if hasattr(tweet, 'hashtags') and tweet.hashtags else '',
        'keyword_searched': keyword,
        'scraped_at': datetime.now().isoformat(),
    }

async def improved_search(keyword, target=200, tweets_per_account=100):
    """Improved search scanning 200+ diverse accounts"""
    api = API()
    set_log_level("WARNING")
    
    print("="*80)
    print(f"IMPROVED TWITTER SEARCH: '{keyword}'")
    print("="*80)
    print(f"Strategy: Scanning {len(DIVERSE_ACCOUNTS)} diverse accounts globally")
    print(f"Coverage: News, Business, Travel, Sports, Tech, Regional, Influencers")
    print(f"Target: {target} matching tweets")
    print("="*80)
    
    results = []
    checked = 0
    scanned = 0
    errors = 0
    
    for username in DIVERSE_ACCOUNTS:
        if len(results) >= target:
            break
        
        try:
            user = await api.user_by_login(username)
            if not user:
                continue
            
            tweets = await gather(api.user_tweets(user.id, limit=tweets_per_account))
            scanned += len(tweets)
            
            matching = [t for t in tweets if keyword.lower() in t.rawContent.lower()]
            
            if matching:
                print(f"✅ @{username:25} {len(matching):3} matches  (scanned {len(tweets):3} tweets)")
                for tweet in matching[:target - len(results)]:
                    results.append(extract_tweet_data(tweet, keyword))
            
            checked += 1
            
            if checked % 20 == 0:
                print(f"\n📊 Progress: {checked} accounts | {scanned:,} tweets | {len(results)} matches | {errors} errors\n")
            
        except KeyboardInterrupt:
            print("\n\n⚠️ Search interrupted by user")
            break
        except Exception as e:
            errors += 1
            continue
    
    print(f"\n\n{'='*80}")
    print(f"SEARCH COMPLETE")
    print(f"{'='*80}")
    print(f"Accounts checked: {checked}/{len(DIVERSE_ACCOUNTS)}")
    print(f"Tweets scanned: {scanned:,}")
    print(f"Matches found: {len(results)}")
    print(f"Errors: {errors}")
    print(f"{'='*80}")
    
    return results

def save_results(results, keyword):
    """Save to CSV"""
    if not results:
        return None
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"twitter_{keyword.replace(' ', '_')}_{timestamp}.csv"
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)
    
    return filename

async def main():
    keyword = "Oman"  # CHANGE THIS to search for different keywords
    target_results = 200  # How many matching tweets to find
    tweets_per_account = 100  # How many tweets to check per account
    
    print(f"\n🔍 Searching for: '{keyword}'")
    print(f"🎯 Target: {target_results} tweets\n")
    
    results = await improved_search(keyword, target_results, tweets_per_account)
    
    if results:
        filename = save_results(results, keyword)
        
        print(f"\n\n📊 SUMMARY:")
        print(f"{'='*80}")
        print(f"✅ Found {len(results)} tweets from {len(set(r['username'] for r in results))} users")
        print(f"💬 Total engagement: {sum(r['like_count'] + r['retweet_count'] for r in results):,}")
        print(f"✔️ Verified users: {sum(1 for r in results if r['user_verified'])}")
        print(f"📁 Saved to: {filename}")
        print(f"\nTop 5 most engaged tweets:")
        sorted_results = sorted(results, key=lambda x: x['like_count'] + x['retweet_count'], reverse=True)
        for i, r in enumerate(sorted_results[:5], 1):
            print(f"  {i}. @{r['username']}: {r['tweet_text'][:60]}...")
            print(f"     ❤️ {r['like_count']:,} 🔁 {r['retweet_count']:,}")
        print(f"{'='*80}")
    else:
        print("\n❌ No results found")

if __name__ == "__main__":
    asyncio.run(main())
