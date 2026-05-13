import requests
from bs4 import BeautifulSoup

from database import init_db, insert_post
from classifier import classify_text


BASE_URL = "https://mastodon.social/api/v1/timelines/tag"


def clean_html(html):
    soup = BeautifulSoup(html, "html.parser")
    return soup.get_text(" ", strip=True)


def load_keywords(path="config/keywords.txt"):
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def collect_from_mastodon(keyword, limit=20):
    url = f"{BASE_URL}/{keyword}"
    params = {
        "limit": limit
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()
    posts = []

    for item in data:
        content = clean_html(item.get("content", ""))
        result = classify_text(content)

        post = {
            "platform": "mastodon",
            "post_id": item.get("id"),
            "created_at": item.get("created_at"),
            "author": item.get("account", {}).get("acct"),
            "content": content,
            "url": item.get("url"),
            "keyword": keyword,
            "orientation": result["orientation"],
            "orientation_score": result["orientation_score"],
            "aggression_score": result["aggression_score"],
            "extremity_score": result["extremity_score"],
        }

        posts.append(post)

    return posts


def main():
    init_db()

    keywords = load_keywords()

    for keyword in keywords:
        print(f"[COLLECT] #{keyword}")

        try:
            posts = collect_from_mastodon(keyword)

            for post in posts:
                insert_post(post)

            print(f"  saved: {len(posts)}")

        except Exception as e:
            print(f"  error: {e}")


if __name__ == "__main__":
    main()