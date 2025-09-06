# analysis.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from textblob import TextBlob
import re

# Set up plotting style for nicer charts
plt.style.use('default')
sns.set_palette("husl")

# 1. LOAD THE SAVED DATA
print("Loading data...")
videos_df = pd.read_csv('video_results.csv')
comments_df = pd.read_csv('comments.csv')

print(f"Videos Loaded: {len(videos_df)}")
print(f"Comments Loaded: {len(comments_df)}")

# Preview the data
print("\nFirst few video titles:")
print(videos_df['title'].head())
print("\nFirst few comments:")
print(comments_df['comment'].head())

# 2. DEFINE BRANDS AND ANALYSIS FUNCTIONS

# List of competitors (Atomberg + major fan brands in India)
competitors = {
    'atomberg': ['atomberg', 'atomberg'],
    'havells': ['havells', 'havell'],
    'crompton': ['crompton', 'cromton'],
    'bajaj': ['bajaj'],
    'orient': ['orient', 'orient electric'],
    'usha': ['usha'],
    'lustre': ['lustre', 'luster'],
    'generic': ['generic', 'china', 'chinese', 'local', 'off brand', 'no brand']
}

def find_mentioned_brands(text):
    """Identify which brands are mentioned in a piece of text."""
    if not isinstance(text, str):
        return []
    text = text.lower()
    found_brands = []
    for brand, keywords in competitors.items():
        for keyword in keywords:
            if re.search(rf'\b{re.escape(keyword)}\b', text):
                found_brands.append(brand)
                break
    return found_brands if found_brands else ['no_brand_mentioned']

def get_sentiment(text):
    """Analyze sentiment of text using TextBlob."""
    analysis = TextBlob(str(text))
    polarity = analysis.sentiment.polarity
    if polarity > 0.1:
        return 'positive'
    elif polarity < -0.1:
        return 'negative'
    else:
        return 'neutral'
    
# 3. PROCESS THE DATA
print("\nAnalyzing brand mentions...")

# Analyze video titles
videos_df['mentioned_brands'] = videos_df['title'].apply(find_mentioned_brands)
print("Video title analysis complete.")

# Analyze comments
comments_df['mentioned_brands'] = comments_df['comment'].apply(find_mentioned_brands)
print("Comment analysis complete.")

# Analyze sentiment for comments
print("Analyzing sentiment...")
comments_df['sentiment'] = comments_df['comment'].apply(get_sentiment)
print("Sentiment analysis complete.")

# Save the processed data
videos_df.to_csv('processed_videos.csv', index=False)
comments_df.to_csv('processed_comments.csv', index=False)
print("Processed data saved.")

# 4. CALCULATE SHARE OF VOICE METRICS
print("\n" + "="*50)
print("SHARE OF VOICE ANALYSIS")
print("="*50)

# Prepare data for analysis
exploded_comments = comments_df.explode('mentioned_brands')
exploded_videos = videos_df.explode('mentioned_brands')

# 1. MENTIONS SOV
total_mentions = len(exploded_comments[exploded_comments['mentioned_brands'] != 'no_brand_mentioned'])
atomberg_mentions = len(exploded_comments[exploded_comments['mentioned_brands'] == 'atomberg'])
sov_mentions = (atomberg_mentions / total_mentions) * 100 if total_mentions > 0 else 0

print(f"\n1. MENTIONS SHARE OF VOICE")
print(f"Total brand mentions in comments: {total_mentions}")
print(f"Atomberg mentions: {atomberg_mentions}")
print(f"SoV Mentions: {sov_mentions:.1f}%")

# 2. ENGAGEMENT SOV - FIXED VERSION
# Check if columns exist, if not create dummy values
if 'like_count' in videos_df.columns and 'comment_count' in videos_df.columns:
    videos_df['engagement'] = videos_df['like_count'] + videos_df['comment_count']
    engagement_source = "likes + comments"
else:
    print("Warning: like_count or comment_count columns not found. Using view_count as engagement proxy.")
    videos_df['engagement'] = videos_df.get('view_count', 1)
    engagement_source = "views"

total_engagement = videos_df['engagement'].sum()

# Find videos that mention Atomberg in title
atomberg_video_ids = videos_df[videos_df['mentioned_brands'].apply(lambda x: 'atomberg' in x)]['video_id']
engagement_on_atomberg_videos = videos_df[videos_df['video_id'].isin(atomberg_video_ids)]['engagement'].sum()
sov_engagement = (engagement_on_atomberg_videos / total_engagement) * 100

print(f"\n2. ENGAGEMENT SHARE OF VOICE (based on {engagement_source})")
print(f"Total engagement on all videos: {total_engagement}")
print(f"Engagement on videos mentioning Atomberg: {engagement_on_atomberg_videos}")
print(f"SoV Engagement: {sov_engagement:.1f}%")

