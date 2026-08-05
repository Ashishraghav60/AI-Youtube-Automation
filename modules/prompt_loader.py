import os


PROMPT_FOLDER = "prompts"


def load_prompt(filename):

    """
    Loads AI prompts from prompts folder.
    """

    # Add .txt only if missing

    if not filename.endswith(".txt"):

        filename += ".txt"


    path = os.path.join(
        PROMPT_FOLDER,
        filename
    )


    if not os.path.exists(path):

        raise FileNotFoundError(
            f"Prompt not found: {path}"
        )


    with open(
        path,
        "r",
        encoding="utf-8"
    ) as file:

        return file.read()