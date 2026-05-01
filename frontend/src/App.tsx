import React from 'react';
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom';
import { Provider } from 'react-redux';
import { Toaster } from 'react-hot-toast';
import { store } from './store';
import { Dashboard, LogInteractionPage } from './pages';
import './index.css';

function App() {
  return (
    <Provider store={store}>
      <BrowserRouter>
        <div className="min-h-screen bg-gray-50">
          {/* Navigation */}
          <nav className="bg-white shadow-sm sticky top-0 z-50">
            <div className="max-w-7xl mx-auto px-4 py-3 flex justify-between items-center">
              <Link to="/" className="text-2xl font-bold text-blue-600">
                🏥 HCP CRM
              </Link>
              <div className="space-x-4">
                <Link to="/" className="text-gray-700 hover:text-blue-600 font-medium">
                  Dashboard
                </Link>
                <Link to="/log" className="text-gray-700 hover:text-blue-600 font-medium">
                  Log Interaction
                </Link>
              </div>
            </div>
          </nav>

          {/* Routes */}
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/log" element={<LogInteractionPage />} />
          </Routes>

          {/* Toast Notifications */}
          <Toaster position="top-right" />
        </div>
      </BrowserRouter>
    </Provider>
  );
}

export default App;
