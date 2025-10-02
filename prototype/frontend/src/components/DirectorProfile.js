import React from 'react';
import './DirectorProfile.css';

const DirectorProfile = ({ director }) => {
  if (!director) {
    return (
      <div className="no-director">
        <h3>No Director Selected</h3>
        <p>Please select a director from the search results or company view.</p>
      </div>
    );
  }

  // Handle both direct director data and nested company data
  const directorData = director.director_data || director;
  const companyName = director.company || directorData.Company_Name || 'Unknown Company';

  const renderInfoCard = (title, data, icon) => {
    if (!data) return null;

    return (
      <div className="info-card">
        <div className="card-header">
          <span className="card-icon">{icon}</span>
          <h3>{title}</h3>
        </div>
        <div className="card-content">
          {typeof data === 'object' ? (
            Object.entries(data).map(([key, value]) => (
              <div key={key} className="info-row">
                <span className="info-label">{key.replace(/_/g, ' ')}:</span>
                <span className="info-value">
                  {typeof value === 'object' ? JSON.stringify(value) : value || 'N/A'}
                </span>
              </div>
            ))
          ) : (
            <p>{data}</p>
          )}
        </div>
      </div>
    );
  };

  const renderIntegrityScore = () => {
    const integrityData = directorData.Integrity_Score_Factors;
    if (!integrityData) return null;

    const scoreMapping = {
      'Green': { color: '#27ae60', percentage: 85 },
      'Amber': { color: '#f39c12', percentage: 65 },
      'Red': { color: '#e74c3c', percentage: 35 },
      'Yellow': { color: '#f1c40f', percentage: 55 }
    };

    return (
      <div className="integrity-score-section">
        <h3>🎯 Integrity Score Analysis</h3>
        <div className="score-grid">
          {Object.entries(integrityData).map(([metric, score]) => {
            const scoreInfo = scoreMapping[score] || { color: '#95a5a6', percentage: 50 };
            return (
              <div key={metric} className="score-item">
                <div className="score-label">
                  {metric.replace(/_/g, ' ')}
                </div>
                <div className="score-bar-container">
                  <div 
                    className="score-bar"
                    style={{ 
                      width: `${scoreInfo.percentage}%`,
                      backgroundColor: scoreInfo.color
                    }}
                  ></div>
                </div>
                <div className="score-status" style={{ color: scoreInfo.color }}>
                  {score} ({scoreInfo.percentage}%)
                </div>
              </div>
            );
          })}
        </div>
      </div>
    );
  };

  const renderAssociatedCompanies = () => {
    const companies = directorData.Associated_Companies || [];
    if (!Array.isArray(companies) || companies.length === 0) return null;

    return (
      <div className="info-card">
        <div className="card-header">
          <span className="card-icon">🏢</span>
          <h3>Associated Companies</h3>
        </div>
        <div className="companies-grid">
          {companies.map((company, index) => (
            <div key={index} className="company-item">
              <div className="company-header">
                <strong>{company.name || company.Company_Name || 'Unknown Company'}</strong>
                <span className="company-role">
                  {company.role || company.Role || 'Director'}
                </span>
              </div>
              <div className="company-details">
                <div className="company-tenure">
                  Tenure: {company.tenure || company.Tenure || 'Not specified'}
                </div>
                <div className="company-address">
                  📍 {company.address || company.Address || 'Address not specified'}
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    );
  };

  const renderLitigationInfo = () => {
    const litigation = directorData.Litigation_Investigations;
    if (!litigation) return null;

    return (
      <div className="info-card litigation-card">
        <div className="card-header">
          <span className="card-icon">⚖️</span>
          <h3>Litigation & Investigations</h3>
        </div>
        <div className="litigation-content">
          <div className="litigation-summary">
            <div className="litigation-stat">
              <span className="stat-number">{litigation.Pending_Litigation || 0}</span>
              <span className="stat-label">Pending Cases</span>
            </div>
            <div className="litigation-stat">
              <span className="stat-number">{litigation.Past_Material_Proceedings || 0}</span>
              <span className="stat-label">Past Proceedings</span>
            </div>
            <div className="litigation-stat">
              <span className="stat-number">{litigation.Arbitration || 0}</span>
              <span className="stat-label">Arbitration Cases</span>
            </div>
          </div>
          {litigation.Details && (
            <div className="litigation-details">
              <h4>Case Details:</h4>
              <p>{litigation.Details}</p>
            </div>
          )}
          {litigation.Type && (
            <div className="litigation-type">
              <strong>Type:</strong> {litigation.Type}
            </div>
          )}
        </div>
      </div>
    );
  };

  const renderOwnershipControl = () => {
    const ownership = directorData.Ownership_Control;
    if (!ownership) return null;

    return (
      <div className="info-card ownership-card">
        <div className="card-header">
          <span className="card-icon">📊</span>
          <h3>Ownership & Control (SBO)</h3>
        </div>
        <div className="ownership-grid">
          <div className="ownership-item">
            <div className="ownership-label">Promoters</div>
            <div className="ownership-percentage">
              {ownership.Promoters_Percentage || 0}%
            </div>
          </div>
          <div className="ownership-item">
            <div className="ownership-label">Public</div>
            <div className="ownership-percentage">
              {ownership.Public_Percentage || 0}%
            </div>
          </div>
          <div className="ownership-item">
            <div className="ownership-label">Institutional</div>
            <div className="ownership-percentage">
              {ownership.Institutional_Investors || 0}%
            </div>
          </div>
          <div className="ownership-item">
            <div className="ownership-label">Foreign</div>
            <div className="ownership-percentage">
              {ownership.Foreign_Investors || 0}%
            </div>
          </div>
        </div>
      </div>
    );
  };

  return (
    <div className="director-profile">
      <div className="profile-header">
        <div className="director-info">
          <h1 className="director-name">
            {directorData['Person Name'] || directorData.name || 'Unknown Director'}
          </h1>
          <div className="director-meta">
            <span className="company-tag">{companyName}</span>
            <span className="role-tag">
              {directorData.Independence_Status || directorData['Independence status'] || 'Director'}
            </span>
          </div>
        </div>
        <div className="profile-actions">
          <button className="action-btn export-btn">📄 Export Report</button>
          <button className="action-btn refresh-btn">🔄 Refresh Data</button>
        </div>
      </div>

      <div className="profile-content">
        {/* Basic Information */}
        <div className="basic-info-grid">
          <div className="info-card basic-info">
            <div className="card-header">
              <span className="card-icon">👤</span>
              <h3>Director Info</h3>
            </div>
            <div className="card-content">
              <div className="info-row">
                <span className="info-label">Person Name:</span>
                <span className="info-value">{directorData['Person Name'] || 'N/A'}</span>
              </div>
              <div className="info-row">
                <span className="info-label">PAN:</span>
                <span className="info-value">{directorData.PAN || 'N/A'}</span>
              </div>
              <div className="info-row">
                <span className="info-label">DIN:</span>
                <span className="info-value">{directorData.DIN || 'N/A'}</span>
              </div>
              <div className="info-row">
                <span className="info-label">Committee memberships:</span>
                <span className="info-value">{directorData['Committee memberships'] || 'N/A'}</span>
              </div>
              <div className="info-row">
                <span className="info-label">Independence status:</span>
                <span className="info-value">{directorData['Independence status'] || 'N/A'}</span>
              </div>
            </div>
          </div>
        </div>

        {/* Associated Companies */}
        {renderAssociatedCompanies()}

        {/* Ownership & Control */}
        {renderOwnershipControl()}

        {/* Related Party Transactions */}
        {directorData.Related_Party_Transactions && (
          <div className="info-card">
            <div className="card-header">
              <span className="card-icon">🔄</span>
              <h3>Related Party Transactions</h3>
            </div>
            <div className="card-content">
              {Array.isArray(directorData.Related_Party_Transactions) ? (
                <div className="rpt-grid">
                  {directorData.Related_Party_Transactions.map((rpt, index) => (
                    <div key={index} className="rpt-item">
                      <div className="rpt-details">
                        <strong>Nature:</strong> {rpt.nature || rpt.Nature || 'N/A'}<br/>
                        <strong>Counterparty:</strong> {rpt.counterparty || rpt.Counterparty || 'N/A'}<br/>
                        <strong>Amount:</strong> {rpt.amount || rpt.Amount || 'N/A'}<br/>
                        <strong>Year:</strong> {rpt.year || rpt.Financial_Year || 'N/A'}
                      </div>
                    </div>
                  ))}
                </div>
              ) : (
                <p>{JSON.stringify(directorData.Related_Party_Transactions)}</p>
              )}
            </div>
          </div>
        )}

        {/* Regulatory & Enforcement */}
        {directorData.Regulatory_Enforcement && (
          <div className="info-card regulatory-card">
            <div className="card-header">
              <span className="card-icon">🛡️</span>
              <h3>Regulatory & Enforcement</h3>
            </div>
            <div className="card-content">
              <div className="regulatory-status">
                <div><strong>Status:</strong> {directorData.Regulatory_Enforcement.Status || 'N/A'}</div>
                {directorData.Regulatory_Enforcement.SEBI_Orders && (
                  <div><strong>SEBI Orders:</strong> {JSON.stringify(directorData.Regulatory_Enforcement.SEBI_Orders)}</div>
                )}
                {directorData.Regulatory_Enforcement.Penalties && (
                  <div><strong>Penalties:</strong> {JSON.stringify(directorData.Regulatory_Enforcement.Penalties)}</div>
                )}
              </div>
            </div>
          </div>
        )}

        {/* Litigation Information */}
        {renderLitigationInfo()}

        {/* Professional Experience */}
        {directorData.Professional_Experience && (
          <div className="info-card">
            <div className="card-header">
              <span className="card-icon">💼</span>
              <h3>Professional Experience</h3>
            </div>
            <div className="card-content">
              {Array.isArray(directorData.Professional_Experience) ? (
                directorData.Professional_Experience.map((exp, index) => (
                  <div key={index} className="experience-item">
                    {typeof exp === 'object' ? JSON.stringify(exp) : exp}
                  </div>
                ))
              ) : (
                <p>{directorData.Professional_Experience}</p>
              )}
            </div>
          </div>
        )}

        {/* Education Background */}
        {directorData.Education_Background && (
          <div className="info-card">
            <div className="card-header">
              <span className="card-icon">🎓</span>
              <h3>Education Background</h3>
            </div>
            <div className="card-content">
              <p>{directorData.Education_Background}</p>
            </div>
          </div>
        )}

        {/* Integrity Score */}
        {renderIntegrityScore()}
      </div>
    </div>
  );
};

export default DirectorProfile;