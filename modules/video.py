import os
import subprocess

from moviepy import (
    VideoFileClip,
    AudioFileClip,
    concatenate_videoclips,
)

from config import (
    RAW_VIDEO_FOLDER,
    AUDIO_FILE,
    FINAL_VIDEO,
    CAPTION_FILE,
    TEMP_VIDEO_FOLDER,
    VIDEO_WIDTH,
    VIDEO_HEIGHT,
    FPS,
    SHORT_DURATION,
)


TEMP_OUTPUT = os.path.join(
    TEMP_VIDEO_FOLDER,
    "video_without_captions.mp4"
)


# ==================================================
# Resize Video For Shorts
# ==================================================

def resize_to_shorts(clip):
    """
    Convert video to 1080x1920 vertical format.
    """

    target_ratio = VIDEO_WIDTH / VIDEO_HEIGHT
    clip_ratio = clip.w / clip.h


    if clip_ratio > target_ratio:

        clip = clip.resized(
            height=VIDEO_HEIGHT
        )

        clip = clip.cropped(
            x_center=clip.w / 2,
            width=VIDEO_WIDTH
        )


    else:

        clip = clip.resized(
            width=VIDEO_WIDTH
        )

        clip = clip.cropped(
            y_center=clip.h / 2,
            height=VIDEO_HEIGHT
        )


    return clip



# ==================================================
# Load Video Clips
# ==================================================

def load_videos():

    clips = []


    if not os.path.exists(
        RAW_VIDEO_FOLDER
    ):

        return clips


    files = sorted(
        os.listdir(
            RAW_VIDEO_FOLDER
        )
    )


    for file in files:

        if not file.endswith(".mp4"):
            continue


        path = os.path.join(
            RAW_VIDEO_FOLDER,
            file
        )


        try:

            print(
                f"🎞 Loading {file}"
            )


            clip = VideoFileClip(
                path
            )


            clip = resize_to_shorts(
                clip
            )


            clips.append(
                clip
            )


        except Exception as e:

            print(
                f"⚠ Skipping {file}"
            )

            print(e)


    return clips


# ==================================================
# Burn Captions Using FFmpeg
# ==================================================

def add_captions(video_path):

    if not os.path.exists(
        CAPTION_FILE
    ):

        print(
            "⚠ Caption file missing. Skipping subtitles."
        )

        return video_path



    print(
        "\n📝 Burning captions..."
    )


    subtitle_filter = (
        f"subtitles={CAPTION_FILE}:"
        "force_style="
        "'Alignment=5,"
        "FontName=Arial,"
        "FontSize=18,"
        "PrimaryColour=&HFFFFFF,"
        "OutlineColour=&H000000,"
        "BorderStyle=1,"
        "Outline=2,"
        "Shadow=1'"
    )


    command = [
        "ffmpeg",
        "-y",
        "-i",
        video_path,
        "-vf",
        subtitle_filter,
        "-c:a",
        "copy",
        FINAL_VIDEO,
    ]


    subprocess.run(
        command,
        check=True
    )


    print(
        "✅ Captions added at center."
    )


    return FINAL_VIDEO

# ==================================================
# Create Final Video
# ==================================================

def create_video():

    print(
        "\n🎬 Video Editor Started...\n"
    )


    clips = load_videos()


    if not clips:

        raise Exception(
            "No video clips found."
        )


    print(
        "\n🔗 Combining clips..."
    )


    final_video = concatenate_videoclips(
        clips,
        method="compose"
    )



    # ==============================================
    # Add Voice
    # ==============================================

    if os.path.exists(
        AUDIO_FILE
    ):


        print(
            "\n🎵 Adding narration..."
        )


        narration = AudioFileClip(
            AUDIO_FILE
        )


        if narration.duration > SHORT_DURATION:

            narration = narration.subclipped(
                0,
                SHORT_DURATION
            )


        if final_video.duration > narration.duration:

            final_video = final_video.subclipped(
                0,
                narration.duration
            )


        final_video = final_video.with_audio(
            narration
        )


        print(
            "✅ Narration added."
        )



    else:

        print(
            "⚠ Narration missing."
        )



    # ==============================================
    # Export Temporary Video
    # ==============================================

    os.makedirs(
        TEMP_VIDEO_FOLDER,
        exist_ok=True
    )


    print(
        "\n💾 Creating temporary video..."
    )


    final_video.write_videofile(
        TEMP_OUTPUT,
        fps=FPS,
        codec="libx264",
        audio_codec="aac",
    )



    # ==============================================
    # Add Captions
    # ==============================================

    output = add_captions(
        TEMP_OUTPUT
    )



    # ==============================================
    # Cleanup
    # ==============================================

    for clip in clips:

        clip.close()


    final_video.close()



    print(
        "\n✅ Final video created!"
    )

    print(
        f"📁 Location: {output}"
    )


    return output