from config import CHANNEL_KEYWORDS


def select_topic():
    with open("data/news.txt", "r", encoding="utf-8") as file:
        news = file.readlines()

    for line in news:
        for keyword in CHANNEL_KEYWORDS:
            if keyword.lower() in line.lower():
                print("\n🎯 Selected Topic:")
                print(line.strip())
                return line.strip()

    print("\n❌ No matching topic found.")
    return None