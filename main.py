from dotenv import load_dotenv

load_dotenv()


from modules.logger import log

from modules.news import fetch_news
from modules.topic_selector import select_topic

from modules.research import research_article
from modules.script_generator import generate_script

from modules.voice import create_voice
from modules.caption_generator import generate_captions

from modules.title_generator import generate_title
from modules.metadata_generator import generate_metadata
from modules.thumbnail_generator import generate_thumbnail

from modules.visual_planner import generate_visual_plan
from modules.media_downloader import download_video

from modules.video import create_video



def main():

    print("=" * 60)
    print(" AI YouTube Automation Started ")
    print("=" * 60)


    log("Pipeline Started")



    # ==================================
    # FETCH NEWS
    # ==================================

    log("Fetching news...")


    news = fetch_news()


    if not news:

        log("No news found.")

        return



    # ==================================
    # SELECT TOPIC
    # ==================================

    log("Selecting topic...")


    article = select_topic(
        news
    )


    if article is None:

        log("No topic selected.")

        return



    log(
        f"Topic Selected: {article['title']}"
    )



    # ==================================
    # RESEARCH
    # ==================================

    log("Researching article...")


    research = research_article(
        article
    )


    if research is None:

        log("Research failed.")

        return



    # ==================================
    # SCRIPT GENERATION
    # ==================================

    log("Generating script...")


    script = generate_script(
        article
    )


    if script is None:

        log("Script generation failed.")

        return



    print(
        "\n🎬 GENERATED SCRIPT\n"
    )

    print(script)



    # ==================================
    # VOICE GENERATION
    # ==================================

    log("Generating narration...")


    create_voice()



    # ==================================
    # CAPTION GENERATION
    # ==================================

    log("Generating captions...")


    captions = generate_captions()


    if captions is None:

        log("Caption generation failed.")

        return



    # ==================================
    # TITLE GENERATION
    # ==================================

    log("Generating title...")


    title = generate_title()


    if title is None:

        log("Title generation failed.")

        return



    # ==================================
    # METADATA GENERATION
    # ==================================

    log("Generating metadata...")


    metadata = generate_metadata()


    if metadata is None:

        log("Metadata generation failed.")

        return



    # ==================================
    # THUMBNAIL GENERATION
    # ==================================

    log("Generating thumbnail...")


    thumbnail = generate_thumbnail()


    if thumbnail is None:

        log("Thumbnail generation failed.")

        return



    # ==================================
    # VISUAL PLAN
    # ==================================

    log("Generating visual plan...")


    plan = generate_visual_plan()


    if plan is None:

        log("Visual planning failed.")

        return



    # ==================================
    # DOWNLOAD MEDIA
    # ==================================

    log("Downloading media...")


    for scene in plan["scenes"]:


        download_video(

            query=scene["description"],

            filename=f"clip_{scene['scene']}"

        )



    # ==================================
    # VIDEO CREATION
    # ==================================

    log("Creating final video...")


    video = create_video()



    if video:

        log(
            f"Video Generated: {video}"
        )



    # ==================================
    # COMPLETE
    # ==================================

    log(
        "Pipeline Finished Successfully"
    )


    print(
        "\n✅ Pipeline Finished Successfully"
    )



if __name__ == "__main__":

    main()