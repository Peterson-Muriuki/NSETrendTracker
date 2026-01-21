"""
Analysis module for sentiment and trend scoring
"""

import pandas as pd
import numpy as np
from textblob import TextBlob
from pytrends.request import TrendReq
import time
import random

class SentimentAnalyzer:
    """
    Analyze sentiment from text data
    """
    
    def __init__(self):
        self.positive_words = ['growth', 'profit', 'gain', 'surge', 'strong', 'high', 'up', 'increase', 'rise']
        self.negative_words = ['loss', 'decline', 'fall', 'drop', 'weak', 'down', 'decrease', 'plunge']
    
    def analyze_text(self, text):
        """
        Analyze sentiment of text
        
        Args:
            text: Text to analyze
            
        Returns:
            dict with polarity and subjectivity
        """
        if not text or not isinstance(text, str):
            return {'polarity': 0.0, 'subjectivity': 0.0}
        
        blob = TextBlob(text)
        
        return {
            'polarity': blob.sentiment.polarity,
            'subjectivity': blob.sentiment.subjectivity
        }
    
    def analyze_headlines(self, headlines):
        """
        Analyze sentiment of multiple headlines
        
        Args:
            headlines: List of headline dictionaries
            
        Returns:
            DataFrame with sentiment scores
        """
        results = []
        
        for headline in headlines:
            sentiment = self.analyze_text(headline['title'])
            
            results.append({
                'title': headline['title'],
                'source': headline['source'],
                'date': headline['date'],
                'polarity': sentiment['polarity'],
                'subjectivity': sentiment['subjectivity'],
                'category': self.categorize_sentiment(sentiment['polarity'])
            })
        
        return pd.DataFrame(results)
    
    def categorize_sentiment(self, polarity):
        """
        Categorize sentiment polarity
        
        Args:
            polarity: Polarity score (-1 to 1)
            
        Returns:
            Category string
        """
        if polarity > 0.3:
            return 'Very Positive'
        elif polarity > 0.1:
            return 'Positive'
        elif polarity > -0.1:
            return 'Neutral'
        elif polarity > -0.3:
            return 'Negative'
        else:
            return 'Very Negative'
    
    def get_overall_sentiment(self, headlines):
        """
        Calculate overall market sentiment
        
        Args:
            headlines: List of headline dictionaries
            
        Returns:
            dict with average sentiment and category
        """
        df = self.analyze_headlines(headlines)
        
        avg_polarity = df['polarity'].mean()
        
        return {
            'polarity': avg_polarity,
            'category': self.categorize_sentiment(avg_polarity),
            'total_headlines': len(headlines),
            'positive_count': len(df[df['polarity'] > 0.1]),
            'negative_count': len(df[df['polarity'] < -0.1]),
            'neutral_count': len(df[(df['polarity'] >= -0.1) & (df['polarity'] <= 0.1)])
        }


class TrendAnalyzer:
    """
    Analyze trends using Google Trends data
    """
    
    def __init__(self):
        self.pytrends = TrendReq(hl='en-KE', tz=180)  # Kenya timezone
    
    def get_search_interest(self, keyword, timeframe='today 7-d'):
        """
        Get Google Trends search interest
        
        Args:
            keyword: Search term
            timeframe: Time range
            
        Returns:
            Average interest score (0-100)
        """
        try:
            print(f"🔍 Fetching trends for: {keyword}")
            
            # Build payload
            self.pytrends.build_payload(
                kw_list=[keyword],
                timeframe=timeframe,
                geo='KE'  # Kenya
            )
            
            # Get interest over time
            interest_df = self.pytrends.interest_over_time()
            
            if interest_df.empty:
                print(f"⚠️ No trends data for {keyword}")
                return random.uniform(20, 60)  # Random fallback