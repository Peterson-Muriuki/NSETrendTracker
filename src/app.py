"""
NSE Trend Tracker - Streamlit Dashboard
Daily Kenyan Stock Market Trends & Sentiment Analysis
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import time

# Import our modules
from scraper import NSEScraper, NewsScraper
from analyzer import SentimentAnalyzer, TrendAnalyzer, TrendScorer, analyze_market_data
from utils import (
    save_data, 
    load_data, 
    format_currency, 
    format_percentage,
    get_sentiment_emoji,
    get_trend_category
)

# Page configuration
st.set_page_config(
    page_title="NSE Trend Tracker",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
        margin: 0.5rem 0;
    }
    .trending-stock {
        background-color: #fff;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #ddd;
        margin: 0.5rem 0;
    }
    .positive {
        color: #28a745;
        font-weight: bold;
    }
    .negative {
        color: #dc3545;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'last_update' not in st.session_state:
    st.session_state.last_update = None
    st.session_state.market_data = None

# Header
st.markdown('<p class="main-header">📊 NSE Trend Tracker</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Daily Kenyan Stock Market Trends & Sentiment Analysis</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://via.placeholder.com/300x100/1f77b4/ffffff?text=NSE+Trend+Tracker", use_container_width=True)
    
    st.markdown("---")
    
    # Navigation
    page = st.radio(
        "Navigation",
        ["🏠 Dashboard", "📈 Trending Stocks", "📰 News & Sentiment", "ℹ️ About"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    # Data refresh section
    st.markdown("### 🔄 Data Controls")
    
    if st.button("🔄 Refresh Data", use_container_width=True):
        with st.spinner("Fetching latest data..."):
            # Scrape data
            nse_scraper = NSEScraper()
            news_scraper = NewsScraper()
            
            stocks_df = nse_scraper.scrape_nse_stocks()
            headlines = news_scraper.scrape_headlines()
            
            # Analyze
            market_data = analyze_market_data(stocks_df, headlines)
            
            # Save to session state
            st.session_state.market_data = market_data
            st.session_state.last_update = datetime.now()
            
            # Save to file
            save_data({
                'stocks': market_data['stocks'].to_dict('records'),
                'overall_sentiment': market_data['overall_sentiment'],
                'headlines': market_data['headlines'].to_dict('records'),
                'timestamp': str(market_data['timestamp'])
            }, 'latest_data.json')
            
            st.success("✅ Data refreshed successfully!")
            time.sleep(1)
            st.rerun()
    
    # Show last update time
    if st.session_state.last_update:
        time_ago = datetime.now() - st.session_state.last_update
        minutes_ago = int(time_ago.total_seconds() / 60)
        st.info(f"Last updated: {minutes_ago} min ago")
    else:
        st.warning("⚠️ No data loaded. Click refresh to start.")
    
    st.markdown("---")
    
    # Info section
    st.markdown("### 📊 Data Sources")
    st.markdown("""
    - **Stocks:** NSE Website
    - **Trends:** Google Trends
    - **News:** Business Daily, Standard
    """)
    
    st.markdown("---")
    
    st.markdown("### 👨‍💻 Developer")
    st.markdown("**Peterson Mutegi**")
    st.markdown("MSCFE Student")
    st.markdown("[LinkedIn](https://linkedin.com/in/peterson-muriuki) | [GitHub](https://github.com/Peterson-Muriuki)")

# Load data if not in session state
if st.session_state.market_data is None:
    # Try loading from file
    saved_data = load_data('latest_data.json')
    
    if saved_data:
        st.session_state.market_data = {
            'stocks': pd.DataFrame(saved_data['stocks']),
            'overall_sentiment': saved_data['overall_sentiment'],
            'headlines': pd.DataFrame(saved_data['headlines']),
            'timestamp': pd.Timestamp(saved_data['timestamp'])
        }
        st.session_state.last_update = pd.Timestamp(saved_data['timestamp'])

# Main content area
if st.session_state.market_data is None:
    st.warning("⚠️ No data available. Please click 'Refresh Data' in the sidebar to fetch the latest market data.")
    st.stop()

# Get data from session state
market_data = st.session_state.market_data
stocks_df = market_data['stocks']
overall_sentiment = market_data['overall_sentiment']
headlines_df = market_data['headlines']

# ============================================================================
# PAGE: DASHBOARD
# ============================================================================
if page == "🏠 Dashboard":
    
    # Key metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        gainers = len(stocks_df[stocks_df['change'] > 0])
        st.metric("📈 Gainers", gainers, f"{gainers/len(stocks_df)*100:.0f}%")
    
    with col2:
        losers = len(stocks_df[stocks_df['change'] < 0])
        st.metric("📉 Losers", losers, f"{losers/len(stocks_df)*100:.0f}%")
    
    with col3:
        avg_change = stocks_df['change'].mean()
        st.metric("Avg Change", f"{avg_change:+.2f}%", 
                 "📈" if avg_change > 0 else "📉")
    
    with col4:
        total_volume = stocks_df['volume'].sum()
        st.metric("Total Volume", f"{total_volume/1000000:.1f}M")
    
    st.markdown("---")
    
    # Market sentiment section
    st.markdown("## 🎯 Market Sentiment")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        sentiment_emoji = get_sentiment_emoji(overall_sentiment['polarity'])
        
        st.markdown(f"""
        <div class="metric-card">
            <h2 style="text-align: center; margin: 0;">{sentiment_emoji}</h2>
            <p style="text-align: center; font-size: 1.2rem; margin: 0.5rem 0;">
                {overall_sentiment['category']}
            </p>
            <p style="text-align: center; color: #666; margin: 0;">
                Polarity: {overall_sentiment['polarity']:.2f}
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Sentiment breakdown
        st.markdown("### News Breakdown")
        st.write(f"✅ Positive: {overall_sentiment['positive_count']}")
        st.write(f"➖ Neutral: {overall_sentiment['neutral_count']}")
        st.write(f"❌ Negative: {overall_sentiment['negative_count']}")
    
    with col2:
        # Sentiment distribution pie chart
        sentiment_counts = {
            'Positive': overall_sentiment['positive_count'],
            'Neutral': overall_sentiment['neutral_count'],
            'Negative': overall_sentiment['negative_count']
        }
        
        fig = go.Figure(data=[go.Pie(
            labels=list(sentiment_counts.keys()),
            values=list(sentiment_counts.values()),
            marker=dict(colors=['#28a745', '#6c757d', '#dc3545']),
            hole=0.4
        )])
        
        fig.update_layout(
            title="News Sentiment Distribution",
            height=300,
            showlegend=True
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Top trending stocks
    st.markdown("## 🔥 Top Trending Stocks")
    
    top_5 = stocks_df.head(5)
    
    for idx, stock in top_5.iterrows():
        col1, col2, col3, col4 = st.columns([3, 2, 2, 2])
        
        with col1:
            st.markdown(f"### {stock['name']} ({stock['ticker']})")
        
        with col2:
            change_class = "positive" if stock['change'] > 0 else "negative"
            st.markdown(f"<p class='{change_class}'>{format_currency(stock['price'])}</p>", 
                       unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"<p class='{change_class}'>{stock['change']:+.2f}%</p>", 
                       unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"{stock['trend_category']}")
        
        # Progress bar for trend score
        st.progress(int(stock['trend_score']) / 100)
        
        st.markdown("---")
    
    # Market overview table
    st.markdown("## 📊 Market Overview")
    
    display_df = stocks_df[['ticker', 'name', 'price', 'change', 'volume', 'search_interest', 'trend_score']].copy()
    display_df['price'] = display_df['price'].apply(lambda x: f"KES {x:.2f}")
    display_df['change'] = display_df['change'].apply(lambda x: f"{x:+.2f}%")
    display_df['volume'] = display_df['volume'].apply(lambda x: f"{x/1000000:.2f}M")
    display_df['search_interest'] = display_df['search_interest'].apply(lambda x: f"{x:.0f}/100")
    display_df['trend_score'] = display_df['trend_score'].apply(lambda x: f"{x:.1f}")
    
    display_df.columns = ['Ticker', 'Name', 'Price', 'Change', 'Volume', 'Search Interest', 'Trend Score']
    
    st.dataframe(display_df, use_container_width=True, hide_index=True)

# ============================================================================
# PAGE: TRENDING STOCKS
# ============================================================================
elif page == "📈 Trending Stocks":
    st.markdown("## 📈 Detailed Stock Analysis")
    
    # Stock selector
    selected_stock = st.selectbox(
        "Select a stock to analyze:",
        options=stocks_df['name'].tolist(),
        index=0
    )
    
    # Get selected stock data
    stock_data = stocks_df[stocks_df['name'] == selected_stock].iloc[0]
    
    # Stock header
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"### {stock_data['name']}")
        st.markdown(f"**Ticker:** {stock_data['ticker']}")
    
    with col2:
        change_class = "positive" if stock_data['change'] > 0 else "negative"
        st.markdown(f"### {format_currency(stock_data['price'])}")
        st.markdown(f"<p class='{change_class}' style='font-size: 1.5rem;'>{stock_data['change']:+.2f}%</p>", 
                   unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"### {stock_data['trend_category']}")
        st.markdown(f"**Score:** {stock_data['trend_score']:.1f}/100")
    
    st.markdown("---")
    
    # Metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Volume", f"{stock_data['volume']/1000000:.2f}M")
    
    with col2:
        st.metric("Search Interest", f"{stock_data['search_interest']:.0f}/100")
    
    with col3:
        sentiment_emoji = "📈" if stock_data['sentiment'] > 0 else "📉" if stock_data['sentiment'] < 0 else "➖"
        st.metric("Sentiment", f"{sentiment_emoji} {stock_data['sentiment']:.2f}")
    
    with col4:
        st.metric("Trend Score", f"{stock_data['trend_score']:.1f}")
    
    st.markdown("---")
    
    # Visualizations
    col1, col2 = st.columns(2)
    
    with col1:
        # Gauge chart for trend score
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=stock_data['trend_score'],
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': "Trend Score"},
            gauge={
                'axis': {'range': [None, 100]},
                'bar': {'color': "#1f77b4"},
                'steps': [
                    {'range': [0, 25], 'color': "lightgray"},
                    {'range': [25, 50], 'color': "lightyellow"},
                    {'range': [50, 75], 'color': "lightblue"},
                    {'range': [75, 100], 'color': "lightgreen"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 75
                }
            }
        ))
        
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Component breakdown
        components = {
            'Price Change': abs(stock_data['change']) * 3,
            'Search Interest': stock_data['search_interest'] * 0.4,
            'Volume': min((stock_data['volume'] / 1000000) * 2, 20),
            'Sentiment': (stock_data['sentiment'] + 1) * 5
        }
        
        fig = go.Figure([go.Bar(
            x=list(components.values()),
            y=list(components.keys()),
            orientation='h',
            marker=dict(color='#1f77b4')
        )])
        
        fig.update_layout(
            title="Score Components",
            xaxis_title="Points",
            yaxis_title="",
            height=300
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Related news
    st.markdown("### 📰 Related News")
    
    # Filter headlines mentioning this stock
    related_news = headlines_df[
        headlines_df['title'].str.contains(stock_data['name'], case=False, na=False)
    ]
    
    if len(related_news) > 0:
        for idx, news in related_news.iterrows():
            sentiment_color = "positive" if news['polarity'] > 0.1 else "negative" if news['polarity'] < -0.1 else ""
            
            st.markdown(f"""
            <div class="trending-stock">
                <h4>{news['title']}</h4>
                <p><strong>Source:</strong> {news['source']} | <strong>Date:</strong> {news['date']}</p>
                <p class="{sentiment_color}"><strong>Sentiment:</strong> {news['category']} ({news['polarity']:.2f})</p>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info(f"No recent news found mentioning {stock_data['name']}")
    
    st.markdown("---")
    
    # Comparison with other stocks
    st.markdown("### 📊 Compare with Other Stocks")
    
    comparison_stocks = st.multiselect(
        "Select stocks to compare:",
        options=[s for s in stocks_df['name'].tolist() if s != selected_stock],
        default=stocks_df['name'].tolist()[1:3] if len(stocks_df) > 2 else []
    )
    
    if comparison_stocks:
        compare_data = stocks_df[stocks_df['name'].isin([selected_stock] + comparison_stocks)]
        
        fig = go.Figure()
        
        for metric in ['change', 'search_interest', 'trend_score']:
            fig.add_trace(go.Bar(
                name=metric.replace('_', ' ').title(),
                x=compare_data['name'],
                y=compare_data[metric]
            ))
        
        fig.update_layout(
            barmode='group',
            title="Stock Comparison",
            xaxis_title="Stock",
            yaxis_title="Value",
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)

# ============================================================================
# PAGE: NEWS & SENTIMENT
# ============================================================================
elif page == "📰 News & Sentiment":
    st.markdown("## 📰 Latest Business News & Sentiment Analysis")
    
    # Overall sentiment card
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(
            "Overall Sentiment",
            overall_sentiment['category'],
            f"{overall_sentiment['polarity']:.2f}"
        )
    
    with col2:
        st.metric(
            "Positive News",
            overall_sentiment['positive_count'],
            f"{overall_sentiment['positive_count']/overall_sentiment['total_headlines']*100:.0f}%"
        )
    
    with col3:
        st.metric(
            "Negative News",
            overall_sentiment['negative_count'],
            f"{overall_sentiment['negative_count']/overall_sentiment['total_headlines']*100:.0f}%"
        )
    
    st.markdown("---")
    
    # Sentiment over time (simulated)
    st.markdown("### 📈 Sentiment Trend")
    
    # Create sample time series data
    dates = pd.date_range(end=datetime.now(), periods=7, freq='D')
    sentiment_history = pd.DataFrame({
        'date': dates,
        'sentiment': np.random.uniform(-0.3, 0.5, 7)
    })
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=sentiment_history['date'],
        y=sentiment_history['sentiment'],
        mode='lines+markers',
        name='Sentiment',
        line=dict(color='#1f77b4', width=3),
        marker=dict(size=8)
    ))
    
    fig.add_hline(y=0, line_dash="dash", line_color="gray", annotation_text="Neutral")
    
    fig.update_layout(
        title="7-Day Sentiment Trend",
        xaxis_title="Date",
        yaxis_title="Sentiment Score",
        height=400,
        hovermode='x'
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # News headlines
    st.markdown("### 📋 Latest Headlines")
    
    # Filter options
    col1, col2 = st.columns(2)
    
    with col1:
        sentiment_filter = st.selectbox(
            "Filter by sentiment:",
            options=['All', 'Positive', 'Neutral', 'Negative', 'Very Positive', 'Very Negative']
        )
    
    with col2:
        source_filter = st.multiselect(
            "Filter by source:",
            options=headlines_df['source'].unique().tolist(),
            default=headlines_df['source'].unique().tolist()
        )
    
    # Apply filters
    filtered_headlines = headlines_df.copy()
    
    if sentiment_filter != 'All':
        filtered_headlines = filtered_headlines[filtered_headlines['category'] == sentiment_filter]
    
    if source_filter:
        filtered_headlines = filtered_headlines[filtered_headlines['source'].isin(source_filter)]
    
    # Display headlines
    for idx, news in filtered_headlines.iterrows():
        sentiment_class = "positive" if news['polarity'] > 0.1 else "negative" if news['polarity'] < -0.1 else ""
        
        st.markdown(f"""
        <div class="trending-stock">
            <h3>{news['title']}</h3>
            <p><strong>Source:</strong> {news['source']} | <strong>Date:</strong> {news['date']}</p>
            <p class="{sentiment_class}">
                <strong>Sentiment:</strong> {news['category']} 
                | <strong>Polarity:</strong> {news['polarity']:.2f} 
                | <strong>Subjectivity:</strong> {news['subjectivity']:.2f}
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    if len(filtered_headlines) == 0:
        st.info("No headlines match your filters.")

# ============================================================================
# PAGE: ABOUT
# ============================================================================
else:  # About page
    st.markdown("## ℹ️ About NSE Trend Tracker")
    
    st.markdown("""
    ### 🎯 Purpose
    
    NSE Trend Tracker is a data-driven dashboard that helps Kenyan investors make informed decisions by:
    - **Tracking real-time stock movements** on the Nairobi Securities Exchange
    - **Analyzing Google search trends** to identify investor interest
    - **Assessing market sentiment** through news analysis
    - **Scoring stocks** with a composite trending algorithm
    
    ---
    
    ### 📊 How It Works
    
    **1. Data Collection**
    - Scrapes NSE website for stock prices and volumes
    - Fetches Google Trends search interest for each stock
    - Collects business news from top Kenyan sources
    
    **2. Sentiment Analysis**
    - Uses Natural Language Processing (NLP) to analyze news headlines
    - Calculates overall market sentiment
    - Identifies positive/negative/neutral trends
    
    **3. Trend Scoring**
    - Combines price movement, search interest, volume, and sentiment
    - Generates composite trend score (0-100)
    - Ranks stocks by trending potential
    
    ---
    
    ### 🛠️ Tech Stack
    
    - **Frontend:** Streamlit
    - **Web Scraping:** BeautifulSoup, Requests
    - **Data Processing:** Pandas, NumPy
    - **NLP:** TextBlob, NLTK
    - **Trends:** pytrends (Google Trends API)
    - **Visualization:** Plotly
    
    ---
    
    ### 🎓 MSCFE Project
    
    This project demonstrates skills from:
    - **M4: Alternative Data** - Google Trends, web scraping, sentiment analysis
    - **M5: News Data & Sentiment** - NLP, TextBlob, headline analysis
    - **Data Engineering** - ETL pipelines, data aggregation
    
    ---
    
    ### 💰 Potential Applications
    
    **For Individual Investors:**
    - Discover trending stocks before they peak
    - Gauge market sentiment before making trades
    - Stay informed with aggregated news
    
    **For Financial Advisors:**
    - Share data-driven insights with clients
    - Monitor multiple stocks efficiently
    - Track sentiment shifts
    
    **For Traders:**
    - Identify momentum opportunities
    - Confirm technical signals with sentiment
    - Spot potential reversals
    
    ---
    
    ### 🚀 Future Features
    
    - [ ] Email/WhatsApp daily alerts
    - [ ] Historical price charts
    - [ ] Portfolio tracking
    - [ ] Technical indicators (RSI, MACD)
    - [ ] Mobile app
    - [ ] Subscription tiers (free/premium)
    
    ---
    
    ### 👨‍💻 Developer
    
    **Peterson Mutegi**  
    Master of Science in Financial Engineering (MSCFE)
    
    - 🔗 [LinkedIn](https://www.linkedin.com/in/peterson-muriuki)
    - 💻 [GitHub](https://github.com/Peterson-Muriuki)
    - 📧 Email: [your-email@example.com]
    
    ---
    
    ### ⚠️ Disclaimer
    
    This tool is for **informational and educational purposes only**. It does **not constitute financial advice**.
    
    - Always conduct your own research
    - Consult a licensed financial advisor before investing
    - Past performance does not guarantee future results
    - The developer is not responsible for any investment losses
    
    ---
    
    ### 📄 License & Data Sources
    
    **License:** MIT License - Free to use and modify
    
    **Data Sources:**
    - Stock prices: NSE Website (nse.co.ke)
    - Search trends: Google Trends (publicly available)
    - News: Business Daily Africa, The Standard (publicly available headlines)
    
    **Note:** This project scrapes publicly available data for educational purposes. 
    Always respect robots.txt and terms of service.
    
    ---
    
    <div style="text-align: center; margin-top: 3rem;">
        <h3>Built with ❤️ for Kenyan Investors</h3>
        <p>⭐ Star this project on GitHub if you find it useful!</p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem 0;'>
    <p>NSE Trend Tracker © 2025 | MSCFE Portfolio Project | Peterson Mutegi</p>
    <p><small>Data updated: {}</small></p>
</div>
""".format(st.session_state.last_update.strftime('%Y-%m-%d %H:%M:%S') if st.session_state.last_update else 'Never'), 
unsafe_allow_html=True)