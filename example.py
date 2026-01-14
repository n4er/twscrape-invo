import asyncio
from twscrape import API, gather
from twscrape.logger import set_log_level

async def main():
    # Initialize the API
    api = API()  # This will create accounts.db in the current directory
    
    # Set log level to see what's happening
    set_log_level("INFO")
    
    print("=" * 50)
    print("Twitter Scraper Example")
    print("=" * 50)
    
    # Check if we have any accounts
    accounts = await api.pool.accounts_info()
    print(f"\nNumber of accounts: {len(accounts)}")
    
    if len(accounts) == 0:
        print("\n⚠️ No accounts added yet!")
        print("\nTo use twscrape, you need to add Twitter accounts.")
        print("\nYou can add accounts in two ways:")
        print("\n1. Using the CLI:")
        print("   twscrape add_accounts accounts.txt")
        print("\n2. Using Python code:")
        print("   await api.pool.add_account('username', 'password', 'email', 'email_password', cookies='...')")
        print("\nFor more information, see the README at:")
        print("c:\\Users\\nasse\\OneDrive\\Desktop\\Invospark\\TwScraper\\twscrape\\readme.md")
    else:
        print("\n✓ Accounts found! You can now use the API.")
        print("\nExample searches you can try:")
        print("  - tweets = await gather(api.search('python', limit=10))")
        print("  - user = await api.user_by_login('elonmusk')")
        print("  - tweets = await gather(api.user_tweets(user_id, limit=20))")

if __name__ == "__main__":
    asyncio.run(main())
