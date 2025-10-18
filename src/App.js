import React, { useEffect, useState } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';

import Navbar from './components/Navbar';
import HomePage from './pages/HomePage';
import LoginPage from './pages/LoginPage';
import SignupPage from './pages/SignupPage';
import AspirationsPage from './pages/AspirationsPage';
import SoftSkillsPage from './pages/SoftSkillsPage';

// Temporary placeholder pages
function CareerPage() {
  return <div className="p-6">Career Navigator Content</div>;
}
function SkillBridgePage() {
  return <div className="p-6">SkillBridge Content</div>;
}
function WellbeingPage() {
  return <div className="p-6">Well-being Content</div>;
}

function App() {
  const [isLoggedIn, setIsLoggedIn] = useState(false);
  const [onboardingDone, setOnboardingDone] = useState(false);

  useEffect(() => {
    const loggedIn = localStorage.getItem('isLoggedIn') === 'true';
    const onboarding = localStorage.getItem('onboardingDone') === 'true';
    setIsLoggedIn(loggedIn);
    setOnboardingDone(onboarding);
  }, []);

  return (
    <Router>
      {/* ✅ Navbar only after login + onboarding */}
      {isLoggedIn && onboardingDone && <Navbar />}

      <Routes>
        {/* ------------------ Public Routes ------------------ */}
        <Route
          path="/login"
          element={
            isLoggedIn ? (
              onboardingDone ? (
                <Navigate to="/" />
              ) : (
                <Navigate to="/aspirations" />
              )
            ) : (
              <LoginPage setIsLoggedIn={setIsLoggedIn} />
            )
          }
        />

        <Route
          path="/signup"
          element={
            isLoggedIn ? (
              onboardingDone ? (
                <Navigate to="/" />
              ) : (
                <Navigate to="/aspirations" />
              )
            ) : (
              <SignupPage setIsLoggedIn={setIsLoggedIn} />
            )
          }
        />

        {/* ------------------ Onboarding Routes ------------------ */}
        <Route
          path="/aspirations"
          element={
            isLoggedIn ? (
              onboardingDone ? (
                <Navigate to="/" />
              ) : (
                <AspirationsPage />
              )
            ) : (
              <Navigate to="/login" />
            )
          }
        />

        <Route
          path="/soft-skills"
          element={
            isLoggedIn ? (
              onboardingDone ? (
                <Navigate to="/" />
              ) : (
                <SoftSkillsPage setOnboardingDone={setOnboardingDone} />
              )
            ) : (
              <Navigate to="/login" />
            )
          }
        />

        {/* ------------------ Protected Dashboard Routes ------------------ */}
        <Route
          path="/"
          element={
            isLoggedIn ? (
              onboardingDone ? (
                <HomePage />
              ) : (
                <Navigate to="/aspirations" />
              )
            ) : (
              <Navigate to="/login" />
            )
          }
        />

        <Route
          path="/career"
          element={
            isLoggedIn && onboardingDone ? <CareerPage /> : <Navigate to="/login" />
          }
        />
        <Route
          path="/skillbridge"
          element={
            isLoggedIn && onboardingDone ? <SkillBridgePage /> : <Navigate to="/login" />
          }
        />
        <Route
          path="/wellbeing"
          element={
            isLoggedIn && onboardingDone ? <WellbeingPage /> : <Navigate to="/login" />
          }
        />

        {/* -------------- Catch-all fallback -------------- */}
        <Route path="*" element={<Navigate to="/" />} />
      </Routes>
    </Router>
  );
}

export default App;
