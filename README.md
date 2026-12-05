# Web Scraping & Data Extraction – Books Dataset

## Project Overview
A Python-based web scraping project that extracts book catalogue information from Books to Scrape and transforms website content into structured datasets for analysis.

## Tools & Technologies
- Python
- Requests
- BeautifulSoup
- Pandas

## Data Extracted
- Book Title
- Price
- Availability
- Rating
- Product URL
- Catalogue Page Number

## Workflow
1. Accessed the website using Python Requests.
2. Parsed HTML content using BeautifulSoup.
3. Extracted book information across multiple catalogue pages.
4. Cleaned and structured extracted records using Pandas.
5. Exported the dataset into CSV format for further analysis.

## Project Files
- `website_scraper.py` – Web scraping and extraction logic.
- `data/books_data.csv` – Extracted book dataset.
- `requirements.txt` – Project dependencies.

## Dataset
Target: 50 catalogue pages (approximately 1,000 book listings).

## Future Scope
- Exploratory Data Analysis (EDA).
- Price and rating distribution analysis.
- Availability analysis.
- Power BI dashboard development.

## Data Source
[Books to Scrape](https://books.toscrape.com/)

Educational practice website for web scraping.
