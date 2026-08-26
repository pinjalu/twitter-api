import ssl, certifi
ssl._create_default_https_context = lambda: ssl.create_default_context(cafile=certifi.where())

import snscrape.modules.twitter as sntwitter
import pandas as pd

query = "technology since:2025-09-09 until:2025-09-16"  # adjust dates
tweets = []

for i, tweet in enumerate(sntwitter.TwitterSearchScraper(query).get_items()):
    if i > 100:  # limit to 100 for testing
        break
    tweets.append([tweet.date, tweet.user.username, tweet.content])

df = pd.DataFrame(tweets, columns=["date", "user", "content"])
print(df.head())
