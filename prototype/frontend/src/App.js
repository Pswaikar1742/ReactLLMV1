import React, { useState } from 'react';
import axios from 'axios';
import SearchBar from './SearchBar';
import ProfileDisplay from './ProfileDisplay';
import './App.css';

function App() {
  // State management for the application
  const [profileData, setProfileData] = useState(null);
  const [error, setError] = useState(null);
  const [isLoading, setIsLoading] = useState(false);

  // Handle search functionality
  const handleSearch = async (name) => {
    // Set loading state and clear any previous errors
    setIsLoading(true);
    setError(null);
    setProfileData(null);

    try {
      // Make API request to backend
      const response = await axios.get(`http://localhost:8000/api/director/${encodeURIComponent(name)}`);
      
      // On success, set profile data
      setProfileData(response.data);
      
    } catch (err) {
      // Handle different types of errors
      if (err.response) {
        // Server responded with error status
        if (err.response.status === 404) {
          setError(`Director "${name}" not found. Please check the name and try again.`);
        } else {
          setError(`Server error: ${err.response.data?.detail || 'Something went wrong'}`);
        }
      } else if (err.request) {
        // Network error
        setError('Unable to connect to the server. Please make sure the backend is running.');
      } else {
        // Other error
        setError('An unexpected error occurred. Please try again.');
      }
    } finally {
      // Always set loading to false
      setIsLoading(false);
    }
  };

  return (
    <div className="App">
      <div className="app-container">
        {/* Main title */}
        <header className="app-header">
          <h1 className="app-title">Veritas: IPO Intelligence Engine</h1>
          <p className="app-subtitle">AI-Powered Director Due Diligence Platform</p>
        </header>

        {/* Search Bar */}
        <div className="search-section">
          <SearchBar onSearch={handleSearch} />
        </div>

        {/* Content area with conditional rendering */}
        <div className="content-area">
          {isLoading && (
            <div className="loading-container">
              <div className="loading-spinner"></div>
              <p className="loading-text">Analyzing director profile...</p>
            </div>
          )}

          {error && (
            <div className="error-container">
              <div className="error-icon">⚠️</div>
              <p className="error-message">{error}</p>
              <button 
                className="retry-button" 
                onClick={() => setError(null)}
              >
                Try Another Search
              </button>
            </div>
          )}

          {profileData && !isLoading && !error && (
            <ProfileDisplay profile={profileData} />
          )}

          {!profileData && !isLoading && !error && (
            <div className="welcome-container">
              <div className="welcome-content">
                <h2>Welcome to Veritas</h2>
                <p>Enter a director's name to analyze their profile and integrity score.</p>
                <div className="feature-highlights">
                  <div className="feature">
                    <span className="feature-icon">🔍</span>
                    <span>Comprehensive Director Analysis</span>
                  </div>
                  <div className="feature">
                    <span className="feature-icon">📊</span>
                    <span>Real-time Integrity Scoring</span>
                  </div>
                  <div className="feature">
                    <span className="feature-icon">⚖️</span>
                    <span>Litigation & Risk Assessment</span>
                  </div>
                </div>
              </div>
            </div>
          )}
        </div>

        {/* Footer */}
        <footer className="app-footer">
          <p>Powered by Gemini AI | Built for IPO Due Diligence</p>
        </footer>
      </div>
    </div>
  );
}

export default App;