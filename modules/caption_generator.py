import os

from config import (
    SCRIPT_FILE,
    CAPTION_FILE,
)


def format_time(seconds):
    """
    Converts seconds into SRT timestamp format.

    Example:
    1.5 -> 00:00:01,500
    """

    milliseconds = int(
        (seconds % 1) * 1000
    )

    seconds = int(seconds)

    minutes = seconds // 60

    seconds = seconds % 60

    hours = minutes // 60

    minutes = minutes % 60

    return (
        f"{hours:02}:"
        f"{minutes:02}:"
        f"{seconds:02},"
        f"{milliseconds:03}"
    )



def split_text(text, words_per_caption=6):
    """
    Splits script into caption chunks.
    """

    words = text.split()

    chunks = []

    for i in range(
        0,
        len(words),
        words_per_caption
    ):

        chunks.append(
            " ".join(
                words[
                    i:i + words_per_caption
                ]
            )
        )

    return chunks



def generate_captions():

    print(
        "\n📝 Caption Generator Started...\n"
    )


    if not os.path.exists(
        SCRIPT_FILE
    ):

        print(
            "❌ Script file missing."
        )

        return None



    with open(
        SCRIPT_FILE,
        "r",
        encoding="utf-8",
    ) as file:

        script = file.read()



    # Remove script labels

    for label in [
        "TITLE:",
        "HOOK:",
        "SCRIPT:",
    ]:

        script = script.replace(
            label,
            ""
        )


    script = script.strip()


    if not script:

        print(
            "❌ Script is empty."
        )

        return None



    captions = split_text(
        script
    )


    srt_content = ""


    start_time = 0


    duration = 2.5


    for index, caption in enumerate(
        captions,
        start=1
    ):


        end_time = start_time + duration


        srt_content += (
            f"{index}\n"
            f"{format_time(start_time)} --> "
            f"{format_time(end_time)}\n"
            f"{caption}\n\n"
        )


        start_time = end_time



    os.makedirs(
        os.path.dirname(CAPTION_FILE),
        exist_ok=True,
    )


    with open(
        CAPTION_FILE,
        "w",
        encoding="utf-8",
    ) as file:

        file.write(
            srt_content
        )


    print(
        "✅ Captions generated."
    )

    print(
        f"📁 Saved: {CAPTION_FILE}"
    )


    return CAPTION_FILE