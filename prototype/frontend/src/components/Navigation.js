import React from 'react';
import './Navigation.css';

const Navigation = ({ currentView, onViewChange, companies }) => {
  return (
    <nav className="navigation">
      <div className="nav-brand">
        <h2>Veritas</h2>
        <span className="nav-subtitle">IPO Intelligence</span>
      </div>
      
      <div className="nav-links">
        <button 
          className={`nav-button ${currentView === 'search' ? 'active' : ''}`}
          onClick={() => onViewChange('search')}
        >
          <span className="nav-icon">🔍</span>
          Smart Search
        </button>
        
        <button 
          className={`nav-button ${currentView === 'companies' ? 'active' : ''}`}
          onClick={() => onViewChange('companies')}
        >
          <span className="nav-icon">🏢</span>
          Companies ({companies.length})
        </button>
        
        <button 
          className={`nav-button ${currentView === 'profile' ? 'active' : ''}`}
          onClick={() => onViewChange('profile')}
        >
          <span className="nav-icon">👤</span>
          Director Profile
        </button>
      </div>
      
      <div className="nav-actions">
        <button className="nav-action-btn extract-btn">
          <span className="nav-icon">⚡</span>
          Extract All
        </button>
      </div>
    </nav>
  );
};

export default Navigation;