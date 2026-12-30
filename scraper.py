
import requests
import time
import json
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from collections import Counter

BASE = "https://quotes.toscrape.com"

HEADERS = {
    "User-Agent": "StudentLearningScraper/1.0"
}


def scrape():
    url = BASE + "/"
    quotes = []

    while url:
        try:
            print("Scraping:", url)

            response = requests.get(
                url,
                headers=HEADERS,
                timeout=(5, 20)
            )

            response.raise_for_status()

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            for q in soup.select("div.quote"):

                quote_text = q.select_one("span.text")
                author = q.select_one("small.author")

                if quote_text and author:
                    quotes.append({
                        "text": quote_text.get_text(strip=True),
                        "author": author.get_text(strip=True),
                        "tags": [
                            tag.get_text(strip=True)
                            for tag in q.select("a.tag")
                        ]
                    })

            next_page = soup.select_one("li.next a")

            if next_page:
                url = urljoin(BASE, next_page["href"])
                time.sleep(1)
            else:
                url = None

        except requests.RequestException as error:
            print("Request Error:", error)
            break

    return quotes


if __name__ == "__main__":

    data = scrape()

    # Save JSON file
    with open("quotes.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    # Save TXT file
    with open("quotes.txt", "w", encoding="utf-8") as f:
        for item in data:
            f.write("Quote: " + item["text"] + "\n")
            f.write("Author: " + item["author"] + "\n")
            f.write("Tags: " + ", ".join(item["tags"]) + "\n")
            f.write("-" * 60 + "\n")

    # Summary
    authors = Counter(item["author"] for item in data)
    tags = Counter(
        tag for item in data for tag in item["tags"]
    )

    print("\n========== SCRAPING SUMMARY ==========")
    print("Total Quotes:", len(data))

    if authors:
        print("Most Quoted Author:", authors.most_common(1)[0][0])

    if tags:
        print("Most Common Tag:", tags.most_common(1)[0][0])

    print("\nJSON and TXT files saved successfully!")
