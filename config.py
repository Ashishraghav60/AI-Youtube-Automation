import os
from dotenv import load_dotenv

load_dotenv()

# ==================================================
# API Keys
# ==================================================

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")
SERPAPI_KEY = os.getenv("SERPAPI_KEY")

# ==================================================
# AI Models
# ==================================================

# Primary model
GEMINI_MODEL = "gemini-flash-latest"

# Fallback models (used automatically if needed)
GEMINI_FALLBACK_MODELS = [
    "gemini-flash-lite-latest",
]

# ==================================================
# Channel
# ==================================================

CHANNEL_NAME = "AI Tech Daily"

# ==================================================
# News
# ==================================================

NEWS_LIMIT = 10

# ==================================================
# Root Folders
# ==================================================

DATA_FOLDER = "data"
OUTPUT_FOLDER = "output"

VIDEO_FOLDER = "videos"
RAW_VIDEO_FOLDER = os.path.join(VIDEO_FOLDER, "raw")
PROCESSED_VIDEO_FOLDER = os.path.join(VIDEO_FOLDER, "processed")
FINAL_VIDEO_FOLDER = os.path.join(VIDEO_FOLDER, "final")
TEMP_VIDEO_FOLDER = os.path.join(VIDEO_FOLDER, "temp")

IMAGE_FOLDER = "images"
AUDIO_FOLDER = "audio"
THUMBNAIL_FOLDER = "thumbnails"
LOG_FOLDER = "logs"

# ==================================================
# Assets
# ==================================================

ASSETS_FOLDER = "assets"

INTRO_FOLDER = os.path.join(ASSETS_FOLDER, "intro")
OUTRO_FOLDER = os.path.join(ASSETS_FOLDER, "outro")
LOGO_FOLDER = os.path.join(ASSETS_FOLDER, "logo")
MUSIC_FOLDER = os.path.join(ASSETS_FOLDER, "music")
SFX_FOLDER = os.path.join(ASSETS_FOLDER, "sfx")

# ==================================================
# Fonts
# ==================================================

FONT_FOLDER = "fonts"

# ==================================================
# Create Folders
# ==================================================

for folder in [
    DATA_FOLDER,
    OUTPUT_FOLDER,

    VIDEO_FOLDER,
    RAW_VIDEO_FOLDER,
    PROCESSED_VIDEO_FOLDER,
    FINAL_VIDEO_FOLDER,
    TEMP_VIDEO_FOLDER,

    IMAGE_FOLDER,
    AUDIO_FOLDER,
    THUMBNAIL_FOLDER,
    LOG_FOLDER,

    ASSETS_FOLDER,
    INTRO_FOLDER,
    OUTRO_FOLDER,
    LOGO_FOLDER,
    MUSIC_FOLDER,
    SFX_FOLDER,

    FONT_FOLDER,
]:
    os.makedirs(folder, exist_ok=True)

# ==================================================
# Data Files
# ==================================================

NEWS_JSON = os.path.join(DATA_FOLDER, "news.json")
CLASSIFIED_NEWS_JSON = os.path.join(DATA_FOLDER, "classified_news.json")

# ==================================================
# AI Output Files
# ==================================================

RESEARCH_FILE = os.path.join(OUTPUT_FOLDER, "research.json")

SCRIPT_FILE = os.path.join(
    OUTPUT_FOLDER,
    "script.txt"
)

SCRIPT_JSON = os.path.join(OUTPUT_FOLDER, "script.json")

VISUAL_PLAN_FILE = os.path.join(
    OUTPUT_FOLDER,
    "visual_plan.json"
)

CAPTION_FILE = os.path.join(
    OUTPUT_FOLDER,
    "captions.srt"
)

METADATA_FILE = os.path.join(
    OUTPUT_FOLDER,
    "metadata.json"
)

TITLE_FILE = os.path.join(
    OUTPUT_FOLDER,
    "title.txt"
)

TITLE_METADATA_FILE = os.path.join(
    OUTPUT_FOLDER,
    "title.json"
)

DESCRIPTION_FILE = os.path.join(
    OUTPUT_FOLDER,
    "description.txt"
)

HASHTAGS_FILE = os.path.join(
    OUTPUT_FOLDER,
    "hashtags.txt"
)

# ==================================================
# Audio
# ==================================================

AUDIO_FILE = os.path.join(
    AUDIO_FOLDER,
    "narration.mp3"
)

VOICE_NAME = "en-US-GuyNeural"

# ==================================================
# Final Outputs
# ==================================================

FINAL_VIDEO = os.path.join(
    FINAL_VIDEO_FOLDER,
    "final_video.mp4"
)

THUMBNAIL_FILE = os.path.join(
    THUMBNAIL_FOLDER,
    "thumbnail.png"
)

# ==================================================
# Video Settings
# ==================================================

SHORT_DURATION = 60
LONG_DURATION = 600

FPS = 30

VIDEO_WIDTH = 1080
VIDEO_HEIGHT = 1920

# ==================================================
# Caption Settings
# ==================================================

CAPTION_FONT = "BebasNeue-Regular.ttf"

CAPTION_FONT_SIZE = 70

CAPTION_COLOR = "white"

CAPTION_STROKE_COLOR = "black"

CAPTION_STROKE_WIDTH = 4

# ==================================================
# Thumbnail Settings
# ==================================================

THUMBNAIL_WIDTH = 1280
THUMBNAIL_HEIGHT = 720

# ==================================================
# Topic Scoring
# ==================================================

KEYWORD_SCORE = 10
BREAKING_NEWS_SCORE = 15

CHANNEL_KEYWORDS = [
    "AI",
    "Artificial Intelligence",
    "OpenAI",
    "ChatGPT",
    "Google",
    "Microsoft",
    "Apple",
    "Samsung",
    "NVIDIA",
    "AMD",
    "Intel",
    "Technology",
    "Tech",
    "Gadget",
    "Smartphone",
    "Laptop",
    "Android",
    "iPhone",
    "GPU",
    "Chip",
    "Robot",
    "Tesla",
]

TRENDING_WORDS = [
    "launch",
    "released",
    "announces",
    "introduces",
    "breakthrough",
    "new",
    "latest",
    "update",
    "unveils",
    "reveals",
    "AI",
    "ChatGPT",
    "OpenAI",
    "Google",
    "Microsoft",
    "Apple",
    "NVIDIA",
]