import os
import praw
from dotenv import load_dotenv
from typing import List, Dict

load_dotenv()

REDDIT_CLIENT_ID = os.getenv("REDDIT_CLIENT_ID")
REDDIT_CLIENT_SECRET = os.getenv("REDDIT_CLIENT_SECRET")
REDDIT_USER_AGENT = os.getenv("REDDIT_USER_AGENT", "redyt-v2/0.1")


def init_reddit():
    """Initialize Reddit API client"""
    return praw.Reddit(
        client_id=REDDIT_CLIENT_ID,
        client_secret=REDDIT_CLIENT_SECRET,
        user_agent=REDDIT_USER_AGENT,
    )


def collect_reddit_posts(
    query: str, subreddits: List[str] = None, max_threads: int = 6, top_comments: int = 3
) -> List[Dict]:
    """
    Search Reddit for posts about the query.
    Return post titles and top comments.
    """
    reddit = init_reddit()
    subs = subreddits or ["learnprogramming", "learnmath", "MachineLearning", "all"]
    results = []
    seen = set()

    for sub in subs:
        try:
            subreddit = reddit.subreddit(sub)
            threads = list(subreddit.search(query, limit=max_threads, sort="relevance"))
        except Exception:
            continue

        for t in threads:
            if t.id in seen:
                continue
            seen.add(t.id)
            try:
                t.comments.replace_more(limit=0)
            except Exception:
                pass

            comments = []
            for c in t.comments.list():
                if not hasattr(c, "body"):
                    continue
                body = c.body.strip()
                if len(body) < 40:
                    continue
                comments.append(
                    {
                  "body": body,
                  "score": getattr(c, "score", 0),
                  "id": c.id,  # comment ID
                  "subreddit": str(t.subreddit),
                  "user": getattr(c, "author", None).name if getattr(c, "author", None) else "Unknown",
                  "permalink": f"https://reddit.com{c.permalink}",  # full comment URL
                    }
                )


            results.append(
                {
                    "post_id": t.id,
                    "title": t.title,
                    "selftext": getattr(t, "selftext", ""),
                    "subreddit": str(t.subreddit),
                    "url": f"https://reddit.com{getattr(t, 'permalink', '')}",
                    "comments": comments[:top_comments],
                }
            )

    return results
