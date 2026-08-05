# AI YouTube Automation

An AI-powered YouTube Shorts automation pipeline that automatically:

- Fetches trending AI & Technology news
- Selects the best topic
- Researches the article using Gemini
- Generates a Shorts script
- Generates AI narration using Edge TTS
- Creates captions
- Generates SEO title & metadata
- Plans visuals using AI
- Downloads stock footage from Pexels
- Produces a complete 1080x1920 YouTube Shorts video

## Tech Stack

- Python
- Google Gemini API
- Edge TTS
- MoviePy
- FFmpeg
- Pexels API

## Project Structure

```
modules/
prompts/
data/
videos/
audio/
images/
output/
assets/
fonts/
main.py
config.py
```

## Features

- Fully automated pipeline
- AI-powered topic selection
- AI research
- AI script writing
- AI narration
- Automatic captions
- Thumbnail generation
- SEO metadata generation
- Stock footage download
- Final Shorts rendering

## Requirements

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```