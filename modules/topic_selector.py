from modules.scorer import calculate_score


# Trusted news sources get bonus points
TRUSTED_SOURCES = [
    "reuters",
    "ap",
    "bbc",
    "cnn",
    "the hindu",
    "indian express",
    "hindustan times",
    "moneycontrol",
    "ndtv",
    "cnbc",
    "bloomberg",
    "forbes",
    "techcrunch",
    "the verge",
    "wired",
    "openai",
    "google",
    "microsoft",
]


def source_bonus(source: str) -> int:
    """
    Give extra score to trusted publishers.
    """

    if not source:
        return 0

    source = source.lower()

    for trusted in TRUSTED_SOURCES:
        if trusted in source:
            return 10

    return 0


def remove_duplicates(news):
    """
    Remove duplicate titles.
    """

    seen = set()
    unique = []

    for article in news:

        title = article.get("title", "").lower()

        if title in seen:
            continue

        seen.add(title)
        unique.append(article)

    return unique


def select_topic(news):
    """
    Select the best topic.
    Returns ONE article for now.

    Later this function will return
    multiple stories without changing
    the rest of the project.
    """

    if not news:

        print("\n❌ No articles available.")

        return None

    news = remove_duplicates(news)

    scored_articles = []

    print("\n📊 Topic Scores:\n")

    for article in news:

        title = article.get("title", "")
        source = article.get("source", "")

        score = calculate_score(title)
        score += source_bonus(source)

        article["score"] = score

        scored_articles.append(article)

        print(f"{score:>3} | {title}")

    scored_articles.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    best = scored_articles[0]

    print("\n🏆 Best Topic:")
    print(best["title"])
    print(f"Score: {best['score']}")

    return best


def select_top_topics(news, limit=5):
    """
    NEW FUNCTION

    This is NOT used yet.

    It will be used after we upgrade
    research_agent.py.
    """

    if not news:
        return []

    news = remove_duplicates(news)

    scored = []

    for article in news:

        score = calculate_score(article.get("title", ""))
        score += source_bonus(article.get("source", ""))

        article["score"] = score

        scored.append(article)

    scored.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return scored[:limit]