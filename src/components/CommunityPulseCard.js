import React from 'react';

const CommunityPulseCard = () => {
  return (
    <div>
      <h3 className="text-xl font-semibold mb-2">Community Pulse</h3>
      <p className="text-gray-600 mb-2">Top 3 Company-wide Skill Gaps:</p>
      <ul className="list-decimal list-inside text-gray-700 mb-3">
        <li>AI/ML Ops (25%)</li>
        <li>Cloud Security (18%)</li>
        <li>Emerging High-Percase overall this month</li>
      </ul>
    </div>
  );
};

export default CommunityPulseCard;
