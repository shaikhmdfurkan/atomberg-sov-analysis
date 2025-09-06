# Atomberg Share of Voice Analyzer

An AI-powered marketing intelligence tool that analyzes brand perception and market share across YouTube search results.

## 📊 Overview

This tool automates the analysis of Atomberg's Share of Voice (SoV) by:
- Searching YouTube for relevant keywords ("smart fan")
- Analyzing top 50 videos and their comments
- Calculating multi-dimensional SoV metrics
- Generating actionable marketing recommendations

## 🚀 Features

- **YouTube Data API Integration** - Automated data collection
- **Brand Mention Detection** - Identifies Atomberg vs competitors
- **Sentiment Analysis** - Classifies positive/neutral/negative sentiment
- **Composite SoV Scoring** - (Mentions 40% + Engagement 35% + Sentiment 25%)
- **Automated Recommendations** - Data-driven marketing insights
- **Data Visualization** - Professional charts and graphs

## 📈 Sample Results

Based on analysis of 50 videos and 1,484 comments for "smart fan":
- **Atomberg Mentions SoV:** 60.0%
- **Engagement SoV:** 44.0%
- **Positive Sentiment:** 29.2%
- **Composite SoV Score:** 46.7%

![Brand Mentions Chart](brand_comparison_chart.png)

## 🛠️ Installation & Usage

### Prerequisites
- Python 3.8+
- YouTube Data API v3 key

### Quick Start
```bash
# 1. Clone repository
git clone https://github.com/your-username/atomberg-sov-analysis.git

# 2. Setup environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# OR
venv\Scripts\activate     # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Add YouTube API key
echo "YOUTUBE_API_KEY=your_key_here" > .env

# 5. Run analysis (uses included sample data)
python analysis.py
