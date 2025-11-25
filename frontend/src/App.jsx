import { useState } from "react";
import "./App.css";

export default function App() {
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState([]);
  const [activeTab, setActiveTab] = useState("youtube");

  const handleSearch = async () => {
    if (!query.trim()) return;
    setLoading(true);
    setResults([]);

    try {
      const res = await fetch("http://127.0.0.1:8000/get-recommendations", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ query }),
      });

      const data = await res.json();
      setResults(data.results || []);
    } catch (err) {
      console.error(err);
      alert("Backend error — check console.");
    }

    setLoading(false);
  };

  return (
    <div className="app-container">

      {/* ENTRY FLASH */}
      <div className="entry-flash"></div>

      {/* TITLE */}
      <h1 className="glow-title">⚡ Redyt v2</h1>
      <p className="subtitle">AI-Powered YouTube + Reddit Recommender</p>

      {/* SEARCH BOX */}
      <div className="search-box">
        <input
          placeholder="Search anything..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
        />
        <button onClick={handleSearch}>
          {loading ? "Analyzing..." : "Search"}
        </button>
      </div>

      {/* LOADING */}
      {loading && (
  <div className="loader fade-in" style={{ textAlign: "center" }}>
    <div className="wanted-loader"></div>
    <p style={{ marginTop: "10px", opacity: 0.8 }}>
      Searching the Grand Line for recommendations...
    </p>
  </div>
)}


      {/* RESULTS */}
      {!loading && results.length > 0 && (
        <>
          {/* TABS */}
          <div className="tabs">
            <button
              className={activeTab === "youtube" ? "active" : ""}
              onClick={() => setActiveTab("youtube")}
            >
              🎥 YouTube
            </button>

            <button
              className={activeTab === "reddit" ? "active" : ""}
              onClick={() => setActiveTab("reddit")}
            >
              💬 Reddit
            </button>

            <button
              className={activeTab === "ai" ? "active" : ""}
              onClick={() => setActiveTab("ai")}
            >
              🤖 AI Reasoning
            </button>
          </div>

          <div className="tab-content fade-in">

            {/* YOUTUBE TAB */}
            {activeTab === "youtube" && (
              <div className="results-grid">
                {results.map((r, i) => (
                  <div key={i} className="yt-card fade-up">
                    <img src={r.youtube_thumbnail} alt={r.youtube_title} />
                    <h3>{r.youtube_title}</h3>
                    <p>{r.final_reason}</p>

                    <a href={r.youtube_link} target="_blank">
                      ▶ Watch on YouTube
                    </a>
                  </div>
                ))}
              </div>
            )}

            {activeTab === "reddit" && (
  <div className="results-grid">
    {results.map((r, i) => {
      const link = r.reddit_comment_link;

      return (
        <a
          key={i}
          href={link}
          className="reddit-card fade-up"
          target="_blank"
          rel="noopener noreferrer"
          style={{ textDecoration: "none" }}
        >
          <div className="reddit-header">
            <span className="subreddit">
              r/{r.reddit_subreddit || "unknown"}
            </span>
            <span className="score">⬆ {r.reddit_comment_score || 0}</span>
          </div>

          <div className="reddit-body">
            <p className="user-tag">
              👤 {r.reddit_user || "Unknown user"}
            </p>
            <blockquote className="reddit-comment">
              “{r.reddit_comment || "No comment found"}”
            </blockquote>
          </div>

          <div className="reddit-footer">
            <span className="reddit-link-text">🔗 View on Reddit</span>
          </div>
        </a>
      );
    })}
  </div>
)}



            {/* AI TAB */}
            {activeTab === "ai" && (
              <div className="ai-box fade-in">
                <h2>🤖 AI Summary</h2>
                <ul>
                  {results.map((r, i) => (
                    <li key={i}>
                      <b>{r.recommendation_name}</b>: {r.final_reason}
                    </li>
                  ))}
                </ul>
              </div>
            )}
          </div>
        </>
      )}
    </div>
  );
}
