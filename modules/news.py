import feedparser
import os


def fetch_news():
    url = "https://news.google.com/rss"

    feed = feedparser.parse(url)

    os.makedirs("data", exist_ok=True)

    with open("data/news.txt", "w", encoding="utf-8") as file:

        file.write("TOP TRENDING NEWS\n\n")

        for i, article in enumerate(feed.entries[:10], start=1):

            file.write(f"{i}. {article.title}\n")
            file.write(f"Published : {article.published}\n")
            file.write(f"Link : {article.link}\n")
            file.write("-" * 70 + "\n")

    print("✅ News saved to data/news.txt")