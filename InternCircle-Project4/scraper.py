import json
import time
import requests
from bs4 import BeautifulSoup

BASE = "https://quotes.toscrape.com"

HEADERS = {
    "User-Agent": "InternCircle-learning-project"
}

all_quotes = []
current_url = BASE
page_number = 1

while current_url:

    print(f"\nScraping page {page_number}...")

    try:
        response = requests.get(
            current_url,
            headers=HEADERS,
            timeout=10
        )

        response.raise_for_status()
    except requests.exceptions.RequestException as error:
        print("Error while accessing website:", error)
        break

    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.select("div.quote")

    for quote in quotes:

        text = quote.select_one("span.text").get_text(strip=True)
        author = quote.select_one("small.author").get_text(strip=True)

        tags = [
            tag.get_text(strip=True)
            for tag in quote.select("a.tag")
        ]

        quote_data = {
            "text": text,
            "author": author,
            "tags": tags
        }

        all_quotes.append(quote_data)

    print("Quotes found:", len(quotes))

    next_page = soup.select_one("li.next a")

    if next_page:
        current_url = BASE + next_page["href"]
        page_number += 1
        time.sleep(1)
    else:
        current_url = None

print("\nTotal quotes scraped:", len(all_quotes))

with open("quotes.json", "w", encoding="utf-8") as file:
    json.dump(all_quotes, file, indent=4, ensure_ascii=False)

print("All quotes saved successfully!")

with open("quotes_report.txt", "w", encoding="utf-8") as file:

    file.write("===== QUOTES SCRAPER REPORT =====\n\n")

    for index, quote in enumerate(all_quotes, start=1):

        file.write(f"Quote {index}\n")
        file.write("Text: " + quote["text"] + "\n")
        file.write("Author: " + quote["author"] + "\n")
        file.write("Tags: " + ", ".join(quote["tags"]) + "\n")
        file.write("-" * 50 + "\n")

print("TXT report saved successfully!")

with open("quotes.json", "r", encoding="utf-8") as file:
    saved_quotes = json.load(file)

print("Verified quotes in JSON:", len(saved_quotes))

if saved_quotes:
    print("\nFirst saved quote:")
    print(saved_quotes[0]["text"])
    print("Author:", saved_quotes[0]["author"])
