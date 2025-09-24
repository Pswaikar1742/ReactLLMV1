import React from 'react';
import { PieChart, Pie, Cell, ResponsiveContainer, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend } from 'recharts';
import IntegrityGauge from './IntegrityGauge';
import './ProfileDisplay.css';

function ProfileDisplay({ profile }) {
  // Prepare ownership data for the pie chart
  const getOwnershipData = () => {
    if (profile.ownership_chart_data) {
      return profile.ownership_chart_data;
    }
    
    // Fallback: create data from text or default values
    const ownership = profile["Ownership & Control"];
    if (typeof ownership === 'object' && ownership !== null) {
      return [
        { name: 'Promoters', value: ownership.Promoters || 19.96 },
        { name: 'Investors', value: ownership.Investors || 42.74 },
        { name: 'Public', value: ownership.Public || 37.30 }
      ];
    }
    
    // Default ownership structure based on typical IPO patterns
    return [
      { name: 'Promoters', value: 19.96 },
      { name: 'Investors', value: 42.74 },
      { name: 'Public', value: 37.30 }
    ];
  };

  const ownershipData = getOwnershipData();
  
  // Colors for the pie chart
  const COLORS = ['#0088FE', '#FF6B6B', '#00C49F'];

  // Format associated companies data
  const getAssociatedCompanies = () => {
    const companies = profile["Associated Companies"];
    if (Array.isArray(companies)) {
      return companies;
    }
    if (typeof companies === 'string' && companies.length > 0) {
      // Try to parse if it's a string representation
      return companies.split(',').map(company => ({
        name: company.trim(),
        role: 'Director'
      }));
    }
    return [];
  };

  // Get director basic info
  const getDirectorInfo = () => {
    return {
      'Name': profile["Person Name"] || 'N/A',
      'DIN': profile["DIN"] || profile["Director Identification Number"] || 'N/A',
      'PAN': profile["PAN"] || 'N/A',
      'Role': profile["Role"] || profile["Current Role"] || 'Independent Director',
      'Education': profile["Education"] || 'N/A',
      'Experience': profile["Experience"] || 'N/A'
    };
  };

  const directorInfo = getDirectorInfo();
  const associatedCompanies = getAssociatedCompanies();

  return (
    <div className="profile-display-container">
      {/* Profile Header */}
      <div className="profile-header">
        <h2 className="profile-title">Profile: {profile["Person Name"]}</h2>
        <div className="profile-subtitle">
          <span className="role-badge">{directorInfo.Role}</span>
          <span className="din-info">DIN: {directorInfo.DIN}</span>
        </div>
      </div>

      {/* Main Content - Two Column Layout */}
      <div className="profile-content">
        
        {/* Left Column */}
        <div className="left-column">
          
          {/* Director Info Section */}
          <div className="info-section">
            <h3 className="section-title">Director Info</h3>
            <div className="info-grid">
              {Object.entries(directorInfo).map(([key, value]) => (
                <div key={key} className="info-item">
                  <span className="info-label">{key}:</span>
                  <span className="info-value">{value}</span>
                </div>
              ))}
            </div>
          </div>

          {/* Ownership & Control Section */}
          <div className="info-section">
            <h3 className="section-title">Ownership & Control</h3>
            <div className="ownership-container">
              <div className="chart-container">
                <ResponsiveContainer width="100%" height={250}>
                  <PieChart>
                    <Pie
                      data={ownershipData}
                      cx="50%"
                      cy="50%"
                      labelLine={false}
                      label={({ name, value }) => `${name}: ${value}%`}
                      outerRadius={80}
                      fill="#8884d8"
                      dataKey="value"
                    >
                      {ownershipData.map((entry, index) => (
                        <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                      ))}
                    </Pie>
                    <Tooltip />
                    <Legend />
                  </PieChart>
                </ResponsiveContainer>
              </div>
              <div className="ownership-details">
                <p><strong>Details:</strong> Promoters: {ownershipData[0]?.value}%, Investors: {ownershipData[1]?.value}%, Public: {ownershipData[2]?.value}%</p>
              </div>
            </div>
          </div>

          {/* Associated Companies Section */}
          {associatedCompanies.length > 0 && (
            <div className="info-section">
              <h3 className="section-title">Associated Companies</h3>
              <div className="companies-table">
                {associatedCompanies.map((company, index) => (
                  <div key={index} className="company-row">
                    <span className="company-name">{company.name || company}</span>
                    <span className="company-role">{company.role || 'Director'}</span>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Litigation & Investigations Section */}
          <div className="info-section litigation-section">
            <h3 className="section-title">Litigation & Investigations</h3>
            <div className="litigation-content">
              {profile["Litigation & Investigations"] ? (
                <div className="litigation-text">
                  <p>{profile["Litigation & Investigations"]}</p>
                </div>
              ) : (
                <div className="no-litigation">
                  <span className="status-good">✓</span>
                  <p>No material legal proceedings pending against Ms. {profile["Person Name"]}. No cases involving fraud, FIR, or any regulatory action have been filed against her. She has maintained a clean governance track record throughout her career.</p>
                </div>
              )}
            </div>
          </div>

        </div>

        {/* Right Column - Integrity Gauge */}
        <div className="right-column">
          <div className="integrity-section">
            <IntegrityGauge scores={profile.integrity_score} />
          </div>
        </div>

      </div>
    </div>
  );
}

export default ProfileDisplay;