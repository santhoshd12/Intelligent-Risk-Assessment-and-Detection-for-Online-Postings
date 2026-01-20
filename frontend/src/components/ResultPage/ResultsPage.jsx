import { useRef } from "react";
import { useNavigate } from "react-router-dom";
import TemporalAnalysis from "../Temporal_Analysis/TemporalAnalysis";
import "./ResultPage.css";

const ResultsPage = ({ prediction }) => {
  const reportRef = useRef();
  const navigate = useNavigate();

  if (!prediction) {
    return <h2>No prediction available</h2>;
  }

  const handlePrint = () => {
    if (!reportRef.current) return;
    const printContents = reportRef.current.innerHTML;
    const originalContents = document.body.innerHTML;
    document.body.innerHTML = printContents;
    window.print();
    document.body.innerHTML = originalContents;
    window.location.reload();
  };

  return (
    <div className="results-page">
      <div className="report-section" ref={reportRef}>
        <h1>Job Analysis Result</h1>

        <p><strong>Title:</strong> {prediction.title}</p>

        <p><strong>Description:</strong></p>
        <pre className="job-desc">{prediction.description}</pre>

        <p>
          <strong>Prediction:</strong>{" "}
          {prediction.prediction === 1 ? "Fake Job" : "Real Job"}
        </p>

        <p>
          <strong>Confidence:</strong>{" "}
          {(prediction.probability * 100).toFixed(2)}%
        </p>

        <TemporalAnalysis temporalData={prediction.temporal} />
      </div>

      <div className="button-group">
        <button type="button" onClick={() => navigate("/analyze")}>
          Analyze Another Job
        </button>

        {/* ✅ PASS ONLY TITLE + DESCRIPTION */}
        <button
          type="button"
          onClick={() =>
            navigate("/cross-platform", {
              state: {
                title: prediction.title,
                description: prediction.description
              }
            })
          }
        >
          Check Cross-Platform Presence
        </button>

        <button type="button" onClick={handlePrint}>
          Print Report
        </button>
      </div>
    </div>
  );
};

export default ResultsPage;
