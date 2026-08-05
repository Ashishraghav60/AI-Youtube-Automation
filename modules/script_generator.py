import json
import os

from config import (
    RESEARCH_FILE,
    SCRIPT_FILE,
    SCRIPT_JSON,
)

from modules.ai_client import generate
from modules.prompt_loader import load_prompt



def remove_duplicate_hook(script):
    """
    Removes repeated HOOK sentence from SCRIPT section.
    """

    if "HOOK:" not in script or "SCRIPT:" not in script:
        return script


    parts = script.split("SCRIPT:", 1)

    header = parts[0]
    script_body = parts[1].strip()


    hook_text = ""

    if "HOOK:" in header:

        hook_text = (
            header
            .split("HOOK:", 1)[1]
            .strip()
        )


    if hook_text:

        # Remove hook if SCRIPT starts with same sentence

        if script_body.lower().startswith(
            hook_text.lower()
        ):

            script_body = (
                script_body[
                    len(hook_text):
                ]
                .strip()
            )


    return (
        header +
        "SCRIPT:\n" +
        script_body
    )



def generate_script(article):
    """
    Generates a YouTube Shorts script
    using AI research output.
    """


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
        "script_prompt.txt"
    )


    prompt = prompt.format(

        headline=research.get(
            "headline",
            ""
        ),

        background=research.get(
            "background",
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
        )

    )



    print(
        "\n✍️ AI Script Writer working...\n"
    )



    try:

        script = generate(
            prompt
        ).strip()


        # Fix repeated hook issue

        script = remove_duplicate_hook(
            script
        )



    except Exception as e:

        print(
            "\n❌ Script Generation Failed"
        )

        print(e)

        return None



    os.makedirs(
        os.path.dirname(SCRIPT_FILE),
        exist_ok=True
    )


    with open(
        SCRIPT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            script
        )



    data = {

        "topic": article.get(
            "title",
            ""
        ),

        "script": script

    }



    with open(
        SCRIPT_JSON,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )



    print(
        "✅ Script generated."
    )


    return script