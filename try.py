import feedparser

feed = feedparser.parse("https://techcrunch.com/feed/")
for entry in feed.entries[:10]:
    print(entry.title, "-", entry.link)
