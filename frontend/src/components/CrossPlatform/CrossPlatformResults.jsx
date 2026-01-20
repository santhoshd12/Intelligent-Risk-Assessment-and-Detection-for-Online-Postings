import { useEffect, useState } from "react";
import { useNavigate, useLocation } from "react-router-dom";
import "./CrossPlatformResults.css";

const CrossPlatformResults = () => {
  const navigate = useNavigate();
  const location = useLocation();

  const title = location.state?.title;
  const description = location.state?.description;

  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(true);

  if (!title || !description) {
    return (
      <div className="empty-state">
        <h2>No job data available</h2>
        <button onClick={() => navigate("/analyze")}>Go Back</button>
      </div>
    );
  }

  useEffect(() => {
    const fetchResults = async () => {
      try {
        const res = await fetch("http://localhost:5000/api/cross-platform", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ title, description })
        });

        const data = await res.json();
        setResults(data.results || []);
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    };

    fetchResults();
  }, [title, description]);

  // Categorize results
  const high = results.filter(j => j.final_similarity >= 0.8);
  const medium = results.filter(
    j => j.final_similarity >= 0.6 && j.final_similarity < 0.8
  );
  const low = results.filter(
    j => j.final_similarity >= 0.4 && j.final_similarity < 0.6
  );

  const renderCards = (jobs) =>
    jobs.map((job, idx) => (
      <div className="job-card" key={idx}>
        <h3>{job.title}</h3>
        <p className="company">{job.company}</p>

        <span className="platform">{job.platform}</span>

        <div className="progress">
          <div
            className="progress-fill"
            style={{ width: `${job.final_similarity * 100}%` }}
          />
        </div>

        <span className="percent">
          {(job.final_similarity * 100).toFixed(1)}% similar
        </span>

        <a href={job.apply_url} target="_blank" rel="noreferrer">
          View Job →
        </a>
      </div>
    ));

  return (
    <div className="cross-container">
      <h1>Cross-Platform Job Presence</h1>
      <p className="job-title">{title}</p>

      {/* ===== CATEGORY SUMMARY ===== */}
      <div className="category-summary">
        <div className="cat high">High Similarity<br /><strong>{high.length}</strong></div>
        <div className="cat medium">Medium Similarity<br /><strong>{medium.length}</strong></div>
        <div className="cat low">Low Similarity<br /><strong>{low.length}</strong></div>
      </div>

      {loading && <p>Loading results…</p>}

      {!loading && results.length === 0 && (
        <p>No similar jobs found.</p>
      )}

      {/* ===== HIGH ===== */}
      {high.length > 0 && (
        <>
          <h2 className="section-title high-text">High Similarity</h2>
          <div className="card-grid">{renderCards(high)}</div>
        </>
      )}

      {/* ===== MEDIUM ===== */}
      {medium.length > 0 && (
        <>
          <h2 className="section-title medium-text">Medium Similarity</h2>
          <div className="card-grid">{renderCards(medium)}</div>
        </>
      )}

      {/* ===== LOW ===== */}
      {low.length > 0 && (
        <>
          <h2 className="section-title low-text">Low Similarity</h2>
          <div className="card-grid">{renderCards(low)}</div>
        </>
      )}

      <button className="back-btn" onClick={() => navigate("/results")}>
        Back to Results
      </button>
    </div>
  );
};

export default CrossPlatformResults;
