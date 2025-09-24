# Veritas: IPO Intelligence Engine

![Veritas Banner](https://img.shields.io/badge/Veritas-IPO%20Intelligence-blue?style=for-the-badge&logo=chart-line)

## Overview

Veritas is an AI-powered IPO Intelligence Engine designed to streamline director due diligence processes. Built with React frontend and FastAPI backend, it leverages Google's Gemini AI to analyze DRHP (Draft Red Herring Prospectus) documents and provide comprehensive director profiles with integrity scoring.

### 🎯 Key Features

- **AI-Powered Analysis**: Uses Google Gemini to extract and analyze director information from complex financial documents
- **Real-time Integrity Scoring**: Automated calculation of integrity scores based on litigation, governance, and transparency factors
- **Interactive Dashboard**: Modern React interface with responsive design and data visualizations
- **Comprehensive Profiling**: Detailed director profiles including education, experience, ownership structure, and litigation history
- **Scalable Architecture**: Microservices-based design with FastAPI backend and React frontend

## 🏗️ System Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Backend       │    │   AI Engine     │
│   (React)       │◄──►│   (FastAPI)     │◄──►│   (Gemini AI)   │
│                 │    │                 │    │                 │
│ • Search UI     │    │ • Data API      │    │ • PDF Analysis  │
│ • Profile View  │    │ • Score Calc    │    │ • Data Extract  │
│ • Charts        │    │ • CORS          │    │ • NLP Process   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 │
                    ┌─────────────────┐
                    │   Data Layer    │
                    │                 │
                    │ • PDF Files     │
                    │ • Excel Schema  │
                    │ • JSON Cache    │
                    └─────────────────┘
```

## 🚀 Quick Start

### Prerequisites

- **Backend**: Python 3.8+, pip
- **Frontend**: Node.js 16+, npm
- **API**: Google Gemini API key

### 1. Backend Setup

```bash
cd prototype/backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup environment variables
cp .env.example .env
# Edit .env and add your GOOGLE_API_KEY
```

### 2. Data Processing

```bash
# Process PDF documents and create database
python extractor.py
```

This creates `processed_data.json` - your static database for the demo.

### 3. Start Backend Server

```bash
# Start FastAPI server
uvicorn main:app --reload
```

Backend will be available at `http://localhost:8000`

### 4. Frontend Setup

```bash
cd ../frontend

# Install dependencies
npm install

# Start development server
npm start
```

Frontend will be available at `http://localhost:3000`

## 📁 Project Structure

```
veritas_prototype/
├── backend/
│   ├── data/                    # PDF documents and Excel files
│   │   ├── *.pdf               # DRHP document chunks
│   │   └── *.xlsx              # Director data schema
│   ├── extractor.py            # AI-powered data extraction
│   ├── main.py                 # FastAPI server
│   ├── requirements.txt        # Python dependencies
│   ├── .env.example           # Environment variables template
│   └── processed_data.json    # Generated director database
├── frontend/
│   ├── public/
│   │   └── assets/
│   │       └── integrity_score_bar.jpg
│   ├── src/
│   │   ├── App.js             # Main application component
│   │   ├── SearchBar.js       # Search interface
│   │   ├── ProfileDisplay.js  # Director profile component
│   │   ├── IntegrityGauge.js  # Integrity score visualization
│   │   └── *.css              # Component styling
│   └── package.json           # React dependencies
└── README.md                  # This file
```

## 🔧 Technical Implementation

### Backend (FastAPI + Python)

#### Data Extraction (`extractor.py`)
- **PDF Processing**: Uses PyMuPDF to extract text from multiple PDF documents
- **Schema Generation**: Reads Excel files to create target JSON structure
- **AI Integration**: Sends consolidated text to Gemini AI for structured data extraction
- **Output**: Generates `processed_data.json` as static database

```python
# Key functions:
def extract_text_from_pdf(pdf_path)      # PDF text extraction
def get_target_schema()                  # Excel schema reading
def extract_data_from_pdfs()             # Main processing pipeline
```

#### API Server (`main.py`)
- **FastAPI Framework**: Modern, fast web framework for building APIs
- **CORS Enabled**: Cross-origin resource sharing for frontend integration
- **Integrity Scoring**: Automated calculation based on litigation analysis
- **Error Handling**: Comprehensive error responses and logging

```python
# Key endpoints:
GET /api/director/{name}                 # Director profile with integrity score
GET /api/directors                       # List available directors
GET /health                              # Health check endpoint
```

#### Integrity Score Algorithm
```python
def calculate_integrity_score(litigation_text):
    # Analyzes litigation text for risk indicators
    # Categories: Enforcement History, SBO Transparency, RPT Anomalies,
    #           Litigation Status, Governance Track Record
    # Returns: Green/Amber/Red status for each category
```

### Frontend (React + JavaScript)

#### Component Architecture
- **App.js**: Main application with state management
- **SearchBar.js**: Search interface with suggestions
- **ProfileDisplay.js**: Two-column layout with comprehensive director information
- **IntegrityGauge.js**: Visual integrity score with assessment

#### State Management
```javascript
const [profileData, setProfileData] = useState(null);
const [error, setError] = useState(null);
const [isLoading, setIsLoading] = useState(false);
```

#### Data Visualization
- **Recharts**: Used for ownership structure pie charts
- **Custom Gauges**: Integrity score visualization
- **Responsive Design**: Mobile-first CSS approach

## 🎨 UI/UX Design

### Design Principles
- **Clean Interface**: Minimal, professional design suitable for financial analysis
- **Data-First**: Information hierarchy emphasizes key metrics
- **Responsive**: Works seamlessly on desktop, tablet, and mobile devices
- **Accessibility**: WCAG-compliant color schemes and navigation

### Color Scheme
- **Primary**: #3498db (Professional Blue)
- **Success**: #27ae60 (Green for positive indicators)
- **Warning**: #f39c12 (Amber for moderate risk)
- **Danger**: #e74c3c (Red for high risk)
- **Neutral**: #2c3e50 (Dark text), #ecf0f1 (Light backgrounds)

### Key UI Components
1. **Search Interface**: Prominent search bar with auto-suggestions
2. **Profile Header**: Director name, role, and key identifiers
3. **Two-Column Layout**: Information sections on left, integrity gauge on right
4. **Interactive Charts**: Ownership structure visualization
5. **Status Indicators**: Color-coded integrity metrics

## 📊 Data Flow

### 1. Data Processing Pipeline
```
PDF Documents → Text Extraction → AI Analysis → Structured JSON → API Cache
```

### 2. Search & Display Flow
```
User Search → API Request → JSON Lookup → Integrity Calculation → UI Render
```

### 3. Integrity Scoring Process
```
Litigation Text → Keyword Analysis → Risk Assessment → Color Coding → Visual Display
```

## 🔒 Security Considerations

### Backend Security
- **API Key Protection**: Environment variables for sensitive data
- **CORS Configuration**: Controlled cross-origin access
- **Input Validation**: Sanitized user inputs and SQL injection prevention
- **Error Handling**: No sensitive information in error responses

### Frontend Security
- **XSS Prevention**: React's built-in protection
- **Data Sanitization**: Clean rendering of API responses
- **HTTPS Ready**: Production deployment configuration

## 📈 Scalability Strategy

### Phase 1: Current Implementation (MVP)
- Single director profile (Neha Bansal)
- Static JSON database
- Basic integrity scoring
- Manual PDF processing

### Phase 2: Multi-Director Support (3-6 months)
```python
# Database Schema Enhancement
{
  "directors": [
    {"id": 1, "name": "Director 1", "data": {...}},
    {"id": 2, "name": "Director 2", "data": {...}}
  ],
  "companies": [...],
  "relationships": [...]
}
```

### Phase 3: Real-Time Processing (6-12 months)
- **Database Integration**: PostgreSQL/MongoDB for persistent storage
- **Queue System**: Redis/Celery for background processing
- **Caching Layer**: Redis for frequently accessed data
- **API Rate Limiting**: Prevent abuse and ensure performance

### Phase 4: Enterprise Scale (12+ months)
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Load Balancer │    │   API Gateway   │    │   Microservices │
│   (Nginx)       │◄──►│   (Kong/AWS)    │◄──►│   (Kubernetes)  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 │
    ┌─────────────────┐    ┌─────────────┐    ┌─────────────────┐
    │   CDN           │    │   Database  │    │   AI Services   │
    │   (CloudFlare)  │    │   Cluster   │    │   (Gemini Pro)  │
    └─────────────────┘    └─────────────┘    └─────────────────┘
```

## 🧪 Testing Strategy

### Backend Testing
```bash
# Unit tests for API endpoints
pytest tests/test_api.py

# Integration tests for AI processing
pytest tests/test_extraction.py

# Performance tests
pytest tests/test_performance.py
```

### Frontend Testing
```bash
# Component testing
npm run test

# End-to-end testing
npm run test:e2e

# Performance testing
npm run test:performance
```

## 🚀 Deployment

### Development Deployment
- **Backend**: `uvicorn main:app --reload`
- **Frontend**: `npm start`
- **Environment**: Local development with hot reloading

### Production Deployment

#### Docker Containerization
```dockerfile
# Backend Dockerfile
FROM python:3.9-slim
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

# Frontend Dockerfile
FROM node:16-alpine
COPY package*.json ./
RUN npm ci --only=production
COPY . .
RUN npm run build
CMD ["serve", "-s", "build", "-l", "3000"]
```

#### Cloud Deployment Options
1. **AWS**: ECS/EKS with RDS and S3
2. **Google Cloud**: Cloud Run with Cloud SQL
3. **Azure**: Container Instances with Azure Database
4. **Vercel/Netlify**: Frontend with serverless backend

## 🔧 Configuration

### Environment Variables
```bash
# Backend (.env)
GOOGLE_API_KEY=your_gemini_api_key
DEBUG=False
HOST=0.0.0.0
PORT=8000
DATABASE_URL=postgresql://user:pass@host:port/db

# Frontend (.env)
REACT_APP_API_URL=https://api.veritas.com
REACT_APP_VERSION=1.0.0
```

### Feature Flags
```javascript
// Feature toggles for gradual rollout
const FEATURES = {
  MULTI_DIRECTOR: false,
  REAL_TIME_SCORING: false,
  ADVANCED_CHARTS: true,
  EXPORT_REPORTS: false
};
```

## 📝 API Documentation

### Base URL
```
Development: http://localhost:8000
Production: https://api.veritas.com
```

### Endpoints

#### Get Director Profile
```http
GET /api/director/{name}

Response:
{
  "Person Name": "Neha Bansal",
  "DIN": "08123456",
  "Role": "Independent Director",
  "integrity_score": {
    "Enforcement History": "Green",
    "SBO Transparency": "Green",
    "RPT Anomalies": "Green",
    "Litigation Status": "Amber",
    "Governance Track Record": "Amber"
  },
  "ownership_chart_data": [...],
  ...
}
```

#### List Directors
```http
GET /api/directors

Response:
{
  "directors": ["Neha Bansal"],
  "count": 1
}
```

#### Health Check
```http
GET /health

Response:
{
  "status": "healthy",
  "message": "API is running successfully"
}
```

## 🤝 Contributing

### Development Workflow
1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Make changes and add tests
4. Commit changes (`git commit -m 'Add amazing feature'`)
5. Push to branch (`git push origin feature/amazing-feature`)
6. Open Pull Request

### Code Standards
- **Python**: PEP 8, Black formatting, type hints
- **JavaScript**: ESLint, Prettier, JSDoc comments
- **Git**: Conventional commits, meaningful messages

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Google Gemini AI**: For powerful document analysis capabilities
- **FastAPI**: For the robust and fast API framework
- **React**: For the modern frontend framework
- **Recharts**: For beautiful data visualizations
- **Lenskart Solutions**: For providing sample DRHP data

## 📞 Support

For questions, issues, or contributions:

- **Email**: support@veritas-ipo.com
- **GitHub Issues**: [Create an issue](https://github.com/yourusername/veritas/issues)
- **Documentation**: [Wiki](https://github.com/yourusername/veritas/wiki)

---

**Built with ❤️ for better IPO due diligence**
