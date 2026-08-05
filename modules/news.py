import json
import os

import feedparser

from config import NEWS_JSON, NEWS_LIMIT


def fetch_news():

    print("\n🔍 Fetching AI Technology News...\n")


    # AI / Technology focused Google News RSS
    url = (
        "https://news.google.com/rss/search?"
        "q=AI+OR+Artificial+Intelligence+OR+Technology"
        "&hl=en-IN"
        "&gl=IN"
        "&ceid=IN:en"
    )


    feed = feedparser.parse(url)


    os.makedirs(
        "data",
        exist_ok=True
    )


    news_list = []


    for i, article in enumerate(
        feed.entries[:NEWS_LIMIT],
        start=1
    ):

        source = "Unknown"


        if "-" in article.title:

            source = (
                article.title
                .split("-")[-1]
                .strip()
            )


        news_list.append(
            {
                "id": i,
                "title": article.title,
                "published": getattr(
                    article,
                    "published",
                    ""
                ),
                "link": article.link,
                "source": source,
            }
        )


    with open(
        NEWS_JSON,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            news_list,
            file,
            indent=4,
            ensure_ascii=False
        )


    print(
        f"✅ {len(news_list)} AI/Tech articles saved to {NEWS_JSON}"
    )


    return news_list