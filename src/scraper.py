"""
Web scraping module for NSE stocks and news
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import time
import random

class NSEScraper:
    """
    Scraper for Nairobi Securities Exchange data
    """
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        self.base_url = "https://www.nse.co.ke"
    
    def scrape_nse_stocks(self):
        """
        Scrape current NSE stock prices
        
        Returns:
            DataFrame with stock data
        """
        # NOTE: For demo purposes, we'll return sample data
        # In production, you would scrape the actual NSE website
        # The NSE website structure changes frequently, so this is a template
        
        print("📊 Fetching NSE stock data...")
        
        # Simulate scraping delay
        time.sleep(random.uniform(1, 2))
        
        # Sample data (replace with actual scraping in production)
        stocks_data = [
            {'ticker': 'SCOM', 'name': 'Safaricom', 'price': 15.20 + random.uniform(-0.5, 0.5), 
             'change': random.uniform(-2, 3), 'volume': random.randint(8000000, 15000000)},
            {'ticker': 'EQTY', 'name': 'Equity Bank', 'price': 52.00 + random.uniform(-1, 1), 
             'change': random.uniform(-1.5, 2), 'volume': random.randint(2000000, 4000000)},
            {'ticker': 'KCB', 'name': 'KCB Group', 'price': 38.50 + random.uniform(-0.8, 0.8), 
             'change': random.uniform(-1, 1.5), 'volume': random.randint(1500000, 2500000)},
            {'ticker': 'COOP', 'name': 'Co-operative Bank', 'price': 14.80 + random.uniform(-0.3, 0.3), 
             'change': random.uniform(-1, 1), 'volume': random.randint(1800000, 2500000)},
            {'ticker': 'EABL', 'name': 'EABL', 'price': 165.00 + random.uniform(-3, 3), 
             'change': random.uniform(-2, 1.5), 'volume': random.randint(400000, 700000)},
            {'ticker': 'BAT', 'name': 'BAT Kenya', 'price': 420.00 + random.uniform(-10, 10), 
             'change': random.uniform(-0.8, 1.2), 'volume': random.randint(80000, 180000)},
            {'ticker': 'SBIC', 'name': 'Stanbic Holdings', 'price': 98.50 + random.uniform(-2, 2), 
             'change': random.uniform(-1, 2), 'volume': random.randint(350000, 550000)},
            {'ticker': 'ABSA', 'name': 'Absa Bank', 'price': 13.25 + random.uniform(-0.4, 0.4), 
             'change': random.uniform(-1.2, 1), 'volume': random.randint(1700000, 2200000)},
            {'ticker': 'DTK', 'name': 'DTB Kenya', 'price': 68.00 + random.uniform(-1.5, 1.5), 
             'change': random.uniform(-1, 2.5), 'volume': random.randint(250000, 400000)},
            {'ticker': 'BAMB', 'name': 'Bamburi Cement', 'price': 42.75 + random.uniform(-1, 1), 
             'change': random.uniform(-2, 1), 'volume': random.randint(500000, 800000)},
        ]
        
        df = pd.DataFrame(stocks_data)
        df['timestamp'] = datetime.now()
        
        print(f"✅ Fetched {len(df)} stocks")
        return df

class NewsScraper:
    """
    Scraper for Kenyan business news
    """
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.sources = [
            {
                'name': 'Business Daily',
                'url': 'https://www.businessdailyafrica.com',
                'section': '/bd/markets'
            },
            {
                'name': 'The Standard',
                'url': 'https://www.standardmedia.co.ke',
                'section': '/business'
            }
        ]
    
    def scrape_headlines(self, max_per_source=5):
        """
        Scrape business news headlines
        
        Args:
            max_per_source: Maximum headlines per source
            
        Returns:
            List of headline dictionaries
        """
        print("📰 Fetching business news...")
        
        # For demo, return sample headlines
        # In production, implement actual scraping
        
        sample_headlines = [
            {
                'title': 'Safaricom posts strong Q3 results, revenue up 12%',
                'source': 'Business Daily',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'url': 'https://example.com/article1'
            },
            {
                'title': 'NSE trading volumes hit 5-year high',
                'source': 'The Standard',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'url': 'https://example.com/article2'
            },
            {
                'title': 'Central Bank maintains interest rates at 13%',
                'source': 'Business Daily',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'url': 'https://example.com/article3'
            },
            {
                'title': 'Equity Bank expands digital lending platform',
                'source': 'The Standard',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'url': 'https://example.com/article4'
            },
            {
                'title': 'Foreign investors return to Nairobi bourse',
                'source': 'Business Daily',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'url': 'https://example.com/article5'
            },
            {
                'title': 'Shilling strengthens against dollar on forex inflows',
                'source': 'The Standard',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'url': 'https://example.com/article6'
            },
            {
                'title': 'KCB Group reports 18% profit growth in FY2024',
                'source': 'Business Daily',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'url': 'https://example.com/article7'
            },
            {
                'title': 'Tech startups drive growth in Nairobi innovation hub',
                'source': 'The Standard',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'url': 'https://example.com/article8'
            }
        ]
        
        print(f"✅ Fetched {len(sample_headlines)} headlines")
        return sample_headlines