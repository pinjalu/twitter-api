
import tweepy
import pandas as pd

# Load from .env or paste securely
bearer_token = "AAAAAAAAAAAAAAAAAAAAAMzj4AEAAAAAAbzZEmKYulAtxqUpwAKG8D4QNxw%3DIDdE19C367kzErULgW0aaeEmhOP7ehU6eyd0dluLA6XzGj3XbE"

client = tweepy.Client(bearer_token=bearer_token)

# Query for last 7 days
query = "technology lang:en -is:retweet"

tweets = []
paginator = tweepy.Paginator(
    client.search_recent_tweets,
    query=query,
    tweet_fields=["id","text","created_at","author_id","lang"],
    max_results=10
)

for tweet in paginator.flatten(limit=1000):  # fetch up to 1000 tweets
    tweets.append([tweet.id, tweet.created_at, tweet.author_id, tweet.text])

df = pd.DataFrame(tweets, columns=["id","created_at","author_id","text"])
df.to_csv("latest_tweets.csv", index=False, encoding="utf-8")
print("✅ Saved to latest_tweets.csv")
