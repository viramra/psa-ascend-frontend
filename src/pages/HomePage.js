import React from 'react';
import DashboardCard from '../components/DashboardCard';
import FocusTodayCard from '../components/FocusTodayCard';
import WellbeingHubCard from '../components/WellbeingHubCard';
import MyFutureCard from '../components/MyFutureCard';
import CommunityPulseCard from '../components/CommunityPulseCard';
import YourVoiceMattersCard from '../components/YourVoiceMattersCard';

const HomePage = () => {
  return (
    <div className="bg-lightBg min-h-screen px-8 py-6">
      <div className="max-w-7xl mx-auto">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Left side (2 columns) */}
          <div className="lg:col-span-2 flex flex-col gap-6">
            <DashboardCard>
              <FocusTodayCard />
            </DashboardCard>

            <DashboardCard>
              <MyFutureCard />
            </DashboardCard>
          </div>

          {/* Right side (1 column) */}
          <div className="flex flex-col gap-6">
            <DashboardCard>
              <WellbeingHubCard />
            </DashboardCard>
            <DashboardCard>
              <CommunityPulseCard />
            </DashboardCard>
            <DashboardCard>
              <YourVoiceMattersCard />
            </DashboardCard>
          </div>
        </div>
      </div>
    </div>
  );
};

export default HomePage;
