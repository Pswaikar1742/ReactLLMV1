import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import axios from 'axios';
import './App.css';
import DirectorProfile from './components/DirectorProfile';
import SearchInterface from './components/SearchInterface';
import CompanyDashboard from './components/CompanyDashboard';
import Navigation from './components/Navigation';
import SearchBar from './SearchBar';
import ProfileDisplay from './ProfileDisplay';

function App() {
  // Enhanced state management
  const [profileData, setProfileData] = useState(null);
  const [error, setError] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [selectedDirector, setSelectedDirector] = useState(null);
  const [searchResults, setSearchResults] = useState([]);
  const [companies, setCompanies] = useState([]);
  const [currentView, setCurrentView] = useState('search'); // 'search', 'profile', 'companies'

  useEffect(() => {
    // Load companies on app start
    fetchCompanies();
  }, []);

  const fetchCompanies = async () => {
    try {
      const response = await fetch('/companies');
      if (response.ok) {
        const data = await response.json();
        setCompanies(data);
      }
    } catch (error) {
      console.error('Error fetching companies:', error);
    }
  };

  // Enhanced search functionality for RAG
  const handleRAGSearch = async (query, filters = {}) => {
    setIsLoading(true);
    setError(null);
    try {
      const response = await fetch('/rag-query', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          query: query,
          company_filter: filters.company,
          director_filter: filters.director
        })
      });
      
      if (response.ok) {
        const data = await response.json();
        setSearchResults([data]);
        setCurrentView('search');
      }
    } catch (error) {
      console.error('RAG search error:', error);
      setError('Failed to perform search. Please try again.');
    } finally {
      setIsLoading(false);
    }
  };

  // Original search functionality (keeping for backward compatibility)
  const handleSearch = async (name) => {
    setIsLoading(true);
    setError(null);
    setProfileData(null);

    try {
      const response = await axios.get(`http://localhost:8000/api/director/${encodeURIComponent(name)}`);
      setProfileData(response.data);
      setCurrentView('profile');
    } catch (err) {
      if (err.response) {
        if (err.response.status === 404) {
          setError(`Director "${name}" not found. Please check the name and try again.`);
        } else {
          setError(`Server error: ${err.response.data?.detail || 'Something went wrong'}`);
        }
      } else if (err.request) {
        setError('Unable to connect to the server. Please make sure the backend is running.');
      } else {
        setError('An unexpected error occurred. Please try again.');
      }
    } finally {
      setIsLoading(false);
    }
  };

  const handleDirectorSelect = (director) => {
    setSelectedDirector(director);
    setCurrentView('profile');
  };

  return (
    <Router>
      <div className="App">
        <div className="app-container">
          {/* Enhanced Navigation */}
          <Navigation 
            currentView={currentView} 
            onViewChange={setCurrentView}
            companies={companies}
          />

          {/* Main Content */}
          <main className="main-content">
            {/* Search View */}
            {currentView === 'search' && (
              <>
                <header className="app-header">
                  <h1 className="app-title">Veritas: Enhanced IPO Intelligence Engine</h1>
                  <p className="app-subtitle">AI-Powered RAG System for Comprehensive Director Analysis</p>
                </header>

                <SearchInterface 
                  onSearch={handleRAGSearch}
                  onLegacySearch={handleSearch}
                  searchResults={searchResults}
                  loading={isLoading}
                  companies={companies}
                  onDirectorSelect={handleDirectorSelect}
                  error={error}
                />
              </>
            )}

            {/* Profile View */}
            {currentView === 'profile' && (
              <div className="profile-view">
                {selectedDirector ? (
                  <DirectorProfile director={selectedDirector} />
                ) : profileData ? (
                  <ProfileDisplay profile={profileData} />
                ) : (
                  <div className="no-profile-selected">
                    <p>No director selected. Please search for a director first.</p>
                    <button onClick={() => setCurrentView('search')}>
                      Go to Search
                    </button>
                  </div>
                )}
              </div>
            )}

            {/* Companies View */}
            {currentView === 'companies' && (
              <CompanyDashboard 
                companies={companies}
                onDirectorSelect={handleDirectorSelect}
                onViewChange={setCurrentView}
              />
            )}

            {/* Loading State */}
            {isLoading && (
              <div className="loading-overlay">
                <div className="loading-container">
                  <div className="loading-spinner"></div>
                  <p className="loading-text">Analyzing documents with AI...</p>
                </div>
              </div>
            )}

            {/* Error State */}
            {error && (
              <div className="error-overlay">
                <div className="error-container">
                  <div className="error-icon">⚠️</div>
                  <p className="error-message">{error}</p>
                  <button 
                    className="retry-button" 
                    onClick={() => setError(null)}
                  >
                    Dismiss
                  </button>
                </div>
              </div>
            )}
          </main>

          {/* Footer */}
          <footer className="app-footer">
            <p>Powered by Gemini AI + RAG | Enhanced IPO Due Diligence Platform</p>
          </footer>
        </div>
      </div>
    </Router>
  );
}

export default App;