# sov_analysis.py
import os
import pandas as pd
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from dotenv import load_dotenv

# 1. Load the API key from the .env file
load_dotenv()
API_KEY = os.getenv('YOUTUBE_API_KEY') # This reads the key

# 2. Initialize the YouTube API client
youtube = build('youtube', 'v3', developerKey=API_KEY)

print("Libraries imported and API client built successfully!")
print(f"API Key loaded: {API_KEY is not None}") # Should print 'True'

# --- Add this Function ---
def search_videos(keyword, max_results=5): # Start with SMALL number for testing!
    print(f"Searching for '{keyword}'...")
    search_response = youtube.search().list(
        q=keyword,
        part='id,snippet',
        maxResults=max_results,
        type='video',
        relevanceLanguage='en'
    ).execute()

    video_ids = []
    video_data = []
    for item in search_response['items']:
        video_id = item['id']['videoId']
        video_ids.append(video_id)
        video_data.append({
            'video_id': video_id,
            'title': item['snippet']['title'],
            'channel': item['snippet']['channelTitle']
        })
    return pd.DataFrame(video_data)

# --- Add this to run the test ---
print("\nTesting YouTube Search...")
test_df = search_videos("smart fan", 5) # Get just 5 results for testing
print(test_df[['video_id', 'title']]) # Print the results

# --- Add this Function ---
def get_video_comments(video_id, max_comments=10): # Get just 10 for testing!
    comments = []
    try:
        request = youtube.commentThreads().list(
            part="snippet",
            videoId=video_id,
            textFormat="plainText",
            maxResults=min(100, max_comments)
        )
        results = request.execute()
        for item in results["items"]:
            comment_text = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
            comments.append(comment_text)
        print(f"Fetched {len(comments)} comments for video {video_id}")

    except HttpError as e:
        # Many videos have comments disabled
        if e.resp.status == 403:
            print(f"Comments are disabled on video {video_id}. Skipping.")
        else:
            print(f"An HTTP error {e.resp.status} occurred: {e._get_reason()}")
    return comments

# --- Add this to run the test ---
# --- MAIN EXECUTION FOR DATA COLLECTION ---
if __name__ == "__main__":
    # 1. Search for videos
    print("Starting full data collection for 'smart fan'...")
    videos_df = search_videos("smart fan", 50) # Now get the full 50
    print(f"Found {len(videos_df)} videos.")

    # 2. Get comments for each video
    all_comments = []
    for index, row in videos_df.iterrows():
        vid = row['video_id']
        comments = get_video_comments(vid, 100) # Aim for 100 comments per video
        for comment in comments:
            all_comments.append({'video_id': vid, 'comment': comment})

    # 3. Create DataFrames and save them to CSV files
    comments_df = pd.DataFrame(all_comments)

    # Save the data so we don't have to call the API again and again
    videos_df.to_csv('video_results.csv', index=False)
    comments_df.to_csv('comments.csv', index=False)

    print("Data collection complete!")
    print(f"Videos saved: {len(videos_df)}")
    print(f"Comments saved: {len(comments_df)}")