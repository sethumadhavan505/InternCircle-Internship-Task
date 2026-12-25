# Task 04 – Web Scraper for Headlines & Quotes

This educational scraper uses Requests and BeautifulSoup to collect quotes, authors, and tags from the public practice site [Quotes to Scrape](https://quotes.toscrape.com/). It writes both JSON and plain-text output files.

## Setup and run
```bash
python -m pip install -r requirements.txt
python scraper.py
```

Generated files: `quotes.json` and `quotes.txt`.

The script uses a timeout, checks HTTP errors, and handles request failures. For other websites, check their terms of service and robots.txt, respect rate limits, and do not scrape private or restricted content.
