import os
import google.generativeai as genai

from dotenv import load_dotenv

load_dotenv()

GEMINI_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_KEY:
    genai.configure(api_key=GEMINI_KEY)
else:
    print("⚠️ Gemini API key missing")

# Gemini model
model = genai.GenerativeModel("gemini-1.5-flash")


def call_gemini_extract(prompt: str):
    """
    Calls Gemini to extract structured recommendations.
    """
    try:
        response = model.generate_content(prompt)
        return eval(response.text)
    except Exception as e:
        print("Gemini extract failed:", e)
        return []


def extract_from_comments(query: str, posts: list, max_entities=10):
    """
    Takes Reddit collector result and extracts entities using Gemini.
    ALSO attaches real Reddit permalink + subreddit + user.
    """
    comments = []
    for post in posts:
        for c in post.get("comments", []):
            comments.append(
                {
                    "body": c.get("body"),
                    "score": c.get("score"),
                    "subreddit": post.get("subreddit"),
                    "post_id": post.get("post_id"),
                    "post_title": post.get("title"),
                    "comment_id": c.get("id"),
                    "user": c.get("author"),
                    "permalink": f"https://reddit.com{c.get('permalink', '')}",
                }
            )

    # Build Gemini prompt
    prompt_text = f"""
Extract up to {max_entities} entities or resources recommended for the query: "{query}".
Return a list of dicts using this EXACT format:

{{
    "name": str,
    "type": str,
    "why": str,
    "example_comment": str
}}
"""

    extracted = call_gemini_extract(prompt_text)

    # If Gemini extraction succeeded, attach Reddit metadata
    if extracted:
        if comments:
            # Select highest-scoring comment to attach to each Gemini entity
            top = max(comments, key=lambda x: x["score"])

            for item in extracted:
                item["reddit_subreddit"] = top.get("subreddit")
                item["reddit_user"] = top.get("user")
                item["reddit_comment"] = top.get("body")
                item["reddit_comment_score"] = top.get("score")
                perma = top.get("permalink")
                if perma:
                 item["reddit_comment_link"] = perma
                else:
                 item["reddit_comment_link"] = f"https://reddit.com/r/{top.get('subreddit')}/comments/{top.get('post_id')}/"


        return extracted

    # FALLBACK: if Gemini failed, manually build from comments
    fallback = []
    for c in comments:
        body = c.get("body") or ""
        first_words = body.split()
        if not first_words:
            continue

        name = first_words[0]  # basic guess for resource name

        fallback.append(
            {
                "name": name,
                "type": "unknown",
                "why": f"Highly upvoted in r/{c.get('subreddit')}",
                "example_comment": body[:300],

                # NEW: Reddit metadata passed correctly ↓↓↓
                "reddit_subreddit": c.get("subreddit"),
                "reddit_user": c.get("user"),
                "reddit_comment": c.get("body"),
                "reddit_comment_score": c.get("score"),
                "reddit_comment_link": c.get("permalink"),
            }
        )

    return fallback[:max_entities]
