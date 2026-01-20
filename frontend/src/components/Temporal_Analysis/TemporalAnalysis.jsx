import PostingChart from "./PostingChart";
import PostingTable from "./PostingTable";
import InsightBox from "./InsightBox";
import "./TemporalAnalysis.css";

const TemporalAnalysis = ({ temporalData }) => {
  if (
    !temporalData ||
    ((!temporalData.chart_data || temporalData.chart_data.length === 0) &&
      (!temporalData.similar_jobs || temporalData.similar_jobs.length === 0))
  ) {
    return <p className="placeholder">No temporal analysis data available.</p>;
  }

  // Chart Data
  const chartData = (temporalData.chart_data || []).map((item) => ({
    date: new Date(item.date).toLocaleDateString(),
    frequency: item.count,
  }));

  // Table Data
  const tableData = (temporalData.similar_jobs || []).map((job) => ({
    date: new Date(job.date).toLocaleDateString(),
    platform: job.company || "Unknown",
    similarity: job.similarity ? (job.similarity * 100).toFixed(2) : "N/A",
    original: job.description,
    modified: job.description,
  }));

  const maxSim = (temporalData.similar_jobs || []).length
    ? Math.max(...temporalData.similar_jobs.map((j) => j.similarity || 0)) * 100
    : 0;

  return (
    <div className="temporal-card">
      <h3>Temporal Analysis – Frequency & Similarity</h3>
      <InsightBox
        insight={`💡 Found ${
          temporalData.similar_jobs?.length ?? 0
        } similar jobs. Highest similarity: ${maxSim.toFixed(2)}%`}
      />

      {/* Chart */}
      {chartData.length > 0 && (
        <div className="temporal-chart">
          <PostingChart data={chartData} />
        </div>
      )}

      {/* Table */}
      {tableData.length > 0 && (
        <div className="temporal-table">
          <PostingTable data={tableData} />
        </div>
      )}
    </div>
  );
};

export default TemporalAnalysis;
