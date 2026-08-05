import json
import os

from config import NEWS_JSON, DATA_FOLDER
from modules.ai_client import generate
from modules.prompt_loader import load_prompt


CLASSIFIED_NEWS = os.path.join(
    DATA_FOLDER,
    "classified_news.json"
)


def classify_articles():
    """
    Uses Gemini to classify all news articles
    in a single API request.
    """

    if not os.path.exists(NEWS_JSON):

        print("❌ News file not found.")

        return []


    with open(
        NEWS_JSON,
        "r",
        encoding="utf-8"
    ) as file:

        news = json.load(file)


    if not news:

        print("❌ No news articles available.")

        return []


    prompt_template = load_prompt(
        "topic_classifier_prompt.txt"
    )


    articles_text = ""


    for index, article in enumerate(news):

        articles_text += f"""

ARTICLE INDEX: {index}

Headline:
{article["title"]}

Source:
{article["source"]}

Published:
{article.get("published", "")}

-------------------------
"""


    prompt = f"""
{prompt_template}


You have multiple articles.

Classify every article.

Return ONLY a JSON array.

Example format:

[
    {{
        "index":0,
        "approved":false,
        "category":"",
        "confidence":95,
        "reason":""
    }},
    {{
        "index":1,
        "approved":true,
        "category":"Artificial Intelligence",
        "confidence":98,
        "reason":"AI related news"
    }}
]


Articles:

{articles_text}
"""


    print(
        "\n🤖 AI Topic Classifier working...\n"
    )

    try:

        response = generate(prompt)


        response = (
            response
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )


        results = json.loads(response)


    except Exception as e:

        print(
            "\n❌ Classification Failed"
        )

        print(e)

        return []



    approved_articles = []

    classified_articles = []


    for result in results:


        index = result.get(
            "index"
        )


        if index is None:
            continue


        article = news[index]


        article["classification"] = result


        classified_articles.append(
            article
        )


        approved = result.get(
            "approved",
            False
        )


        category = result.get(
            "category",
            "Unknown"
        )


        confidence = result.get(
            "confidence",
            0
        )


        print(
            f"{'✅' if approved else '❌'} "
            f"{category} "
            f"({confidence}%)"
        )


        if approved:

            approved_articles.append(
                article
            )



    with open(
        CLASSIFIED_NEWS,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            classified_articles,
            file,
            indent=4,
            ensure_ascii=False
        )


    print("\n===================================")

    print(
        f"Approved Articles : {len(approved_articles)}"
    )

    print(
        f"Rejected Articles : {len(news)-len(approved_articles)}"
    )

    print(
        "===================================\n"
    )


    return approved_articles