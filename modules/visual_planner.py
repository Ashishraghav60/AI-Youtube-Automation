import json
import os

from config import (
    RESEARCH_FILE,
    VISUAL_PLAN_FILE,
)

from modules.ai_client import generate
from modules.prompt_loader import load_prompt


def clean_json(text):
    """
    Removes markdown formatting from Gemini response.
    """

    return (
        text.replace("```json", "")
        .replace("```", "")
        .strip()
    )


def create_prompt(research):

    prompt = load_prompt(
        "visual_planner_prompt.txt"
    )

    return prompt.format(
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

        visual_keywords=", ".join(
            research.get(
                "visual_keywords",
                []
            )
        ),

        search_terms=", ".join(
            research.get(
                "search_terms",
                []
            )
        ),
    )


def generate_single_plan(research):

    prompt = create_prompt(
        research
    )

    response = generate(
        prompt
    )

    response = clean_json(
        response
    )

    return json.loads(
        response
    )


def generate_visual_plan():

    print(
        "\n🎥 AI Visual Planner working...\n"
    )

    try:

        with open(
            RESEARCH_FILE,
            "r",
            encoding="utf-8",
        ) as file:

            research = json.load(file)


        # -----------------------------
        # Single Story
        # -----------------------------

        if isinstance(research, dict):

            plan = generate_single_plan(
                research
            )


        # -----------------------------
        # Multi Story Ready
        # -----------------------------

        else:

            scenes = []

            scene_counter = 1


            for story in research:

                story_plan = generate_single_plan(
                    story
                )


                for scene in story_plan.get(
                    "scenes",
                    []
                ):

                    scene["scene"] = scene_counter

                    scenes.append(
                        scene
                    )

                    scene_counter += 1


            plan = {
                "scenes": scenes
            }


    except Exception as e:

        print(
            "\n❌ Visual Planner Failed"
        )

        print(e)

        return None



    os.makedirs(
        os.path.dirname(VISUAL_PLAN_FILE),
        exist_ok=True,
    )


    with open(
        VISUAL_PLAN_FILE,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            plan,
            file,
            indent=4,
            ensure_ascii=False,
        )


    print(
        "✅ Visual Plan Generated\n"
    )


    for scene in plan.get(
        "scenes",
        []
    ):

        print(
            f"Scene {scene['scene']}: "
            f"{scene.get('description', '')}"
        )


    return plan