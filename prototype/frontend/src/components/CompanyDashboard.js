import React, { useState, useEffect } from 'react';
import './CompanyDashboard.css';

const CompanyDashboard = ({ companies, onDirectorSelect, onViewChange }) => {
  const [selectedCompany, setSelectedCompany] = useState(null);
  const [companyDirectors, setCompanyDirectors] = useState([]);
  const [loading, setLoading] = useState(false);
  const [extractionStatus, setExtractionStatus] = useState('idle'); // 'idle', 'running', 'completed'

  const handleCompanySelect = async (company) => {
    setSelectedCompany(company);
    setLoading(true);
    
    try {
      const response = await fetch(`/company/${encodeURIComponent(company.company_name)}/directors`);
      if (response.ok) {
        const data = await response.json();
        setCompanyDirectors(data.directors || []);
      }
    } catch (error) {
      console.error('Error fetching company directors:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleExtractAll = async () => {
    setExtractionStatus('running');
    
    try {
      const response = await fetch('/extract-all-companies', {
        method: 'POST'
      });
      
      if (response.ok) {
        const result = await response.json();
        setExtractionStatus('completed');
        alert(`Extraction completed! Processed ${result.companies_processed} companies with ${result.total_directors} directors.`);
        // Refresh companies list
        window.location.reload();
      } else {
        throw new Error('Extraction failed');
      }
    } catch (error) {
      console.error('Extraction error:', error);
      setExtractionStatus('idle');
      alert('Extraction failed. Please try again.');
    }
  };

  const renderDirectorCard = (director, index) => {
    const getIntegrityColor = (factor) => {
      switch(factor?.toLowerCase()) {
        case 'green': return '#27ae60';
        case 'amber': return '#f39c12';
        case 'red': return '#e74c3c';
        case 'yellow': return '#f1c40f';
        default: return '#95a5a6';
      }
    };

    const integrityFactors = director.Integrity_Score_Factors || {};
    const hasLitigation = director.Litigation_Investigations?.Pending_Litigation > 0;
    const hasRPT = director.Related_Party_Transactions?.length > 0;

    return (
      <div key={index} className="director-card">
        <div className="director-card-header">
          <h4>{director['Person Name'] || 'Unknown Director'}</h4>
          <div className="director-badges">
            {director['Independence status'] && (
              <span className={`status-badge ${director['Independence status'].toLowerCase().includes('independent') ? 'independent' : 'executive'}`}>
                {director['Independence status']}
              </span>
            )}
            {hasLitigation && (
              <span className="warning-badge">⚠️ Litigation</span>
            )}
          </div>
        </div>

        <div className="director-details">
          <div className="detail-row">
            <span className="detail-label">DIN:</span>
            <span className="detail-value">{director.DIN || 'N/A'}</span>
          </div>
          <div className="detail-row">
            <span className="detail-label">PAN:</span>
            <span className="detail-value">{director.PAN || 'N/A'}</span>
          </div>
          <div className="detail-row">
            <span className="detail-label">Committee:</span>
            <span className="detail-value">{director['Committee memberships'] || 'N/A'}</span>
          </div>
        </div>

        {Object.keys(integrityFactors).length > 0 && (
          <div className="integrity-preview">
            <h5>Integrity Factors:</h5>
            <div className="integrity-dots">
              {Object.entries(integrityFactors).map(([factor, score]) => (
                <div 
                  key={factor}
                  className="integrity-dot"
                  style={{ backgroundColor: getIntegrityColor(score) }}
                  title={`${factor}: ${score}`}
                ></div>
              ))}
            </div>
          </div>
        )}

        <div className="director-actions">
          <button 
            className="view-profile-btn"
            onClick={() => {
              onDirectorSelect({ director_data: director, company: selectedCompany.company_name });
              onViewChange('profile');
            }}
          >
            📋 View Full Profile
          </button>
        </div>
      </div>
    );
  };

  return (
    <div className="company-dashboard">
      <div className="dashboard-header">
        <div className="header-content">
          <h1>📊 Company Intelligence Dashboard</h1>
          <p>Comprehensive view of all companies and their directors</p>
        </div>
        <div className="header-actions">
          <button 
            className="extract-all-btn"
            onClick={handleExtractAll}
            disabled={extractionStatus === 'running'}
          >
            {extractionStatus === 'running' ? '⏳ Extracting...' : '⚡ Extract All Companies'}
          </button>
        </div>
      </div>

      <div className="dashboard-content">
        {/* Companies Overview */}
        <div className="companies-section">
          <h2>Companies Overview ({companies.length})</h2>
          <div className="companies-grid">
            {companies.map((company, index) => (
              <div 
                key={index} 
                className={`company-card ${selectedCompany?.company_name === company.company_name ? 'selected' : ''}`}
                onClick={() => handleCompanySelect(company)}
              >
                <div className="company-header">
                  <h3>{company.company_name}</h3>
                  <span className="director-count">
                    {company.total_directors} Directors
                  </span>
                </div>
                
                <div className="company-stats">
                  <div className="stat-item">
                    <span className="stat-icon">📄</span>
                    <div className="stat-info">
                      <span className="stat-value">{company.document_count}</span>
                      <span className="stat-label">Documents</span>
                    </div>
                  </div>
                  
                  <div className="stat-item">
                    <span className="stat-icon">🕒</span>
                    <div className="stat-info">
                      <span className="stat-value">
                        {new Date(company.last_updated).toLocaleDateString()}
                      </span>
                      <span className="stat-label">Last Updated</span>
                    </div>
                  </div>
                </div>

                <div className="company-actions">
                  <button className="company-action-btn">
                    View Details →
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Selected Company Directors */}
        {selectedCompany && (
          <div className="directors-section">
            <div className="section-header">
              <h2>
                Directors of {selectedCompany.company_name}
              </h2>
              <span className="directors-count">
                {companyDirectors.length} Directors Found
              </span>
            </div>

            {loading ? (
              <div className="loading-state">
                <div className="loading-spinner"></div>
                <p>Loading director information...</p>
              </div>
            ) : companyDirectors.length > 0 ? (
              <div className="directors-grid">
                {companyDirectors.map((director, index) => renderDirectorCard(director, index))}
              </div>
            ) : (
              <div className="no-directors-state">
                <h3>No Directors Found</h3>
                <p>No director information is available for {selectedCompany.company_name}.</p>
                <button 
                  className="extract-btn"
                  onClick={handleExtractAll}
                >
                  🔄 Try Extracting Data
                </button>
              </div>
            )}
          </div>
        )}

        {/* Dashboard Statistics */}
        <div className="dashboard-stats">
          <h2>Platform Statistics</h2>
          <div className="stats-grid">
            <div className="stat-card">
              <div className="stat-icon">🏢</div>
              <div className="stat-content">
                <span className="stat-number">{companies.length}</span>
                <span className="stat-title">Total Companies</span>
              </div>
            </div>
            
            <div className="stat-card">
              <div className="stat-icon">👥</div>
              <div className="stat-content">
                <span className="stat-number">
                  {companies.reduce((sum, company) => sum + company.total_directors, 0)}
                </span>
                <span className="stat-title">Total Directors</span>
              </div>
            </div>
            
            <div className="stat-card">
              <div className="stat-icon">📊</div>
              <div className="stat-content">
                <span className="stat-number">
                  {companies.reduce((sum, company) => sum + company.document_count, 0)}
                </span>
                <span className="stat-title">Documents Processed</span>
              </div>
            </div>
            
            <div className="stat-card">
              <div className="stat-icon">🎯</div>
              <div className="stat-content">
                <span className="stat-number">85%</span>
                <span className="stat-title">Average Accuracy</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Extraction Status Modal */}
      {extractionStatus === 'running' && (
        <div className="extraction-modal">
          <div className="modal-content">
            <h3>🔄 Extracting Company Data</h3>
            <p>Processing all documents with AI...</p>
            <div className="progress-bar">
              <div className="progress-fill"></div>
            </div>
            <p className="progress-text">This may take several minutes...</p>
          </div>
        </div>
      )}
    </div>
  );
};

export default CompanyDashboard;