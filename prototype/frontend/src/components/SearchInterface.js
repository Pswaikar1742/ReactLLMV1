import React, { useState } from 'react';
import './SearchInterface.css';

const SearchInterface = ({ 
  onSearch, 
  onLegacySearch, 
  searchResults, 
  loading, 
  companies, 
  onDirectorSelect, 
  error 
}) => {
  const [query, setQuery] = useState('');
  const [searchType, setSearchType] = useState('general');
  const [selectedCompany, setSelectedCompany] = useState('');
  const [advancedMode, setAdvancedMode] = useState(false);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!query.trim()) return;

    const filters = {
      company: selectedCompany,
      searchType: searchType
    };

    onSearch(query, filters);
  };

  const handleLegacySearch = (e) => {
    e.preventDefault();
    if (!query.trim()) return;
    onLegacySearch(query);
  };

  const searchTypeOptions = [
    { value: 'general', label: '🔍 General Search', desc: 'Search across all documents' },
    { value: 'director', label: '👤 Director Info', desc: 'Find director-specific information' },
    { value: 'company', label: '🏢 Company Details', desc: 'Get company information' },
    { value: 'litigation', label: '⚖️ Legal Issues', desc: 'Find litigation and legal matters' },
    { value: 'financial', label: '💰 Financial Data', desc: 'Search financial and ownership info' }
  ];

  return (
    <div className="search-interface">
      <div className="search-container">
        <div className="search-header">
          <h2>Enhanced AI Search</h2>
          <p>Ask anything about directors, companies, or IPO documents</p>
          <button 
            className="advanced-toggle"
            onClick={() => setAdvancedMode(!advancedMode)}
          >
            {advancedMode ? '📋 Simple Mode' : '⚙️ Advanced Mode'}
          </button>
        </div>

        <form onSubmit={handleSubmit} className="search-form">
          {/* Advanced Search Options */}
          {advancedMode && (
            <div className="advanced-options">
              <div className="search-type-selector">
                <label>Search Type:</label>
                <div className="type-options">
                  {searchTypeOptions.map(type => (
                    <button
                      key={type.value}
                      type="button"
                      className={`type-option ${searchType === type.value ? 'selected' : ''}`}
                      onClick={() => setSearchType(type.value)}
                      title={type.desc}
                    >
                      {type.label}
                    </button>
                  ))}
                </div>
              </div>

              <div className="company-filter">
                <label htmlFor="company-select">Company Filter:</label>
                <select 
                  id="company-select"
                  value={selectedCompany} 
                  onChange={(e) => setSelectedCompany(e.target.value)}
                  className="company-select"
                >
                  <option value="">All Companies</option>
                  {companies.map(company => (
                    <option key={company.company_name} value={company.company_name}>
                      {company.company_name} ({company.total_directors} directors)
                    </option>
                  ))}
                </select>
              </div>
            </div>
          )}

          {/* Main Search Input */}
          <div className="search-input-container">
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder={
                searchType === 'director' ? "e.g., Tell me about Neha Bansal's experience and qualifications" :
                searchType === 'company' ? "e.g., What is the ownership structure of Lenskart Solutions?" :
                searchType === 'litigation' ? "e.g., Are there any pending legal cases against the directors?" :
                searchType === 'financial' ? "e.g., What are the related party transactions?" :
                "e.g., Who are the independent directors with audit committee experience?"
              }
              className="search-input"
              disabled={loading}
            />
            <div className="search-buttons">
              <button 
                type="submit" 
                className="search-btn primary"
                disabled={loading || !query.trim()}
              >
                {loading ? '🔄 Searching...' : '🚀 AI Search'}
              </button>
              <button 
                type="button" 
                onClick={handleLegacySearch}
                className="search-btn secondary"
                disabled={loading || !query.trim()}
              >
                📋 Legacy Search
              </button>
            </div>
          </div>
        </form>

        {/* Search Suggestions */}
        <div className="search-suggestions">
          <p>Try asking:</p>
          <div className="suggestion-chips">
            {[
              "Who are the directors with litigation history?",
              "Show me all independent directors",
              "What companies have related party transactions?",
              "Tell me about director qualifications",
              "Which directors have audit committee experience?"
            ].map((suggestion, index) => (
              <button
                key={index}
                className="suggestion-chip"
                onClick={() => setQuery(suggestion)}
                disabled={loading}
              >
                {suggestion}
              </button>
            ))}
          </div>
        </div>
      </div>

      {/* Search Results */}
      {searchResults.length > 0 && (
        <div className="search-results">
          <h3>Search Results</h3>
          {searchResults.map((result, index) => (
            <div key={index} className="search-result">
              <div className="result-header">
                <span className="result-confidence">
                  Confidence: {Math.round((result.confidence || 0.85) * 100)}%
                </span>
                <span className="result-time">
                  Query time: {result.query_time?.toFixed(2)}s
                </span>
              </div>
              
              <div className="result-content">
                <div className="result-answer">
                  <h4>AI Analysis:</h4>
                  <div className="answer-text">
                    {result.answer}
                  </div>
                </div>
                
                {result.source_documents && result.source_documents.length > 0 && (
                  <div className="result-sources">
                    <h5>Source Documents:</h5>
                    <div className="sources-grid">
                      {result.source_documents.map((source, idx) => (
                        <div key={idx} className="source-item">
                          <div className="source-header">
                            <strong>{source.metadata?.company || 'Unknown Company'}</strong>
                            <span className="source-file">
                              {source.metadata?.source || 'Document'}
                            </span>
                          </div>
                          <div className="source-content">
                            {source.content?.substring(0, 200)}...
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Welcome State */}
      {searchResults.length === 0 && !loading && !error && (
        <div className="welcome-state">
          <div className="welcome-content">
            <h3>🎯 Intelligent Document Search</h3>
            <p>Our enhanced AI system can answer complex questions about:</p>
            
            <div className="capability-grid">
              <div className="capability-card">
                <div className="capability-icon">👥</div>
                <h4>Director Information</h4>
                <ul>
                  <li>Professional experience & qualifications</li>
                  <li>Board committee memberships</li>
                  <li>Independence status & tenure</li>
                  <li>Cross-company directorships</li>
                </ul>
              </div>
              
              <div className="capability-card">
                <div className="capability-icon">⚖️</div>
                <h4>Legal & Compliance</h4>
                <ul>
                  <li>Litigation history & status</li>
                  <li>Regulatory enforcement actions</li>
                  <li>SEBI orders & penalties</li>
                  <li>Compliance track record</li>
                </ul>
              </div>
              
              <div className="capability-card">
                <div className="capability-icon">💼</div>
                <h4>Financial Analysis</h4>
                <ul>
                  <li>Ownership structures & control</li>
                  <li>Related party transactions</li>
                  <li>Share holdings & voting rights</li>
                  <li>Financial relationships</li>
                </ul>
              </div>
              
              <div className="capability-card">
                <div className="capability-icon">🏢</div>
                <h4>Company Intelligence</h4>
                <ul>
                  <li>Corporate governance practices</li>
                  <li>Management structure</li>
                  <li>Business operations & risks</li>
                  <li>Strategic initiatives</li>
                </ul>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default SearchInterface;