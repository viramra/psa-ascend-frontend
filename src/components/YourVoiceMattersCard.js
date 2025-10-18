import React from 'react';

const YourVoiceMattersCard = () => {
  return (
    <div>
      <h3 className="text-xl font-semibold mb-2">Your Voice Matters</h3>
      <p className="text-gray-600 mb-3">Share anonymous feedback:</p>
      <textarea
        placeholder="How can PSA improve?"
        className="w-full p-2 border rounded-md mb-3"
        rows="3"
      ></textarea>
      <button className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700 w-full">
        Submit Feedback
      </button>
    </div>
  );
};

export default YourVoiceMattersCard;
