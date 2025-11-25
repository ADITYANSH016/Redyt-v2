import os
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Optional Gemini import (safe offline)
try:
    import google.generativeai as genai
    if GEMINI_API_KEY:
        genai.configure(api_key=GEMINI_API_KEY)
except Exception as e:
    print("⚠️ Gemini import failed:", e)
    genai = None


def build_reason_prompt(query, reddit_name, reddit_why, example_comment, video_title):
    return f"""
You are an intelligent recommender system.
Explain in one short, natural sentence WHY the YouTube video "{video_title}"
is a great match for the user query "{query}", using Reddit insight below.

Reddit insight: "{reddit_name}" — {reddit_why}
Example comment: "{example_comment}"

Keep it concise (1 line).
"""


def generate_reason(query, reddit_name, reddit_why, example_comment, video_title):
    if not genai:
        # Offline fallback template
        return f"Redditors recommend {reddit_name} for {reddit_why}. This video '{video_title}' fits that advice."

    try:
        model = genai.GenerativeModel("gemini-2.0-flash")
        prompt = build_reason_prompt(query, reddit_name, reddit_why, example_comment, video_title)
        r = model.generate_content(prompt)
        return r.text.strip().split("\n")[0]
    except Exception as e:
        print("⚠️ Gemini reasoning error:", e)
        return f"{reddit_why} (related to {video_title})"
