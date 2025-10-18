import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';

export default function AspirationsPage() {
  const [shortTermGoal, setShortTermGoal] = useState('');
  const [longTermGoal, setLongTermGoal] = useState('');
  const navigate = useNavigate();

  const handleSubmit = (e) => {
    e.preventDefault();

    // 🧠 For now, just store in localStorage. Later this can go to your backend.
    localStorage.setItem('shortTermGoal', shortTermGoal);
    localStorage.setItem('longTermGoal', longTermGoal);

    // 👇 Redirect to soft skills page
    navigate('/soft-skills');
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50 px-4">
      <div className="bg-white p-8 rounded-lg shadow-lg w-full max-w-lg">
        <h2 className="text-2xl font-bold mb-6 text-center text-primary">
          ✨ Share Your Aspirations
        </h2>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-gray-700 mb-2">Short Term Goal</label>
            <textarea
              value={shortTermGoal}
              onChange={(e) => setShortTermGoal(e.target.value)}
              className="w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
              rows="3"
              placeholder="e.g., Upskill in React, improve communication…"
              required
            />
          </div>

          <div>
            <label className="block text-gray-700 mb-2">Long Term Goal</label>
            <textarea
              value={longTermGoal}
              onChange={(e) => setLongTermGoal(e.target.value)}
              className="w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
              rows="3"
              placeholder="e.g., Become a team lead, build my own product…"
              required
            />
          </div>

          <button
            type="submit"
            className="w-full bg-primary text-white py-2 rounded-lg hover:bg-primary-dark transition"
          >
            Continue
          </button>
        </form>
      </div>
    </div>
  );
}
