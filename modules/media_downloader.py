import os
import requests
import time

from config import (
    PEXELS_API_KEY,
    RAW_VIDEO_FOLDER,
)


PEXELS_URL = "https://api.pexels.com/videos/search"


def search_pexels(query):
    """
    Searches Pexels and returns the best video URL.
    """

    headers = {
        "Authorization": PEXELS_API_KEY
    }

    params = {
        "query": query,
        "per_page": 5,
        "orientation": "portrait",
    }


    print(
        f"\n🔍 Searching Pexels: {query}"
    )


    try:

        response = requests.get(
            PEXELS_URL,
            headers=headers,
            params=params,
            timeout=30,
        )


        if response.status_code != 200:

            print(
                f"❌ Pexels API Error: {response.status_code}"
            )

            return None


        data = response.json()


        if not data.get("videos"):

            print(
                f"❌ No videos found: {query}"
            )

            return None


        # Prefer HD portrait videos

        for video in data["videos"]:

            for file in video["video_files"]:

                if (
                    file.get("quality") == "hd"
                    and
                    file.get("width", 0) < file.get("height", 0)
                ):

                    return file["link"]


        # Fallback

        return data["videos"][0]["video_files"][0]["link"]


    except Exception as e:

        print(
            "❌ Pexels search failed"
        )

        print(e)

        return None



def download_video(query, filename=None):
    """
    Downloads a Pexels video.

    Compatible with:
    download_video(
        query="AI technology",
        filename="clip_1"
    )
    """


    os.makedirs(
        RAW_VIDEO_FOLDER,
        exist_ok=True,
    )


    if not query:

        print(
            "❌ Empty search query"
        )

        return False



    video_url = search_pexels(
        query
    )


    if not video_url:

        return False



    if filename is None:

        filename = (
            query
            .replace(" ", "_")
            .lower()
        )



    save_path = os.path.join(
        RAW_VIDEO_FOLDER,
        f"{filename}.mp4"
    )



    # Avoid downloading duplicates

    if os.path.exists(save_path):

        print(
            f"⏭ Already exists: {save_path}"
        )

        return True



    print(
        f"⬇ Downloading: {filename}"
    )



    try:

        response = requests.get(
            video_url,
            timeout=60,
        )


        if response.status_code != 200:

            print(
                "❌ Download failed"
            )

            return False



        with open(
            save_path,
            "wb",
        ) as file:

            file.write(
                response.content
            )


        # Small delay to avoid API hammering

        time.sleep(1)


        print(
            f"✅ Saved: {save_path}"
        )


        return True



    except Exception as e:

        print(
            "❌ Video download error"
        )

        print(e)

        return False