import json
import os

from config import (
    RESEARCH_FILE,
    METADATA_FILE,
)

from modules.ai_client import generate
from modules.prompt_loader import load_prompt



def clean_json(text):
    """
    Removes markdown formatting from Gemini output.
    """

    return (
        text.replace("```json", "")
        .replace("```", "")
        .strip()
    )



def generate_metadata():

    print(
        "\n📄 AI Metadata Generator working...\n"
    )


    if not os.path.exists(
        RESEARCH_FILE
    ):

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
        "metadata_prompt.txt"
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

        key_points="\n".join(
            research.get(
                "key_points",
                []
            )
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


        metadata = json.loads(
            clean_json(response)
        )


    except Exception as e:

        print(
            "\n❌ Metadata generation failed"
        )

        print(e)

        return None



    os.makedirs(
        os.path.dirname(METADATA_FILE),
        exist_ok=True
    )


    with open(
        METADATA_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            metadata,
            file,
            indent=4,
            ensure_ascii=False
        )



    print(
        "✅ Metadata generated."
    )


    return metadata