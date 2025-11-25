Here is a professional and comprehensive `README.md` file for your project. You can copy this code and create a file named `README.md` in the root folder of your project (inside `Redyt-v2`).

````markdown
# ⚡ Redyt v2: AI-Powered YouTube & Reddit Recommender

**Redyt** is a full-stack web application that intelligently bridges the gap between community advice (Reddit) and video content (YouTube). Instead of standard keyword searches, Redyt uses **Google Gemini AI** to understand the *context* of user queries, extract trusted recommendations from Reddit discussions, and automatically pair them with the best YouTube videos.

![Project Status](https://img.shields.io/badge/Status-Complete-green)
![Tech Stack](https://img.shields.io/badge/Stack-MERN%20%2B%20Python-blue)

## 🚀 Features

* **Hybrid Retrieval Engine:** Orchestrates data flow between Reddit threads and YouTube video metadata.
* **Dual-AI Pipeline:**
    * **Extractor:** Uses Gemini to identify specific entities (tools, games, software) from messy Reddit comments.
    * **Reasoning Engine:** Generates natural language explanations ("Why this matches") connecting the Reddit advice to the video.
* **Smart Caching:** Implemented SQLite-based caching to store results for 1 hour, minimizing API latency and usage costs.
* **Reactive "Neon" UI:** A dark-mode React frontend with custom animations, tabbed navigation (YouTube/Reddit/AI), and a custom "One Piece" inspired loading state.
* **Transparency:** Provides direct links to the original Reddit comments so users can verify the advice.

## 🛠️ Tech Stack

### **Backend (Logic & AI)**
* **Framework:** FastAPI (Python)
* **AI Models:** Google Gemini 1.5 & 2.0 Flash
* **APIs:** PRAW (Reddit Data), Google API Client (YouTube Data)
* **Database:** SQLite (Local Caching)

### **Frontend (User Experience)**
* **Library:** React.js (Vite)
* **Styling:** Tailwind CSS + Custom CSS Animations
* **State Management:** React Hooks (`useState`)

## 📂 Project Structure

```text
Redyt-v2/
├── backend/                 # Python FastAPI Backend
│   ├── server.py            # Main API entry point
│   ├── reddit_collector.py  # PRAW Reddit scraper
│   ├── youtube_fetcher.py   # YouTube API searcher
│   ├── ai_extractor.py      # Gemini Entity Extraction
│   ├── reasoning_engine.py  # Gemini Reasoning Logic
│   ├── db_cache.sqlite      # Local cache file
│   └── requirements.txt     # Python dependencies
│
├── frontend/                # React Frontend
│   ├── src/
│   │   ├── App.jsx          # Main UI Component
│   │   ├── App.css          # Custom Animations & Styles
│   │   └── main.jsx         # React Entry point
│   ├── package.json         # Node dependencies
│   └── vite.config.js       # Vite configuration
│
└── README.md                # Project Documentation
````

## ⚙️ Installation & Setup

### 1\. Clone the Repository

```bash
git clone [https://github.com/ADITYANSH016/Redyt-v2.git](https://github.com/ADITYANSH016/Redyt-v2.git)
cd Redyt-v2
```

### 2\. Backend Setup

Navigate to the backend folder and install Python dependencies.

```bash
cd backend
pip install -r requirements.txt
```

**Create a `.env` file** in the `backend` folder with your API keys:

```env
REDDIT_CLIENT_ID="your_reddit_id"
REDDIT_CLIENT_SECRET="your_reddit_secret"
REDDIT_USER_AGENT="python:MyVideoFinder:v0.2"
YOUTUBE_API_KEY="your_google_api_key"
GEMINI_API_KEY="your_google_api_key"
```

**Run the Server:**

```bash
uvicorn server:app --reload
```

*The backend will start at `http://127.0.0.1:8000`*

### 3\. Frontend Setup

Open a new terminal, navigate to the frontend folder, and install Node modules.

```bash
cd frontend
npm install
npm run dev
```

*The frontend will typically start at `http://localhost:5173`*

## 🎯 Usage

1.  Open the frontend in your browser.
2.  Type a query (e.g., *"Best anime free"* or *"How to learn C++"*).
3.  Wait for the **"Wanted" loader** to finish (Backend is scraping Reddit -\> Extracting Entities -\> Searching YouTube).
4.  Explore the results:
      * **🎥 YouTube Tab:** Watch recommended videos.
      * **💬 Reddit Tab:** Read the original user discussions.
      * **🤖 AI Reasoning Tab:** Read why the AI paired these specific videos with your query.

## 🔮 Future Scope

  * **Vector Embeddings:** Implement semantic search ranking using `sentence-transformers` for better accuracy.
  * **Live Deployment:** Dockerize the application for cloud deployment (AWS/Render).
  * **Community Features:** Allow users to upvote helpful AI reasonings.

## 👤 Author

**Adityansh**

  * **Course:** B.E. CSE (AIFT)
  * **Mentored by:** Mr. Mudrik Kaushik

-----

*Built with ❤️ using Python, React, and Gemini AI.*

```
```