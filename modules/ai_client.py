import time

from google import genai
from google.genai import types

from config import GEMINI_API_KEY, GEMINI_MODEL


client = genai.Client(
    api_key=GEMINI_API_KEY
)


# Model priority order
MODELS = [
    GEMINI_MODEL,
    "gemini-2.5-flash-lite",
    "gemini-flash-lite-latest"
]


def generate(prompt, retries=3):
    """
    Universal Gemini wrapper.

    Features:
    - Automatic model fallback
    - Handles quota errors
    - Retries temporary failures
    """


    last_error = None


    for model in MODELS:


        print(
            f"\n🤖 Using Gemini model: {model}"
        )


        for attempt in range(retries):

            try:


                response = client.models.generate_content(

                    model=model,

                    contents=prompt,

                    config=types.GenerateContentConfig(
                        temperature=0.7
                    )

                )


                if response.text:

                    return response.text


                raise Exception(
                    "Gemini returned empty response."
                )



            except Exception as e:


                last_error = e

                error_text = str(e)


                print(
                    f"\n⚠ Gemini Error "
                    f"({attempt + 1}/{retries})"
                )

                print(e)



                # ------------------------------
                # Quota exceeded
                # Move to next model
                # ------------------------------

                if (
                    "429" in error_text
                    or
                    "RESOURCE_EXHAUSTED" in error_text
                ):

                    print(
                        "\n⚠ Quota exhausted."
                    )

                    print(
                        f"Switching from {model}..."
                    )

                    break



                # ------------------------------
                # Model unavailable
                # Move to next model
                # ------------------------------

                if (
                    "404" in error_text
                    or
                    "NOT_FOUND" in error_text
                ):

                    print(
                        "\n⚠ Model unavailable."
                    )

                    break



                # ------------------------------
                # Temporary server issue
                # Retry
                # ------------------------------

                if (
                    "503" in error_text
                    or
                    "UNAVAILABLE" in error_text
                ):


                    wait = (attempt + 1) * 5


                    print(
                        f"⏳ Waiting {wait}s..."
                    )


                    time.sleep(wait)

                    continue



                # Unknown error
                break



    raise Exception(last_error)