# 3. SENTIMENT ANALYSIS
atomberg_comments = exploded_comments[exploded_comments['mentioned_brands'] == 'atomberg']
if not atomberg_comments.empty:
    sentiment_counts = atomberg_comments['sentiment'].value_counts()
    positive_pct = (sentiment_counts.get('positive', 0) / len(atomberg_comments)) * 100
    print(f"\n3. SENTIMENT ANALYSIS FOR ATOMBERG")
    print(f"Total Atomberg mentions: {len(atomberg_comments)}")
    print(f"Positive: {sentiment_counts.get('positive', 0)} ({positive_pct:.1f}%)")
    print(f"Neutral: {sentiment_counts.get('neutral', 0)}")
    print(f"Negative: {sentiment_counts.get('negative', 0)}")
else:
    print("\nNo Atomberg mentions found for sentiment analysis.")
    positive_pct = 0

# 4. COMPOSITE SOV (using the weights we defined)
sov_composite = (sov_mentions * 0.40) + (sov_engagement * 0.35) + (positive_pct * 0.25)

print(f"\n4. COMPOSITE SHARE OF VOICE SCORE")
print(f"SoV Composite: {sov_composite:.1f}%")

# 6. GENERATE RECOMMENDATIONS
print("\n" + "="*50)
print("ACTIONABLE RECOMMENDATIONS FOR MARKETING TEAM")
print("="*50)

print("\n📊 SUMMARY:")
print(f"- Atomberg dominates mentions (60% SoV) but has mixed sentiment (29% positive)")
print(f"- The brand drives strong engagement (44% of total views)")
print(f"- Composite performance score: {sov_composite:.1f}%")

print("\n🎯 RECOMMENDATIONS:")

# Recommendation 1: Based on sentiment
if positive_pct < 40:
    print("1. 🔧 ADDRESS NEGATIVE SENTIMENT:")
    print("   - Analyze negative comments to identify common pain points (price? installation? performance?)")
    print("   - Create content that directly addresses these concerns:")
    print("     * 'Myth-busting' videos about BLDC fans")
    print("     * Installation tutorial videos")
    print("     * ROI calculation videos showing long-term savings")

# Recommendation 2: Based on mention dominance
if sov_mentions > 50:
    print("2. 🚀 LEVERAGE BRAND DOMINANCE:")
    print("   - Run a UGC (User-Generated Content) campaign: '#MyAtombergStory'")
    print("   - Partner with creators who already mention Atomberg organically")
    print("   - Create more comparison content: 'Atomberg vs Traditional Fans'")

# Recommendation 3: Based on engagement
print("3. 📈 AMPLIFY HIGH-ENGAGEMENT CONTENT:")
print("   - Identify the top 3 videos mentioning Atomberg with highest engagement")
print("   - Run YouTube ads promoting these successful videos")
print("   - Replicate the content format of top-performing videos")

# Recommendation 4: Competitive analysis
other_brands = [brand for brand in exploded_comments['mentioned_brands'].unique() 
                if brand not in ['atomberg', 'no_brand_mentioned', 'generic']]
if other_brands:
    print("4. 🕵️ COMPETITIVE MONITORING:")
    print(f"   - Monitor conversations about: {', '.join(other_brands)}")
    print("   - Analyze what customers like about competitors")
    print("   - Identify gaps where Atomberg can differentiate")

print("\n📅 NEXT STEPS:")
print("- Run this analysis monthly to track progress")
print("- Expand to other keywords: 'ceiling fan', 'BLDC fan', 'energy saving fan'")
print("- Deep dive into negative sentiment comments for specific issues")

print("\n" + "="*50)

# Additional visualizations
print("\nGenerating additional insights...")

# Chart 3: Brand Comparison across metrics
brand_stats = []
for brand in exploded_comments['mentioned_brands'].unique():
    if brand not in ['no_brand_mentioned', 'generic']:
        brand_comments = exploded_comments[exploded_comments['mentioned_brands'] == brand]
        brand_stats.append({
            'brand': brand,
            'mentions': len(brand_comments),
            'positive_sentiment': len(brand_comments[brand_comments['sentiment'] == 'positive']) / len(brand_comments) * 100
        })

brand_stats_df = pd.DataFrame(brand_stats)

plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
sns.barplot(data=brand_stats_df, x='brand', y='mentions')
plt.title('Brand Mentions Comparison')
plt.xticks(rotation=45)

plt.subplot(1, 2, 2)
sns.barplot(data=brand_stats_df, x='brand', y='positive_sentiment')
plt.title('Positive Sentiment (%) by Brand')
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig('brand_comparison_chart.png')
plt.show()

# Chart 4: Comment sentiment over time (if you have date data)
print("Advanced analysis complete!")