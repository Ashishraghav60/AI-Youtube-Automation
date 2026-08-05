import json
import os

from config import (
    OUTPUT_FOLDER,
    RESEARCH_FILE,
)

from modules.ai_client import generate


def _clean_json(text):
    """
    Removes markdown formatting returned by Gemini.
    """

    return (
        text.replace("```json", "")
        .replace("```", "")
        .strip()
    )


def _research_single(article):
    """
    Researches a single article using Gemini.
    """

    prompt = f"""
You are an expert technology news researcher.

Research the following news article.

Headline:
{article["title"]}

Source:
{article["source"]}

Published:
{article["published"]}

Return ONLY valid JSON.

JSON format:

{{
    "headline": "",
    "background": "",
    "summary": "",
    "key_points": [
        "",
        "",
        ""
    ],
    "why_it_matters": "",
    "visual_keywords": [
        "",
        "",
        ""
    ],
    "search_terms": [
        "",
        "",
        ""
    ],
    "sources": [
        ""
    ]
}}

Rules:

- Use factual information only.
- Never invent facts.
- If something is uncertain, clearly mention it.
- visual_keywords should describe what should appear on screen.
- search_terms should be ideal Pexels search queries.
- Return ONLY JSON.
"""

    text = generate(prompt)

    text = _clean_json(text)

    return json.loads(text)


def research_article(article):
    """
    Backward-compatible function.
    Researches one article.
    """

    print("\n🔍 Researching article...\n")

    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    try:

        research = _research_single(article)

    except Exception as e:

        print("\n❌ Research Failed")
        print(e)

        return None

    with open(
        RESEARCH_FILE,
        "w",
        encoding="utf-8",
    ) as f:

        json.dump(
            research,
            f,
            indent=4,
            ensure_ascii=False,
        )

    print("✅ Research completed.")

    return research


def research_articles(articles):
    """
    Future multi-story workflow.

    Returns a list of researched stories.
    """

    print("\n🔍 Researching multiple stories...\n")

    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    results = []

    for index, article in enumerate(articles, start=1):

        print(
            f"📰 Story {index}/{len(articles)}"
        )

        try:

            results.append(
                _research_single(article)
            )

        except Exception as e:

            print(
                f"❌ Failed: {article['title']}"
            )

            print(e)

    with open(
        RESEARCH_FILE,
        "w",
        encoding="utf-8",
    ) as f:

        json.dump(
            results,
            f,
            indent=4,
            ensure_ascii=False,
        )

    print(
        f"\n✅ Successfully researched {len(results)} stories."
    )

    return results