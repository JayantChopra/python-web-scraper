#!/usr/bin/env python3
"""
Simple Web Scraper
A basic web scraper for extracting data from websites.
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import argparse
import ipaddress


class WebScraper:
    def is_safe_url(self, url):
        """
        Validate URL to prevent SSRF attacks.
        
        Args:
            url (str): URL to validate
            
        Returns:
            bool: True if safe, False otherwise
        """
        parsed = urlparse(url)
        if parsed.scheme not in ['http', 'https']:
            return False
        
        try:
            ip = ipaddress.ip_address(parsed.hostname)
            if ip.is_private or ip.is_loopback or ip.is_link_local:
                return False
        except ValueError:
            # It's a hostname, not IP
            pass
        
        allowed_hosts = ['quotes.toscrape.com', 'www.quotes.toscrape.com']
        if parsed.hostname not in allowed_hosts:
            return False
        
        return True
    
        if not self.is_safe_url(url):
            print(f"Unsafe URL blocked: {url}")
            return None
        try:
            print(f"Fetching: {url}")
            response = self.session.get(url, timeout=10, verify=True)
            response.raise_for_status()
            time.sleep(self.delay)
            return BeautifulSoup(response.content, 'html.parser')
        except requests.RequestException as e:
            print(f"Error fetching {url}: {e}")
            return None
    
    def scrape_quotes(self, url):
        """
        Scrape quotes from quotes.toscrape.com
        
        Args:
            url (str): Base URL to scrape
            
        Returns:
            list: List of dictionaries containing quote data
        """
        quotes = []
        page_num = 1
        
        while True:
            page_url = f"{url}/page/{page_num}/"
            soup = self.get_page(page_url)
            
            if not soup:
                break
                
            # Check if we've reached the end
            if soup.find('li', class_='next') is None:
                break
            
            # Extract quotes from current page
            quote_elements = soup.find_all('div', class_='quote')
            
            if not quote_elements:
                break
                
            for quote_elem in quote_elements:
                text = quote_elem.find('span', class_='text').get_text()
                author = quote_elem.find('small', class_='author').get_text()
                tags = [tag.get_text() for tag in quote_elem.find_all('a', class_='tag')]
                
                quotes.append({
                    'text': text,
                    'author': author,
                    'tags': ', '.join(tags)
                })
            
            print(f"Scraped page {page_num}, found {len(quote_elements)} quotes")
            page_num += 1
        
        return quotes
    
    def save_to_csv(self, data, filename):
        """
        Save scraped data to CSV file.
        
        Args:
            data (list): List of dictionaries to save
            filename (str): Output filename
        """
        if data:
            df = pd.DataFrame(data)
            df.to_csv(filename, index=False)
            print(f"Saved {len(data)} records to {filename}")
        else:
            print("No data to save")


def main():
    parser = argparse.ArgumentParser(description='Simple Web Scraper')
    parser.add_argument('--url', default='http://quotes.toscrape.com', 
                       help='URL to scrape (default: quotes.toscrape.com)')
    parser.add_argument('--output', default='quotes.csv', 
                       help='Output CSV filename')
    parser.add_argument('--delay', type=int, default=1, 
                       help='Delay between requests in seconds')
    
    args = parser.parse_args()
    
    scraper = WebScraper(delay=args.delay)
    
    print("Starting web scraping...")
    quotes = scraper.scrape_quotes(args.url)
    
    if quotes:
        scraper.save_to_csv(quotes, args.output)
        print(f"Scraping completed! Found {len(quotes)} quotes.")
    else:
        print("No quotes found.")


if __name__ == "__main__":
    main()
