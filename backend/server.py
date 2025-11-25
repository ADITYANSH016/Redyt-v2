from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import sqlite3, os, time

from reddit_collector import collect_reddit_posts
from ai_extractor import extract_from_comments
# from embed_ranker import rank_candidates_by_query
from youtube_fetcher import search_youtube
from reasoning_engine import generate_reason

load_dotenv()
app = FastAPI(title="Redyt v2 API")

# FIXED CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DB = "db_cache.sqlite"


class SearchRequest(BaseModel):
    query: str


def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS cache (
            query TEXT PRIMARY KEY,
            response TEXT,
            ts REAL
        )
    """)
    conn.commit()
    conn.close()


init_db()


@app.get("/")
def root():
    return {"message": "Redyt v2 API is live ✅"}


@app.post("/get-recommendations")
def get_recommendations(req: SearchRequest):
    q = req.query.strip()

    # ---------------------------
    # Check Cache
    # ---------------------------
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT response, ts FROM cache WHERE query=?", (q,))
    row = c.fetchone()

    if row and time.time() - row[1] < 3600:  # 1-hour cache
        return {"query": q, "cached": True, "results": eval(row[0])}

    # ---------------------------
    # Collect Reddit Posts
    # ---------------------------
    reddit_posts = collect_reddit_posts(q)

    # ---------------------------
    # AI Extraction (Gemini)
    # ---------------------------
    extracted_entities = extract_from_comments(
        q, reddit_posts, max_entities=8
    )

    # ---------------------------
    # NO EMBEDDING RANKER
    # Just use extracted list directly
    # ---------------------------
    ranked = extracted_entities  # simple fallback logic

    # ---------------------------
    # Build Final Response
    # ---------------------------
    final_results = []

    for item in ranked:
        name = item.get("name")
        why = item.get("why")
        example_comment = item.get("example_comment")

        # Search YT using both "name + query" or fallback
        yt_videos = (
            search_youtube(f"{name} {q}", max_results=2)
            or search_youtube(name, max_results=1)
        )

        if not yt_videos:
            continue

        for vid in yt_videos:
            # AI generates final explanation
            final_reason = generate_reason(
                q, name, why, example_comment, vid["title"]
            )

            final_results.append(
                {
                    "recommendation_name": name,
                    "why": why,
                    "reddit_comment": example_comment,
                    "reddit_subreddit": item.get("subreddit"),
                    "reddit_comment_score": item.get("score"),
                    "reddit_comment_link": item.get("comment_link"),
                    "youtube_title": vid["title"],
                    "youtube_thumbnail": vid["thumbnail"],
                    "youtube_link": vid["link"],
                    "final_reason": final_reason,
                }
            )

    # ---------------------------
    # Cache Save
    # ---------------------------
    c.execute(
        "INSERT OR REPLACE INTO cache (query, response, ts) VALUES (?, ?, ?)",
        (q, str(final_results), time.time()),
    )
    conn.commit()
    conn.close()

    return {"query": q, "cached": False, "results": final_results}
