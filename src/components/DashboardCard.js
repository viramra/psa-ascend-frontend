import React from 'react';

const DashboardCard = ({ title, children }) => {
  return (
    <div className="bg-white rounded-xl shadow-md p-5 border border-gray-100 hover:shadow-lg transition-shadow duration-300">
      {title && (
        <h2 className="text-lg font-semibold text-gray-800 mb-3">{title}</h2>
      )}
      {children}
    </div>
  );
};

export default DashboardCard;
