// src/components/Navbar/Navbar.jsx
import { Link, useNavigate } from "react-router-dom";
import { auth } from "../../firebaseConfig";
import { signOut } from "firebase/auth";
import "./Navbar.css";

export default function Navbar({ user }) {
  const navigate = useNavigate();

  const handleLogout = async () => {
    try {
      await signOut(auth);
      navigate("/login");
    } catch (err) {
      console.error("Logout error:", err);
    }
  };

  return (
    <nav className="navbar">
      <div className="nav-left">
        <Link to="/" className="brand">
          RiskDetect
        </Link>
        <Link to="/home">Home</Link>
        {user && <Link to="/analyze">Analyze</Link>}
      </div>

      <div className="nav-right">
        {user ? (
          <button className="logout-btn" onClick={handleLogout}>
            Logout
          </button>
        ) : (
          <>
            <Link to="/login" className="auth-link">
              Login
            </Link>
            <Link to="/signup" className="auth-link signup">
              Signup
            </Link>
          </>
        )}
      </div>
    </nav>
  );
}
