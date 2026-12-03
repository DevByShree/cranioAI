import { Outlet, NavLink, Link, useLocation, useNavigate } from 'react-router-dom'
import { useState } from 'react'
import './DashboardLayout.css'
import { PiSignOutBold } from "react-icons/pi";
import toast from "react-hot-toast";
import { mediaUrl, readSessionJson } from "../api";
import cranioLogo from '../assets/logo.png'

const navItems = [
  { to: '/dashboard', label: 'Dashboard', icon: 'grid', end: true },
  { to: '/dashboard/analyzer', label: 'Face Analyzer', icon: 'scan' },
  { to: '/dashboard/visualization', label: '3D Visualization', icon: 'cube' },
  { to: '/dashboard/progress', label: 'Progress', icon: 'trending' },
  { to: '/dashboard/recommendations', label: 'Recommendations', icon: 'bulb' },
  { to: '/dashboard/history', label: 'History', icon: 'clock' },
  { to: '/dashboard/settings', label: 'Settings', icon: 'settings' },
]

const icons = {
  grid: () => (<><rect x="3" y="3" width="7" height="7" rx="1" /><rect x="14" y="3" width="7" height="7" rx="1" /><rect x="3" y="14" width="7" height="7" rx="1" /><rect x="14" y="14" width="7" height="7" rx="1" /></>),
  scan: () => (<><path d="M3 7V5a2 2 0 0 1 2-2h2M17 3h2a2 2 0 0 1 2 2v2M21 17v2a2 2 0 0 1-2 2h-2M7 21H5a2 2 0 0 1-2-2v-2M7 12h10" /></>),
  cube: () => (<><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z" /><path d="m3.3 7 8.7 5 8.7-5M12 22V12" /></>),
  trending: () => (<><path d="M22 7 13.5 15.5 8.5 10.5 2 17" /><path d="M16 7h6v6" /></>),
  bulb: () => (<><path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5" /><path d="M9 18h6M10 22h4" /></>),
  clock: () => (<><circle cx="12" cy="12" r="10" /><path d="M12 6v6l4 2" /></>),
  settings: () => (<><path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z" /><circle cx="12" cy="12" r="3" /></>),
}

const pageTitles = {
  '/dashboard': 'Dashboard',
  '/dashboard/analyzer': 'Face Analyzer',
  '/dashboard/visualization': '3D Visualization',
  '/dashboard/progress': 'Progress Tracking',
  '/dashboard/recommendations': 'AI Recommendations',
  '/dashboard/history': 'Analysis History',
  '/dashboard/settings': 'Settings',
  '/dashboard/settings/profile': 'Profile',
}

export default function DashboardLayout() {
  const [sidebarOpen, setSidebarOpen] = useState(false)       // mobile
  const [sidebarCollapsed, setSidebarCollapsed] = useState(false) // desktop
  const [avatarError, setAvatarError] = useState(false)
  const location = useLocation()
  const title = pageTitles[location.pathname] || 'Dashboard'

  const dashboardData = readSessionJson("dashboardData", {});
  const user = dashboardData.user || {};

  const initial = (user.username || "U").charAt(0).toUpperCase();
  const showImage = user.profile_image && !avatarError;

  const navigate = useNavigate();

  const toggleSidebar = () => {
    if (window.innerWidth <= 900) {
      setSidebarOpen((prev) => !prev)
    } else {
      setSidebarCollapsed((prev) => !prev)
    }
  }

  const handleLogout = () => {
    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");
    localStorage.removeItem("isLoggedIn");

    sessionStorage.removeItem("access_token");
    sessionStorage.removeItem("refresh_token");
    sessionStorage.removeItem("analysis");
    sessionStorage.removeItem("uploadedImage");

    toast.success("Logged out successfully");
    navigate("/login");
  };


  return (
    <div className={`dash-layout ${sidebarCollapsed ? 'collapsed' : ''}`}>
      <aside className={`dash-sidebar ${sidebarOpen ? 'open' : ''}`}>
        <div className="dash-brand">
          <div className="dash-logo">
            <img src={cranioLogo} alt="CranioAI Logo" />
          </div>
          <span className="dash-brand-name">CranioAI</span>
        </div>

        <nav className="dash-nav">
          {navItems.map((item) => (
            <NavLink
              key={item.to}
              to={item.to}
              end={item.end}
              className="dash-nav-item"
              onClick={() => setSidebarOpen(false)}
            >
              <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                {icons[item.icon]()}
              </svg>
              <span>{item.label}</span>
            </NavLink>
          ))}
        </nav>
      </aside>

      {sidebarOpen && <div className="dash-overlay" onClick={() => setSidebarOpen(false)} />}

      <div className="dash-main">
        <header className="dash-topbar">
          <button
            type="button"
            className="dash-hamburger"
            onClick={toggleSidebar}
            title="Toggle sidebar"
            aria-label="Toggle sidebar"
          >
            <svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" strokeWidth="2"><path d="M3 12h18M3 6h18M3 18h18" /></svg>
          </button>
          <h1 className="dash-page-title">{title}</h1>
          <div className="dash-topbar-right">
            {/* <button className="dash-icon-btn">
              <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" strokeWidth="2"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9M10.3 21a1.94 1.94 0 0 0 3.4 0" /></svg>
              <span className="dash-notif-dot"></span>
            </button> */}
            <div className="dash-topbar-user">
              <Link to="/dashboard/settings/profile" className="dash-user-link" title="Open profile">
                {showImage ? (
                  <img
                    src={mediaUrl(user.profile_image)}
                    alt={user.username || "Profile"}
                    className="dash-avatar sm"
                    onError={() => setAvatarError(true)}
                  />
                ) : (
                  <div className="dash-avatar sm">{initial}</div>
                )}
                <span className="dash-topbar-name">{user.username}</span>
              </Link>

              <button
                type="button"
                className="dash-logout-btn"
                onClick={handleLogout}
                title="Logout"
                aria-label="Logout"
              >
                <PiSignOutBold />
              </button>
            </div>
          </div>
        </header>

        <main className="dash-content">
          <Outlet />
        </main>
      </div>
    </div>
  )
}