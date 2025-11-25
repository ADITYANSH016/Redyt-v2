import os
from googleapiclient.discovery import build
from dotenv import load_dotenv

load_dotenv()
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

def search_youtube(query: str, max_results: int = 3):
    """
    Search YouTube for videos related to a query.
    Returns list of {title, link, channel, thumbnail}.
    """
    try:
        youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)
        req = youtube.search().list(
            q=query, part="snippet", type="video", maxResults=max_results
        )
        res = req.execute()
        out = []
        for item in res.get("items", []):
            vid = item["id"]["videoId"]
            sn = item["snippet"]
            out.append(
                {
                    "video_id": vid,
                    "title": sn.get("title"),
                    "thumbnail": sn["thumbnails"]["high"]["url"],
                    "channel": sn["channelTitle"],
                    "link": f"https://youtube.com/watch?v={vid}",
                }
            )
        return out
    except Exception as e:
        print("⚠️ YouTube fetch error:", e)
        return []
