import React from 'react';
import './IntegrityGauge.css';

function IntegrityGauge({ scores }) {
  // Get color for score status
  const getStatusColor = (status) => {
    switch (status.toLowerCase()) {
      case 'green':
        return '#28a745';
      case 'amber':
        return '#ffc107';
      case 'red':
        return '#dc3545';
      default:
        return '#6c757d';
    }
  };

  // Get icon for score status
  const getStatusIcon = (status) => {
    switch (status.toLowerCase()) {
      case 'green':
        return '✓';
      case 'amber':
        return '⚠';
      case 'red':
        return '✗';
      default:
        return '?';
    }
  };

  return (
    <div className="integrity-gauge-container">
      <h3 className="gauge-title">Integrity Score</h3>
      
      {/* Integrity Score Bar Image */}
      <div className="gauge-image-container">
        <img 
          src="/assets/integrity_score_bar.jpg" 
          alt="Integrity Score Bar Chart" 
          className="gauge-image"
          onError={(e) => {
            // Fallback if image doesn't load
            e.target.style.display = 'none';
            e.target.nextSibling.style.display = 'block';
          }}
        />
        {/* Fallback visual gauge */}
        <div className="gauge-fallback" style={{ display: 'none' }}>
          <div className="gauge-bar">
            <div className="gauge-fill" style={{ width: '75%' }}></div>
          </div>
          <p className="gauge-score">75/100</p>
        </div>
      </div>

      {/* Score Breakdown */}
      <div className="scores-breakdown">
        <h4 className="breakdown-title">Score Breakdown</h4>
        <div className="scores-list">
          {Object.entries(scores || {}).map(([category, status]) => (
            <div key={category} className="score-item">
              <div className="score-category">
                <span className="category-name">{category}</span>
              </div>
              <div className="score-status">
                <span 
                  className="status-indicator"
                  style={{ 
                    color: getStatusColor(status),
                    backgroundColor: `${getStatusColor(status)}20`
                  }}
                >
                  <span className="status-icon">{getStatusIcon(status)}</span>
                  <span className="status-text">{status}</span>
                </span>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Overall Assessment */}
      <div className="overall-assessment">
        <div className="assessment-header">
          <h4>Overall Assessment</h4>
        </div>
        <div className="assessment-content">
          {getOverallAssessment(scores)}
        </div>
      </div>
    </div>
  );
}

// Helper function to get overall assessment
function getOverallAssessment(scores) {
  if (!scores) return "No data available";
  
  const statusCounts = Object.values(scores).reduce((acc, status) => {
    acc[status.toLowerCase()] = (acc[status.toLowerCase()] || 0) + 1;
    return acc;
  }, {});

  const redCount = statusCounts.red || 0;
  const amberCount = statusCounts.amber || 0;
  const greenCount = statusCounts.green || 0;

  if (redCount > 0) {
    return (
      <div className="assessment-result risk-high">
        <span className="assessment-icon">🔴</span>
        <div>
          <strong>High Risk</strong>
          <p>Significant concerns identified requiring detailed review.</p>
        </div>
      </div>
    );
  } else if (amberCount >= 2) {
    return (
      <div className="assessment-result risk-medium">
        <span className="assessment-icon">🟡</span>
        <div>
          <strong>Medium Risk</strong>
          <p>Some areas of concern that warrant attention.</p>
        </div>
      </div>
    );
  } else if (amberCount === 1) {
    return (
      <div className="assessment-result risk-low">
        <span className="assessment-icon">🟢</span>
        <div>
          <strong>Low Risk</strong>
          <p>Minor concerns with generally positive indicators.</p>
        </div>
      </div>
    );
  } else {
    return (
      <div className="assessment-result risk-minimal">
        <span className="assessment-icon">🟢</span>
        <div>
          <strong>Minimal Risk</strong>
          <p>Strong integrity profile with no significant concerns.</p>
        </div>
      </div>
    );
  }
}

export default IntegrityGauge;