import os

from PIL import Image, ImageDraw, ImageFont

from config import (
    THUMBNAIL_FILE,
    THUMBNAIL_WIDTH,
    THUMBNAIL_HEIGHT,
    METADATA_FILE,
    CHANNEL_NAME,
)



# ==================================================
# Load Font
# ==================================================

def get_font(size):

    try:

        return ImageFont.truetype(
            "arial.ttf",
            size
        )

    except:

        return ImageFont.load_default()



# ==================================================
# Text Wrapper
# ==================================================

def wrap_text(
    text,
    max_chars=25
):

    words = text.split()

    lines = []

    current = ""


    for word in words:

        if len(current + " " + word) <= max_chars:

            current += " " + word

        else:

            lines.append(
                current.strip()
            )

            current = word


    if current:

        lines.append(
            current.strip()
        )


    return "\n".join(lines)



# ==================================================
# Generate Thumbnail
# ==================================================

def generate_thumbnail():

    print(
        "\n🖼 Thumbnail Generator Started...\n"
    )


    if not os.path.exists(
        METADATA_FILE
    ):

        print(
            "❌ Metadata file missing."
        )

        return None



    with open(
        METADATA_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        import json

        metadata = json.load(
            file
        )



    title = metadata.get(
        "title",
        "AI Technology News"
    )


    hook = metadata.get(
        "hook",
        title
    )



    # Create thumbnail canvas

    image = Image.new(
        "RGB",
        (
            THUMBNAIL_WIDTH,
            THUMBNAIL_HEIGHT
        ),
        (20, 20, 20)
    )


    draw = ImageDraw.Draw(
        image
    )



    # Fonts

    title_font = get_font(
        80
    )

    brand_font = get_font(
        45
    )



    # Main text

    text = wrap_text(
        hook.upper(),
        22
    )


    draw.multiline_text(
        (
            80,
            180
        ),
        text,
        font=title_font,
        fill="white",
        spacing=20,
    )



    # Branding

    draw.text(
        (
            80,
            THUMBNAIL_HEIGHT - 100
        ),
        CHANNEL_NAME,
        font=brand_font,
        fill="white",
    )



    os.makedirs(
        os.path.dirname(THUMBNAIL_FILE),
        exist_ok=True
    )


    image.save(
        THUMBNAIL_FILE
    )


    print(
        "✅ Thumbnail generated."
    )

    print(
        f"📁 Saved: {THUMBNAIL_FILE}"
    )


    return THUMBNAIL_FILE