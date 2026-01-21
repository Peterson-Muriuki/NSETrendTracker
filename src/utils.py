"""
Utility functions for NSE Trend Tracker
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import os

def save_data(data, filename):
    """
    Save data to JSON file in data directory
    
    Args:
        data: Data to save (dict or list)
        filename: Name of file (without path)
    """
    os.makedirs('data', exist_ok=True)
    filepath = os.path.join('data', filename)
    
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2, default=str)
    
    print(f"✅ Saved data to {filepath}")

def load_data(filename):
    """
    Load data from JSON file
    
    Args:
        filename: Name of file (without path)
        
    Returns:
        Data from file or None if not found
    """
    filepath = os.path.join('data', filename)
    
    if not os.path.exists(filepath):
        return None
    
    with open(filepath, 'r') as f:
        return json.load(f)

def calculate_trend_score(price_change, search_interest, volume, sentiment):
    """
    Calculate composite trend score
    
    Args:
        price_change: Percentage price change
        search_interest: Google Trends score (0-100)
        volume: Trading volume
        sentiment: News sentiment (-1 to 1)
        
    Returns:
        Composite score (0-100)
    """
    # Normalize inputs
    price_component = min(abs(price_change) * 2, 40)  # Max 40 points
    search_component = search_interest * 0.3  # Max 30 points
    volume_component = min(volume / 1000000 * 10, 20)  # Max 20 points
    sentiment_component = (sentiment + 1) * 5  # Max 10 points
    
    total_score = price_component + search_component + volume_component + sentiment_component
    
    return min(total_score, 100)

def format_currency(amount, currency='KES'):
    """
    Format amount as currency
    
    Args:
        amount: Amount to format
        currency: Currency symbol
        
    Returns:
        Formatted string
    """
    return f"{currency} {amount:,.2f}"

def format_percentage(value):
    """
    Format value as percentage
    
    Args:
        value: Decimal value (e.g., 0.052 for 5.2%)
        
    Returns:
        Formatted string
    """
    return f"{value:+.2f}%"

def get_sentiment_emoji(sentiment):
    """
    Get emoji for sentiment value
    
    Args:
        sentiment: Sentiment score (-1 to 1)
        
    Returns:
        Emoji string
    """
    if sentiment > 0.3:
        return "🚀 Very Bullish"
    elif sentiment > 0.1:
        return "📈 Bullish"
    elif sentiment > -0.1:
        return "➖ Neutral"
    elif sentiment > -0.3:
        return "📉 Bearish"
    else:
        return "🔻 Very Bearish"

def get_trend_category(trend_score):
    """
    Categorize trend score
    
    Args:
        trend_score: Score (0-100)
        
    Returns:
        Category string
    """
    if trend_score >= 75:
        return "🔥 Hot"
    elif trend_score >= 50:
        return "📈 Trending Up"
    elif trend_score >= 25:
        return "➖ Moderate"
    else:
        return "❄️ Cold"

def create_sample_nse_data():
    """
    Create sample NSE data for testing
    
    Returns:
        DataFrame with sample data
    """
    stocks = [
        {'ticker': 'SCOM', 'name': 'Safaricom', 'price': 15.20, 'change': 2.3, 'volume': 12500000},
        {'ticker': 'EQTY', 'name': 'Equity Bank', 'price': 52.00, 'change': 1.8, 'volume': 3200000},
        {'ticker': 'KCB', 'name': 'KCB Group', 'price': 38.50, 'change': -0.5, 'volume': 1800000},
        {'ticker': 'COOP', 'name': 'Co-operative Bank', 'price': 14.80, 'change': 0.8, 'volume': 2100000},
        {'ticker': 'EABL', 'name': 'EABL', 'price': 165.00, 'change': -1.2, 'volume': 580000},
        {'ticker': 'BAT', 'name': 'BAT Kenya', 'price': 420.00, 'change': 0.3, 'volume': 125000},
        {'ticker': 'SBIC', 'name': 'Stanbic Holdings', 'price': 98.50, 'change': 1.5, 'volume': 450000},
        {'ticker': 'ABSA', 'name': 'Absa Bank', 'price': 13.25, 'change': -0.8, 'volume': 1950000},
        {'ticker': 'DTK', 'name': 'DTB Kenya', 'price': 68.00, 'change': 2.1, 'volume': 320000},
        {'ticker': 'BAMB', 'name': 'Bamburi Cement', 'price': 42.75, 'change': -1.5, 'volume': 680000},
    ]
    
    return pd.DataFrame(stocks)

def get_date_range(days=7):
    """
    Get list of dates for the past N days
    
    Args:
        days: Number of days
        
    Returns:
        List of date strings
    """
    dates = []
    for i in range(days):
        date = datetime.now() - timedelta(days=i)
        dates.append(date.strftime('%Y-%m-%d'))
    return list(reversed(dates))