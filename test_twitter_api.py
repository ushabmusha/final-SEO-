import sys
import os
sys.path.insert(0, r'd:\My_things\Hackthon\try\backend\node-server\python-service')

from dotenv import load_dotenv
load_dotenv(r'd:\My_things\Hackthon\try\backend\node-server\python-service\.env')

import tweepy

# Get credentials
bearer_token = os.getenv('TWITTER_BEARER_TOKEN')
api_key = os.getenv('TWITTER_API_KEY')
api_secret = os.getenv('TWITTER_API_SECRET')
access_token = os.getenv('TWITTER_ACCESS_TOKEN')
access_token_secret = os.getenv('TWITTER_ACCESS_TOKEN_SECRET')

print("🔍 TESTING TWITTER CREDENTIALS\n")
print(f"Bearer Token: {bearer_token[:20] if bearer_token else 'MISSING'}...")
print(f"API Key: {api_key[:10] if api_key else 'MISSING'}...")
print(f"Access Token: {access_token[:10] if access_token else 'MISSING'}...\n")

try:
    # Initialize with ALL credentials for user context
    client = tweepy.Client(
        consumer_key=api_key,
        consumer_secret=api_secret,
        access_token=access_token,
        access_token_secret=access_token_secret,
        bearer_token=bearer_token
    )
    print("✅ Tweepy Client initialized with all credentials\n")
    
    # Test by getting authenticated user info
    print("Testing API authentication...")
    me = client.get_me()
    print(f"✅ Authenticated as: @{me.data.username}")
    print(f"   User ID: {me.data.id}\n")
    
    # Now test posting a simple tweet
    print("Testing tweet posting...")
    test_tweet = "🧪 Test tweet from automated system"
    response = client.create_tweet(text=test_tweet)
    
    if response.data:
        print(f"✅ Tweet posted successfully!")
        print(f"   Tweet ID: {response.data['id']}")
        print(f"   Text: {test_tweet}\n")
        print(f"🎉 Your credentials are working correctly!")
    else:
        print(f"❌ Tweet posting failed - no response data")
    
except Exception as e:
    print(f"❌ Error: {str(e)}\n")
    import traceback
    traceback.print_exc()