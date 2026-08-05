from config import (
    KEYWORD_SCORE,
    BREAKING_NEWS_SCORE,
    CHANNEL_KEYWORDS,
    TRENDING_WORDS,
)


def calculate_score(title):

    """
    Calculate news topic score
    for AI Tech Daily channel.
    """


    score = 0


    title_lower = title.lower()



    # ==================================
    # Channel keyword scoring
    # ==================================

    for keyword in CHANNEL_KEYWORDS:

        if keyword.lower() in title_lower:

            score += KEYWORD_SCORE



    # ==================================
    # Trending word scoring
    # ==================================

    for word in TRENDING_WORDS:

        if word.lower() in title_lower:

            score += 5



    # ==================================
    # Breaking news scoring
    # ==================================

    breaking_words = [
        "breaking",
        "urgent",
        "major",
        "alert",
        "exclusive",
        "just announced",
    ]


    for word in breaking_words:

        if word in title_lower:

            score += BREAKING_NEWS_SCORE



    return score