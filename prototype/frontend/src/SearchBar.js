import React, { useState } from 'react';
import './SearchBar.css';

function SearchBar({ onSearch }) {
  // State to manage the input field's value
  const [searchTerm, setSearchTerm] = useState('');

  // Handle form submission
  const handleSubmit = (e) => {
    e.preventDefault(); // Prevent default form submission
    
    // Only search if there's a value
    if (searchTerm.trim()) {
      onSearch(searchTerm.trim());
    }
  };

  // Handle input change
  const handleInputChange = (e) => {
    setSearchTerm(e.target.value);
  };

  // Handle clear search
  const handleClear = () => {
    setSearchTerm('');
  };

  return (
    <div className="search-bar-container">
      <form onSubmit={handleSubmit} className="search-form">
        <div className="search-input-group">
          <div className="search-input-wrapper">
            <input
              type="text"
              value={searchTerm}
              onChange={handleInputChange}
              placeholder="Enter director or company name..."
              className="search-input"
              autoComplete="off"
            />
            {searchTerm && (
              <button
                type="button"
                onClick={handleClear}
                className="clear-button"
                aria-label="Clear search"
              >
                ×
              </button>
            )}
          </div>
          <button 
            type="submit" 
            className="search-button"
            disabled={!searchTerm.trim()}
          >
            <span className="search-icon">🔍</span>
            Search
          </button>
        </div>
      </form>
      
      {/* Quick search suggestions */}
      <div className="search-suggestions">
        <p className="suggestions-label">Try searching for:</p>
        <div className="suggestion-chips">
          <button 
            className="suggestion-chip"
            onClick={() => setSearchTerm('Neha Bansal')}
          >
            Neha Bansal
          </button>
        </div>
      </div>
    </div>
  );
}

export default SearchBar;