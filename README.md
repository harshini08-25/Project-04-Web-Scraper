# Web Scraper for Headlines & Quotes

## Project Description
A Python web scraping project that extracts quotes, author names, and tags from Quotes to Scrape website using Requests and BeautifulSoup.

## Technologies Used
- Python
- Requests
- BeautifulSoup4
- JSON

## Features
- Extracts quotes and author names.
- Collects quote tags.
- Scrapes multiple pages.
- Saves data in JSON and TXT formats.
- Displays scraping summary.
- Handles request errors and timeouts.

## Data Source
https://quotes.toscrape.com/

This website is designed for practising web scraping.

## How to Run

1. Install required libraries:
   `pip install requests beautifulsoup4`

2. Run the program:
   `python scraper.py`

## Output Files
- `quotes.json`
- `quotes.txt`

## Scraping Rules
- Uses a descriptive User-Agent.
- Includes request timeouts.
- Waits one second between page requests.
- Scrapes only the practice website.

## Author
Harshini
