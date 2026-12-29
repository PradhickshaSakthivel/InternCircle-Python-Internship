# Project 4: Web Scraper for Quotes

## Description
This Python project scrapes quotes, authors, and tags from the practice website [Quotes to Scrape](https://quotes.toscrape.com).

It automatically visits all available pages and collects the quotes.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- JSON

## Features
- Connects to a website using Requests.
- Extracts quotes, authors, and tags using BeautifulSoup.
- Automatically navigates through multiple pages.
- Handles website request errors.
- Saves scraped data in JSON format.
- Generates a TXT report.
- Verifies the saved JSON data.

## Project Files
- `scraper.py` – Main Python scraping program.
- `quotes.json` – Scraped quotes in JSON format.
- `quotes_report.txt` – Text report of scraped quotes.
- `.venv` – Python virtual environment.

## Installation

Install the required packages:

```bash
python -m pip install requests beautifulsoup4
```

## How to Run

```bash
python scraper.py
```

## Output
Successfully scraped and verified 100 quotes across 10 pages.

## Website
https://quotes.toscrape.com