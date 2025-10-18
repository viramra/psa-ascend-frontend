import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';

export default function SoftSkillsPage({ setOnboardingDone }) {
  const navigate = useNavigate();
  const [answers, setAnswers] = useState({
    communication: '',
    teamwork: '',
    adaptability: '',
  });

  const handleChange = (e) => {
    setAnswers({ ...answers, [e.target.name]: e.target.value });
  };

  const handleSubmit = (e) => {
    e.preventDefault();

    // 🧠 Store soft skills responses locally (or send to backend later)
    localStorage.setItem('softSkills', JSON.stringify(answers));

    // ✅ Mark onboarding complete in localStorage + App.js state
    localStorage.setItem('onboardingDone', 'true');
    setOnboardingDone(true);

    // 🚀 Redirect to Dashboard
    navigate('/');
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50 px-4">
      <div className="bg-white p-8 rounded-lg shadow-lg w-full max-w-lg">
        <h2 className="text-2xl font-bold mb-6 text-center text-primary">
          🧠 Soft Skills Questionnaire
        </h2>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-gray-700 mb-2">
              How would you rate your communication skills?
            </label>
            <select
              name="communication"
              value={answers.communication}
              onChange={handleChange}
              className="w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
              required
            >
              <option value="">Select</option>
              <option value="beginner">Beginner</option>
              <option value="intermediate">Intermediate</option>
              <option value="advanced">Advanced</option>
            </select>
          </div>

          <div>
            <label className="block text-gray-700 mb-2">
              How comfortable are you working in teams?
            </label>
            <select
              name="teamwork"
              value={answers.teamwork}
              onChange={handleChange}
              className="w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
              required
            >
              <option value="">Select</option>
              <option value="beginner">Beginner</option>
              <option value="intermediate">Intermediate</option>
              <option value="advanced">Advanced</option>
            </select>
          </div>

          <div>
            <label className="block text-gray-700 mb-2">
              How well do you adapt to change?
            </label>
            <select
              name="adaptability"
              value={answers.adaptability}
              onChange={handleChange}
              className="w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
              required
            >
              <option value="">Select</option>
              <option value="beginner">Beginner</option>
              <option value="intermediate">Intermediate</option>
              <option value="advanced">Advanced</option>
            </select>
          </div>

          <button
            type="submit"
            className="w-full bg-primary text-white py-2 rounded-lg hover:bg-primary-dark transition"
          >
            Finish & Go to Dashboard
          </button>
        </form>
      </div>
    </div>
  );
}
