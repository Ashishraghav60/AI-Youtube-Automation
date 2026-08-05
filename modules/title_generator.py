import json
import os

from config import (
    RESEARCH_FILE,
    TITLE_METADATA_FILE,
)

from modules.ai_client import generate
from modules.prompt_loader import load_prompt



def clean_json(text):
    """
    Remove markdown formatting from Gemini response.
    """

    return (
        text.replace("```json", "")
        .replace("```", "")
        .strip()
    )



def generate_title():

    print(
        "\n🏷️ AI Title Generator working...\n"
    )


    if not os.path.exists(RESEARCH_FILE):

        print(
            "❌ Research file not found."
        )

        return None



    with open(
        RESEARCH_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        research = json.load(file)



    prompt = load_prompt(
        "title_prompt.txt"
    )


    prompt = prompt.format(

        headline=research.get(
            "headline",
            ""
        ),

        summary=research.get(
            "summary",
            ""
        ),

        why_it_matters=research.get(
            "why_it_matters",
            ""
        ),

    )



    try:

        response = generate(
            prompt
        )


        title_data = json.loads(
            clean_json(response)
        )


    except Exception as e:

        print(
            "\n❌ Title generation failed"
        )

        print(e)

        return None



    os.makedirs(
        os.path.dirname(TITLE_METADATA_FILE),
        exist_ok=True
    )



    with open(
        TITLE_METADATA_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            title_data,
            file,
            indent=4,
            ensure_ascii=False
        )


    print(
        "✅ Title data generated."
    )


    print(
        f"🎬 Title: {title_data.get('title','')}"
    )


    return title_data