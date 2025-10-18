import React from 'react';

const MyFutureCard = () => {
  return (
    <div>
      <h3 className="text-xl font-semibold mb-2">Your Career Navigator</h3>
      <div className="text-gray-600 mb-3">
        <p>Current Role: Operations Analyst</p>
        <p>Next Role: Senior Planner</p>
        <p>Future Role: Terminal Manager</p>
      </div>
      <button className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700">
        Explore Career Paths
      </button>
    </div>
  );
};

export default MyFutureCard;
