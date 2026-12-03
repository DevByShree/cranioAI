import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import { lazy, Suspense } from 'react'
import { Toaster } from 'react-hot-toast'
import Home from './pages/Home/Home'
import DashboardLayout from './layouts/DashboardLayout'
import ProtectedRoute from "./components/ProtectedRoutes";

const Login = lazy(() => import('./pages/Login/Login'));
const Signup = lazy(() => import('./pages/Signup/Signup'));
const Dashboard = lazy(() => import('./pages/Dashboard/Dashboard'));
const FaceAnalyzer = lazy(() => import('./pages/FaceAnalyzer/FaceAnalyzer'));
const Visualization = lazy(() => import('./pages/Visualization/Visualization'));
const Progress = lazy(() => import('./pages/Progress/Progress'));
const Recommendations = lazy(() => import('./pages/Recommendations/Recommendations'));
const History = lazy(() => import('./pages/History/History'));
const Settings = lazy(() => import('./pages/Settings/Settings'));
const Profile = lazy(() => import('./pages/Settings/Profile/Profile'));

export default function App() {
  return (
    <BrowserRouter>
      <Toaster position="top-right" />
      <Suspense fallback={<div role="status" aria-live="polite">Loading…</div>}>
        <Routes>

          {/* Public Routes */}
          <Route path="/" element={<Home />} />
          <Route path="/login" element={<Login />} />
          <Route path="/signup" element={<Signup />} />

          {/* Protected Routes */}
          <Route
            path="/dashboard"
            element={
              <ProtectedRoute>
                <DashboardLayout />
              </ProtectedRoute>
            }
          >
            <Route index element={<Dashboard />} />
            <Route path="analyzer" element={<FaceAnalyzer />} />
            <Route path="visualization" element={<Visualization />} />
            <Route path="progress" element={<Progress />} />
            <Route path="recommendations" element={<Recommendations />} />
            <Route path="history" element={<History />} />
            <Route path="settings" element={<Settings />} />
            <Route path="settings/profile" element={<Profile />} />

          </Route>

          <Route path="*" element={<Navigate to="/" />} />

        </Routes>
      </Suspense>
    </BrowserRouter>
  );
}