import React from 'react';

const WellbeingHubCard = () => {
  return (
    <div>
      <h3 className="text-xl font-semibold mb-2">Well-being Hub</h3>
      <p className="text-gray-600 mb-3">Chat with Aura, your AI well-being guide.</p>
      <div className="bg-gray-100 rounded-lg p-3 mb-3">
        Feeling stressed? Need a break.
      </div>
      <button className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700 w-full">
        Feeling stressed? Need a break
      </button>
    </div>
  );
};

export default WellbeingHubCard;
