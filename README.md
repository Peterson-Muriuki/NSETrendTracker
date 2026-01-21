# NSE Trend Tracker

[![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Pandas](https://img.shields.io/badge/Pandas-2.1+-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Beautiful Soup](https://img.shields.io/badge/BeautifulSoup-Web%20Scraping-59b300)](https://www.crummy.com/software/BeautifulSoup/)
[![TextBlob](https://img.shields.io/badge/TextBlob-Sentiment%20Analysis-9b59b6)](https://textblob.readthedocs.io/)
[![Google Trends](https://img.shields.io/badge/Google-Trends-4285F4?logo=google&logoColor=white)](https://trends.google.com/)
[![Plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75?logo=plotly&logoColor=white)](https://plotly.com/)

**Daily Kenyan Stock Market Trends & Sentiment Analysis**

---

## 📋 Overview

NSE Trend Tracker is a web-based dashboard that analyzes the Nairobi Securities Exchange (NSE) using:
- 📊 **Real-time stock price scraping** from NSE website
- 🔍 **Google Trends analysis** for search interest in stocks
- 📰 **News sentiment analysis** from Kenyan business media
- 📈 **Interactive visualizations** with trend scores

Perfect for Kenyan investors who want data-driven insights on NSE stocks.

---

## ✨ Features

- 🎯 **Top Trending Stocks** - Ranked by price movement, search interest, and volume
- 📊 **Market Sentiment Dashboard** - Overall market mood from news analysis
- 🔍 **Individual Stock Analysis** - Detailed view with Google Trends correlation
- 📰 **Latest Business News** - Aggregated from top Kenyan sources
- 📈 **Historical Tracking** - Track trends over time
- 💾 **Data Export** - Download data as CSV

---

## 🚀 Quick Start

### Installation
```bash
# Clone repository
git clone https://github.com/Peterson-Muriuki/NSETrendTracker.git
cd NSETrendTracker

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('punkt'); nltk.download('brown')"
```

### Run Application
```bash
streamlit run src/app.py
```

Visit `http://localhost:8501` in your browser.

---

## 📁 Project Structure
```
NSETrendTracker/
├── data/              # Scraped data (not tracked)
├── src/
│   ├── app.py        # Main Streamlit app
│   ├── scraper.py    # NSE & news scraping
│   ├── analyzer.py   # Sentiment & trend analysis
│   └── utils.py      # Helper functions
├── assets/           # Images, logos
├── .streamlit/       # Streamlit config
├── requirements.txt  # Dependencies
└── README.md        # This file
```

---

## 🛠️ Tech Stack

- **Web Scraping:** BeautifulSoup4, Requests
- **Data Processing:** Pandas, NumPy
- **Sentiment Analysis:** TextBlob, NLTK
- **Trends Data:** pytrends (Google Trends API)
- **Visualization:** Plotly, Streamlit
- **Deployment:** Streamlit Cloud

---

## 📊 Data Sources

1. **NSE Stock Prices** - Scraped from nse.co.ke
2. **Google Trends** - Search interest for stock names in Kenya
3. **Business News** - Headlines from:
   - Business Daily Africa
   - The Standard (Business)
   - The Star (Business)

---

## 🎓 MSCFE Skills Demonstrated

- **M4: Alternative Data** - Google Trends, news sentiment, web scraping
- **M5: News Data & Sentiment Analysis** - TextBlob sentiment, TF-IDF
- **Data Engineering** - Automated data pipelines, ETL processes
- **Financial Analysis** - Trend scoring, market sentiment indicators

---

## 💰 Business Model

### Target Audience
- Kenyan retail investors
- Stock market enthusiasts
- Financial advisors
- Investment clubs

### Monetization Options
1. **Premium Newsletter** (KES 1,500/month)
   - Early access to trends
   - Detailed analysis reports
   - WhatsApp alerts
2. **Sponsored Content** - Broker partnerships
3. **Affiliate Commissions** - CDS account referrals

---

## Roadmap

- [x] Basic stock price scraping
- [x] Google Trends integration
- [x] Sentiment analysis
- [x] Streamlit dashboard
- [ ] Email newsletter automation
- [ ] WhatsApp bot integration
- [ ] Historical price charts
- [ ] Portfolio tracking
- [ ] Mobile app (React Native)

---

## 👨‍💻 Author

**Peterson Mutegi**  
MSCFE Student | Financial Engineering & Data Analytics

- 🔗 [LinkedIn](https://www.linkedin.com/in/peterson-muriuki)
- 💻 [GitHub](https://github.com/Peterson-Muriuki)

---

## 📄 License

MIT License - Feel free to use for learning and commercial purposes.

---

## ⚠️ Disclaimer

This tool is for informational and educational purposes only. It does not constitute financial advice. Always do your own research and consult with a qualified financial advisor before making investment decisions.

---

<div align="center">

**Built with ❤️ for Kenyan Investors**

⭐ Star this repo if you find it useful!

</div>