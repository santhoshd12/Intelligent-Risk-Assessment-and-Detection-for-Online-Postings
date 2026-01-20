import { useNavigate } from "react-router-dom";
import "./LandingPage.css";

const LandingPage = () => {
  const navigate = useNavigate();

  return (
    <div className="landing-page">
      {/* ================= HEADER ================= */}
      <header className="landing-header">
        <h1>
          Intelligent Risk Assessment and Detection System for Safeguarding Job
          Seekers Against Fraudulent Online Postings
        </h1>

        <p>
          Protect yourself from fraudulent job postings using AI-powered
          analysis, cross-platform validation, and recruiter domain verification.
          Analyze job postings by pasting the description or providing the job
          link.
        </p>

        <button className="start-btn" onClick={() => navigate("/home")}>
          Get Started
        </button>
      </header>

      {/* ================= FEATURES ================= */}
      <section className="features-section">
        <h2>🔍 Features</h2>

        <div className="features-cards">
          <div className="feature-card">
            <h3>Text Analysis</h3>
            <p>
              Paste the job description directly and receive an AI-based
              prediction indicating whether the posting is genuine or
              fraudulent.
            </p>
          </div>

          <div className="feature-card">
            <h3>Link Analysis</h3>
            <p>
              Submit a LinkedIn or job portal URL. The system automatically
              extracts job details and performs fraud analysis.
            </p>
          </div>

          <div className="feature-card">
            <h3>Prediction & Confidence</h3>
            <p>
              Get a clear fraud prediction along with a confidence score
              indicating the reliability of the assessment.
            </p>
          </div>

          <div className="feature-card">
            <h3>Temporal Analysis</h3>
            <p>
              Analyze posting timelines, urgency patterns, content repetition,
              and other temporal indicators linked to fraudulent behavior.
            </p>
          </div>

          <div className="feature-card">
            <h3>Cross-Platform Analysis</h3>
            <p>
              Detect duplicate or suspicious job postings across multiple
              platforms such as LinkedIn, Indeed, and company career websites.
            </p>
          </div>

          <div className="feature-card">
            <h3>Domain & Email Verification</h3>
            <p>
              Verify recruiter email domains, company websites, and identify
              free or spoofed domains commonly used in job scam campaigns.
            </p>
          </div>
        </div>
      </section>

      {/* ================= TECHNOLOGY STACK ================= */}
      <section className="tech-stack-section">
        <h2>🛠 Technology Stack</h2>
        <ul>
          <li>Frontend: React.js</li>
          <li>Backend: Python Flask</li>
          <li>Web Scraping: Selenium, BeautifulSoup</li>
          <li>Machine Learning: scikit-learn (Random Forest Classifier)</li>
          <li>NLP: spaCy, TF-IDF Vectorizer</li>
          <li>Security Checks: Domain, Email & URL Validation</li>
          <li>Reporting: PDF Export (jsPDF) & Browser Print</li>
        </ul>
      </section>

      {/* ================= WORKFLOW ================= */}
      <section className="workflow-section">
        <h2>⚡ How It Works</h2>
        <ol>
          <li>
            Choose an input method: job description text or job posting URL.
          </li>
          <li>
            The system automatically fetches job content and recruiter metadata.
          </li>
          <li>
            Cross-platform analysis checks for duplicate or suspicious postings
            across multiple job portals.
          </li>
          <li>
            Domain and email verification validates recruiter authenticity and
            company legitimacy.
          </li>
          <li>
            The AI model classifies the job as genuine or fraudulent with a
            confidence score.
          </li>
          <li>
            View detailed analysis reports and export them as PDF or print for
            records.
          </li>
        </ol>
      </section>

      {/* ================= FOOTER ================= */}
      <footer className="landing-footer">
        <p>© 2025 JobGuard AI. All rights reserved.</p>
      </footer>
    </div>
  );
};

export default LandingPage;
