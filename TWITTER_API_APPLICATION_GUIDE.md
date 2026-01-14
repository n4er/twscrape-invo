# Twitter Developer API Application Guide

## Step-by-Step Application Process

### Step 1: Create Twitter Developer Account
1. Go to: https://developer.twitter.com/
2. Click "Sign up" or "Apply for access"
3. Sign in with your Twitter account (@DemoScrap)

### Step 2: Choose API Access Level
You'll see options:
- **Free** (Recommended for you)
  - 500,000 tweets per month
  - 1 app environment
  - 25 tweet posts per day
  - Perfect for research/learning

- **Basic** ($100/month)
  - 10,000 tweets per month
  - 2 app environments
  
- **Pro** ($5,000/month)
  - For professional use

**Choose: FREE tier** - It's perfect for your needs!

### Step 3: Fill Out Application Form

**Primary reason for using Twitter API:**
Select: "Making a bot" or "Exploring the API"

**Describe in your own words what you are building:**
Example answer:
```
I am building a research tool to monitor and analyze tweets mentioning specific keywords
and locations (e.g., "Oman") for academic/business research purposes. The tool will:

1. Search for tweets containing specific keywords
2. Collect public tweet metadata (user info, timestamps, engagement metrics)
3. Export data to CSV for analysis
4. Monitor trends and public sentiment

This is for educational/research purposes and will respect Twitter's rate limits
and terms of service. No automated posting or spamming will occur.
```

**Will your app use Tweet, Retweet, Like, Follow, or Direct Message functionality?**
Answer: "Yes, I will use Tweet functionality to search and retrieve public tweets"

**Do you plan to analyze Tweets, Twitter users, or their content?**
Answer: "Yes - I will analyze tweet content, user engagement metrics, and trends"

**Will your product, service, or analysis make Twitter content or derived info available to a government entity?**
Answer: "No"

**Will your product communicate with Twitter's API from outside of the US?**
Answer according to your location

### Step 4: Review and Submit
1. Read Twitter Developer Agreement
2. Check the boxes to agree
3. Click "Submit Application"

### Step 5: Email Verification
1. Check your email (@smsnf.s.mb.t.d.ndny@gmail.com)
2. Click verification link
3. Wait for approval (usually within 24-48 hours)

### Step 6: Once Approved - Create App
1. Go to Developer Portal: https://developer.twitter.com/en/portal/dashboard
2. Click "Create App" or "Create Project"
3. Name your app: "Oman Tweet Analyzer" (or any name)
4. You'll receive:
   - **API Key** (Consumer Key)
   - **API Secret** (Consumer Secret)
   - **Bearer Token**

### Step 7: Generate Access Tokens
1. In your app settings
2. Go to "Keys and Tokens" tab
3. Click "Generate" under "Access Token and Secret"
4. Save these securely:
   - Access Token
   - Access Token Secret

---

## Important Notes

✅ **What to Say:**
- Educational/research purposes
- Analyzing public data
- Monitoring keywords/trends
- Exporting for analysis

❌ **What NOT to Say:**
- Scraping
- Mass data collection
- Selling data
- Automated posting without user consent

🔒 **Security:**
- Never share your API keys publicly
- Store them in environment variables
- Don't commit them to GitHub

⏱️ **Timeline:**
- Application review: 24-48 hours
- Sometimes instant approval
- Rarely takes up to 1 week

---

## After Approval - Use This Code

Once you get your API credentials, I've created ready-to-use scripts:
- `twitter_api_search.py` - General search with official API
- `twitter_api_advanced.py` - Advanced features

See those files for complete implementation.
