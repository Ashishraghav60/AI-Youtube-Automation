import json

from config import RESEARCH_FILE

from modules.ai_client import generate
from modules.prompt_loader import load_prompt


def generate_visual_keywords():

    with open(RESEARCH_FILE, "r", encoding="utf-8") as file:
        research = json.load(file)

    prompt = load_prompt("visual_keywords_prompt.txt")

    prompt = prompt.format(
        headline=research["headline"],
        background=research["background"],
        summary=research["summary"],
        key_points="\n".join(research["key_points"])
    )

    print("\n🎥 Generating visual keywords...\n")

    try:

        text = generate(prompt)

        text = (
            text.replace("```json", "")
                .replace("```", "")
                .strip()
        )

        data = json.loads(text)

    except Exception as e:

        print("\n❌ Visual Keyword Generation Failed")
        print(e)

        return []

    print("✅ Visual Keywords:\n")

    for keyword in data.get("keywords", []):
        print(f"• {keyword}")

    return data.get("keywords", [])