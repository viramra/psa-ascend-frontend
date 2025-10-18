import React from 'react';
import { NavLink, Link, useNavigate } from 'react-router-dom';

const Navbar = () => {
  const navigate = useNavigate();

  const handleLogout = () => {
    // Clear user session
    localStorage.removeItem('isLoggedIn');
    localStorage.removeItem('onboardingDone');
    localStorage.removeItem('softSkills');
    localStorage.removeItem('aspirations');

    // Redirect to login
    navigate('/login');
    window.location.reload(); // optional: ensures full state reset
  };

  return (
    <nav className="bg-white shadow-sm px-8 py-4 flex justify-between items-center border-b border-gray-200">
      {/* Logo */}
      <Link to="/" className="text-2xl font-bold text-primary">
        PSA <span className="text-gray-800">Ascend</span>
      </Link>

      {/* Navigation links */}
      <div className="space-x-6">
        <NavLink
          to="/"
          className={({ isActive }) =>
            isActive ? 'text-primary font-semibold' : 'text-gray-600 hover:text-primary'
          }
        >
          Home
        </NavLink>
        <NavLink
          to="/career"
          className={({ isActive }) =>
            isActive ? 'text-primary font-semibold' : 'text-gray-600 hover:text-primary'
          }
        >
          My Future
        </NavLink>
        <NavLink
          to="/skillbridge"
          className={({ isActive }) =>
            isActive ? 'text-primary font-semibold' : 'text-gray-600 hover:text-primary'
          }
        >
          SkillBridge
        </NavLink>
        <NavLink
          to="/wellbeing"
          className={({ isActive }) =>
            isActive ? 'text-primary font-semibold' : 'text-gray-600 hover:text-primary'
          }
        >
          Well-being
        </NavLink>
      </div>

      {/* User + Logout */}
      <div className="flex items-center space-x-4">
        <span className="text-gray-700">Welcome back 👋</span>
        <button
          onClick={handleLogout}
          className="bg-red-500 text-white px-3 py-1 rounded hover:bg-red-600 transition"
        >
          Logout
        </button>
      </div>
    </nav>
  );
};

export default Navbar;
