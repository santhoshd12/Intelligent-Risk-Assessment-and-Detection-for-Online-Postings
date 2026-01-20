// src/firebaseConfig.js
import { initializeApp } from "firebase/app";
import { getFirestore } from "firebase/firestore";
import { getAuth } from "firebase/auth";

const firebaseConfig = {
  apiKey: "AIzaSyAcDPfT_EBkY_4uKmRQKeAEiSpGEOdp3_8",
  authDomain: "fake-job-detection-90f62.firebaseapp.com",
  projectId: "fake-job-detection-90f62",
  storageBucket: "fake-job-detection-90f62.firebasestorage.app",
  messagingSenderId: "79593507453",
  appId: "1:79593507453:web:1d47050f0c16f3cdc17f14",
  measurementId: "G-YFP4RC8FEX"
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);

// Firebase services
const db = getFirestore(app);
const auth = getAuth(app);

// ✅ Load Analytics ONLY in production
if (import.meta.env.PROD) {
  import("firebase/analytics").then(({ getAnalytics }) => {
    getAnalytics(app);
  });
}

export { app, db, auth };
