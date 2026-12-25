"""Scrape demo quotes and authors from Quotes to Scrape."""
import json
from datetime import datetime, timezone
from pathlib import Path

import requests
from bs4 import BeautifulSoup

URL = "https://quotes.toscrape.com/"
OUTPUT_DIR = Path(__file__).parent


def scrape_quotes():
    headers = {"User-Agent": "InternCircleLearningProject/1.0 (educational demo)"}
    try:
        response = requests.get(URL, headers=headers, timeout=15)
        response.raise_for_status()
    except requests.RequestException as error:
        print(f"Request failed: {error}")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    results = []
    for item in soup.select("div.quote"):
        quote = item.select_one("span.text")
        author = item.select_one("small.author")
        tags = [tag.get_text(strip=True) for tag in item.select("a.tag")]
        if quote and author:
            results.append({
                "quote": quote.get_text(strip=True),
                "author": author.get_text(strip=True),
                "tags": tags
            })

    if not results:
        print("No quotes found. The page structure may have changed.")
        return

    json_path = OUTPUT_DIR / "quotes.json"
    text_path = OUTPUT_DIR / "quotes.txt"
    payload = {
        "source": URL,
        "scraped_at_utc": datetime.now(timezone.utc).isoformat(),
        "items": results
    }
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    text_path.write_text(
        "\n\n".join(f"{item['quote']}\n— {item['author']}\nTags: {', '.join(item['tags'])}"
                     for item in results),
        encoding="utf-8"
    )
    print(f"Saved {len(results)} quotes to {json_path.name} and {text_path.name}.")


if __name__ == "__main__":
    scrape_quotes()
