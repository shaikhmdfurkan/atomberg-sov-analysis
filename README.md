# Atomberg Share of Voice Analyzer

AI agent that analyzes brand perception across YouTube search results for "smart fan".

## Features

- YouTube Data API integration
- Brand mention detection
- Sentiment analysis using TextBlob
- Share of Voice metrics calculation
- Automated recommendation generation
- Data visualization with Matplotlib/Seaborn

## Installation

1. Clone this repository
2. Create virtual environment: `python -m venv venv`
3. Activate environment: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux)
4. Install dependencies: `pip install -r requirements.txt`

## Usage

1. Get YouTube API key from Google Cloud Console
2. Add API key to `.env` file: `YOUTUBE_API_KEY=your_key_here`
3. Run data collection: `python sov_analysis.py`
4. Run analysis: `python analysis.py`

## Sample Results

Based on analysis of 50 videos and 1,484 comments:
- Atomberg Mentions SoV: 60.0%
- Engagement SoV: 44.0%
- Positive Sentiment: 29.2%
- Composite Score: 46.7%

## File Structure

- `sov_analysis.py` - Data collection from YouTube API
- `analysis.py` - Analysis and recommendation engine
- `video_results.csv` - Sample video data
- `comments.csv` - Sample comment data
- `requirements.txt` - Project dependencies

## Note

Add your own YouTube API key in `.env` file for full functionality. Sample data included for demonstration.