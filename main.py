import math
import time
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET

def search_news():

    topics = [
        '"Dr Pepper"',
        '"Dr. Pepper"',
        '"DrPepper"',
        '"Doctor Pepper"'
    ]

    search_query = " OR ".join(topics)

    query = urllib.parse.quote(search_query)

    url = (
        "https://news.google.com/rss/search?q="
        + query
        + "&hl=en-US&gl=US&ceid=US:en"
    )

    with urllib.request.urlopen(url, timeout=15) as response:
        data = response.read()

    root = ET.fromstring(data)

    articles = []

    for item in root.findall(".//item"):
        article = {
            "title": item.findtext("title", ""),
            "date": item.findtext("pubDate", ""),
            "source": item.findtext("source", ""),
            "url": item.findtext("link", "")
        }

        articles.append(article)

    return articles


def main():

    articles = search_news()

    print("\nArticles found:", len(articles))

    for article in articles[:10]:
        print("\n", article["title"])
        print("Source:", article["source"])
        print("Published:", article["date"])


if __name__ == "__main__":
    main()

