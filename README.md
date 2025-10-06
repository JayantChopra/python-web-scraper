# Python Web Scraper

A simple Python web scraper for extracting data from websites using BeautifulSoup and requests.

## Features

- Scrapes quotes from quotes.toscrape.com
- Configurable delay between requests
- Saves data to CSV format
- Respectful scraping with proper delays
- Error handling and logging

## Installation

1. Clone the repository:
```bash
git clone https://github.com/JayantChopra/python-web-scraper.git
cd python-web-scraper
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic usage:
```bash
python scraper.py
```

### With custom parameters:
```bash
python scraper.py --url http://quotes.toscrape.com --output my_quotes.csv --delay 2
```

### Command line options:
- `--url`: URL to scrape (default: http://quotes.toscrape.com)
- `--output`: Output CSV filename (default: quotes.csv)
- `--delay`: Delay between requests in seconds (default: 1)

## Example Output

The scraper will create a CSV file with the following columns:
- text: The quote text
- author: The author of the quote
- tags: Comma-separated list of tags

## Requirements

- Python 3.7+
- requests
- beautifulsoup4
- lxml
- pandas

## License

MIT License
