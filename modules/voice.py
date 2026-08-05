import asyncio
import os
import re

import edge_tts

from config import (
    AUDIO_FILE,
    SCRIPT_FILE,
    VOICE_NAME,
)


# ==================================================
# Voice Priority
# ==================================================

VOICE_LIST = [
    VOICE_NAME,
    "en-US-GuyNeural",
    "en-US-BrianNeural",
    "en-US-AndrewNeural",
    "en-US-JennyNeural",
]

# Remove duplicates while preserving order
VOICE_LIST = list(dict.fromkeys(VOICE_LIST))


# ==================================================
# Script Cleaning
# ==================================================

def clean_script(text):
    """
    Cleans the generated script before sending it to Edge TTS.
    """

    labels = [
        "TITLE:",
        "HOOK:",
        "SCRIPT:",
    ]

    for label in labels:
        text = text.replace(label, "")

    replacements = {
        "*": "",
        "#": "",
        "•": "",
        "“": '"',
        "”": '"',
        "‘": "'",
        "’": "'",
        "—": "-",
        "–": "-",
        "…": "...",
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    # Separate joined words like "GoogleAI"
    text = re.sub(
        r"([a-z])([A-Z])",
        r"\1 \2",
        text,
    )

    # Collapse multiple spaces/newlines
    text = re.sub(
        r"\s+",
        " ",
        text,
    )

    return text.strip()


# ==================================================
# Generate Voice
# ==================================================

async def generate_voice():

    if not os.path.exists(SCRIPT_FILE):
        raise FileNotFoundError(
            f"Script file not found: {SCRIPT_FILE}"
        )

    with open(
        SCRIPT_FILE,
        "r",
        encoding="utf-8",
    ) as file:

        script = file.read()

    script = clean_script(script)

    if not script:
        raise ValueError("Script is empty.")

    last_error = None

    for voice in VOICE_LIST:

        print(f"\n🎙 Trying voice: {voice}")

        for attempt in range(3):

            try:

                communicate = edge_tts.Communicate(
                    text=script,
                    voice=voice,
                )

                await communicate.save(AUDIO_FILE)

                if (
                    os.path.exists(AUDIO_FILE)
                    and os.path.getsize(AUDIO_FILE) > 1000
                ):

                    print("\n✅ Narration generated successfully.")
                    print(f"📁 Saved to: {AUDIO_FILE}")

                    return AUDIO_FILE

                raise Exception(
                    "Generated audio file is empty."
                )

            except Exception as e:

                last_error = e

                print(
                    f"⚠ Attempt {attempt + 1}/3 failed."
                )

                print(e)

                await asyncio.sleep(3)

        print(f"🔄 Switching from {voice}")

    raise Exception(
        f"All voices failed.\nLast error: {last_error}"
    )


# ==================================================
# Public Function
# ==================================================

def create_voice():

    return asyncio.run(
        generate_voice()
    )