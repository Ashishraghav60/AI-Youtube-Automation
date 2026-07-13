from modules.news import fetch_news
from modules.topic_selector import select_topic


def main():
    print("====================================")
    print(" AI YouTube Automation Started")
    print("====================================")

    # Step 1: Fetch latest news
    fetch_news()

    # Step 2: Select one topic
    topic = select_topic()

    if topic:
        print(f"\n✅ Final Topic: {topic}")
    else:
        print("\n⚠️ No suitable topic found.")


if __name__ == "__main__":
    main()