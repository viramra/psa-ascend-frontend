import React from 'react';

const FocusTodayCard = () => {
  return (
    <div>
      <h3 className="text-xl font-semibold mb-2">Your Focus Today</h3>
      <div className="flex items-center justify-between mb-3">
        <div>
          <p className="font-medium">Q4 Ops Report Finalization</p>
          <p className="text-sm text-gray-500">Skill Gap: Data Visualization</p>
        </div>
      </div>
      <div className="flex justify-between items-center">
        <button className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700">
          View Manager Insights
        </button>
        <button className="bg-orange-500 text-white px-4 py-2 rounded-md hover:bg-orange-600">
          Start Course
        </button>
      </div>
    </div>
  );
};

export default FocusTodayCard;
