import json
import time
import requests
from bs4 import BeautifulSoup

BASE = "https://quotes.toscrape.com"

HEADERS = {
    "User-Agent": "InternCircle-learning-project"
}

response = requests.get(BASE, headers=HEADERS, timeout=10)
response.raise_for_status()

print("Website connected successfully!")

soup = BeautifulSoup(response.text, "html.parser")

print(soup.title.text)

quotes = soup.select("div.quote")

print("Total quotes found:", len(quotes))

for quote in quotes:
    text = quote.select_one("span.text").get_text(strip=True)
    print(text)
    print("-" * 50)