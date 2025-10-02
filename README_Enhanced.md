# 🎯 Veritas: Enhanced IPO Intelligence Engine v2.0

**AI-Powered RAG System for Comprehensive Director Due Diligence**

## 🚀 Overview

Veritas Enhanced Edition is a sophisticated IPO intelligence platform that combines advanced AI with Retrieval-Augmented Generation (RAG) to provide comprehensive director analysis across multiple companies. The system processes DRHP documents, extracts detailed director information, and provides intelligent search capabilities.

## ✨ Key Features

### 🔍 **Enhanced AI Search Engine**
- **RAG Pipeline**: Vector-based document search with semantic understanding
- **Multi-Company Analysis**: Simultaneous processing of multiple IPO documents
- **Intelligent Querying**: Natural language queries across all documents
- **Source Attribution**: Traceable answers with document references

### 👥 **Comprehensive Director Analysis**
- **Professional Profiles**: Complete director background and qualifications
- **Cross-Company Tracking**: Director associations across multiple entities
- **Integrity Scoring**: Multi-factor risk assessment with visual indicators
- **Committee Memberships**: Board committee participation analysis

### ⚖️ **Legal & Compliance Intelligence**
- **Litigation Tracking**: Comprehensive legal proceeding analysis
- **Regulatory Actions**: SEBI orders and enforcement history
- **Risk Assessment**: Color-coded integrity factors (Green/Amber/Red)
- **Compliance History**: Track record of regulatory compliance

### 🏢 **Company Intelligence Dashboard**
- **Multi-Company View**: Unified dashboard for all processed companies
- **Ownership Analysis**: Detailed shareholding and control structures
- **Related Party Transactions**: RPT tracking and analysis
- **Document Processing**: Real-time extraction status and progress

### 🎨 **Advanced UI/UX**
- **Interactive Dashboards**: Modern, responsive design
- **Smart Navigation**: Context-aware interface switching
- **Real-time Updates**: Live extraction progress and status
- **Mobile Responsive**: Optimized for all device sizes

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Frontend (React 18)                     │
├─────────────────────────────────────────────────────────────┤
│ • SearchInterface   • DirectorProfile   • CompanyDashboard │
│ • Navigation        • Real-time Updates • Responsive UI    │
└─────────────────────┬───────────────────────────────────────┘
                      │ REST API
┌─────────────────────▼───────────────────────────────────────┐
│                  Backend (FastAPI)                         │
├─────────────────────────────────────────────────────────────┤
│ • Enhanced Extractor  • RAG Pipeline     • Vector Search   │
│ • Multi-company       • LangChain        • Real-time API   │
└─────────────────────┬───────────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────────┐
│              AI & Data Processing Layer                     │
├─────────────────────────────────────────────────────────────┤
│ • Google Gemini AI    • ChromaDB Vector Storage           │
│ • Sentence Transformers • PyMuPDF Text Extraction         │
│ • Document Chunking   • Semantic Search                    │
└─────────────────────────────────────────────────────────────┘
```

## 📊 Supported Companies

The system currently processes documents for:

1. **Lenskart Solutions Limited** - E-commerce eyewear platform
2. **ICICI Prudential Asset Management** - Financial services
3. **Shree Ram Twistex Limited** - Textile manufacturing

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js 16+
- Google Gemini API Key

### Quick Setup

```bash
# Clone and navigate to project
cd ReactLLMV1

# Run the enhanced setup script
chmod +x setup_enhanced_system.sh
./setup_enhanced_system.sh

# Add your API key to backend/.env
echo "GOOGLE_API_KEY=your_actual_api_key" > prototype/backend/.env
```

### Manual Setup

#### Backend Setup
```bash
cd prototype/backend

# Install Python dependencies
pip install -r requirements.txt

# Create environment file
cp .env.example .env
# Add your Google Gemini API key

# Start the enhanced backend
python enhanced_main.py
```

#### Frontend Setup
```bash
cd prototype/frontend

# Install Node dependencies
npm install

# Start the React application
npm start
```

## 🎮 Usage Guide

### 1. **Initial Data Extraction**
- Click "Extract All Companies" to process all DRHP documents
- The system will use AI to extract director information
- Progress is shown in real-time with status updates

### 2. **Intelligent Search**
Use the enhanced search interface with natural language queries:

**Example Queries:**
- "Who are the independent directors with audit committee experience?"
- "Show me all litigation cases involving company directors"
- "What are the related party transactions for Lenskart?"
- "Tell me about Neha Bansal's professional background"
- "Which directors have regulatory enforcement actions?"

### 3. **Advanced Search Features**
- **Search Types**: General, Director-specific, Company-specific, Legal, Financial
- **Company Filters**: Narrow search to specific companies
- **Source Attribution**: View document sources for each answer

### 4. **Director Profile Analysis**
- **Comprehensive View**: Complete director information in structured format
- **Integrity Scoring**: Visual representation of risk factors
- **Cross-references**: Links between directors and multiple companies
- **Document Sources**: Traceable information with source documents

### 5. **Company Dashboard**
- **Overview**: All companies with director counts and processing status
- **Drill-down**: Click companies to view their directors
- **Statistics**: Platform-wide analytics and metrics

## 🔧 API Endpoints

### Core Extraction
- `POST /extract-all-companies` - Process all company documents
- `GET /companies` - List all processed companies
- `GET /company/{name}/directors` - Get directors for specific company

### Enhanced Search
- `POST /rag-query` - RAG-powered intelligent search
- `POST /search-directors` - Director-specific search with filters
- `POST /advanced-search` - Multi-parameter search with filters

### Director Information
- `GET /director/{name}` - Get detailed director information
- `GET /health` - System health check

## 📈 Key Improvements Over V1.0

| Feature | V1.0 | V2.0 Enhanced |
|---------|------|---------------|
| **Document Processing** | Single company | Multi-company simultaneous |
| **Search Capability** | Basic name lookup | RAG-powered intelligent search |
| **Data Storage** | JSON files | Vector database + JSON |
| **User Interface** | Simple profile view | Multi-view dashboard |
| **AI Integration** | Basic extraction | Advanced RAG pipeline |
| **Query Types** | Director names only | Natural language queries |
| **Real-time Updates** | None | Live processing status |
| **Source Attribution** | None | Document source tracking |

## 🎯 Director Profile Features

### Personal Information
- Full name, PAN, DIN
- Professional qualifications and experience
- Educational background
- Current roles and responsibilities

### Professional Network
- **Associated Companies**: All company directorships
- **Tenure Information**: Duration of service
- **Role Descriptions**: Specific responsibilities
- **Geographic Presence**: Company locations

### Risk Assessment
- **Litigation Analysis**: Pending cases, past proceedings
- **Regulatory History**: SEBI actions, penalties
- **Integrity Scoring**: Multi-factor risk evaluation
- **Compliance Track Record**: Historical compliance data

### Financial Relationships
- **Ownership Details**: Shareholding percentages
- **Related Party Transactions**: Financial relationships
- **Voting Rights**: Control and influence analysis
- **Investment Patterns**: Cross-company investments

## 🔍 Search Capabilities

### Query Types Supported

1. **Director Queries**
   - "Find all independent directors"
   - "Show directors with audit committee experience"
   - "Who are the promoter directors?"

2. **Company Analysis**
   - "What is the ownership structure of [Company]?"
   - "Show me the board composition"
   - "List all subsidiary relationships"

3. **Legal Intelligence**
   - "Are there any pending legal cases?"
   - "Show regulatory enforcement actions"
   - "What litigation risks exist?"

4. **Financial Analysis**
   - "What are the related party transactions?"
   - "Show ownership percentages"
   - "Identify financial relationships"

### Search Features
- **Semantic Understanding**: Context-aware query processing
- **Multi-document Search**: Search across all company documents
- **Source Attribution**: See exact document sources
- **Confidence Scoring**: AI confidence levels for answers
- **Real-time Processing**: Instant results with vector search

## 🎨 UI Components

### Navigation System
- **Smart Navigation**: Context-aware menu system
- **Company Counter**: Live count of processed companies
- **Quick Actions**: One-click data extraction

### Search Interface
- **Advanced Mode**: Multiple search parameters and filters
- **Query Suggestions**: Pre-built query examples
- **Real-time Results**: Instant search results display
- **Source Preview**: Document source information

### Director Profile
- **Structured Layout**: Organized information sections
- **Visual Indicators**: Color-coded risk factors
- **Interactive Elements**: Expandable sections and details
- **Export Options**: Report generation capabilities

### Company Dashboard
- **Grid Layout**: Card-based company overview
- **Statistics Panel**: Platform metrics and analytics
- **Director Listings**: Comprehensive director grids
- **Status Indicators**: Processing and extraction status

## 🔐 Security & Privacy

- **API Key Security**: Environment-based configuration
- **Data Isolation**: Company-specific data separation
- **No Personal Storage**: Document processing without permanent storage
- **Audit Trails**: Search and access logging

## 🚀 Performance Features

- **Vector Search**: Sub-second query responses
- **Chunked Processing**: Memory-efficient document handling
- **Caching**: Intelligent result caching
- **Progressive Loading**: Incremental data loading
- **Real-time Updates**: Live status and progress tracking

## 📱 Mobile Responsiveness

- **Responsive Design**: Works on all device sizes
- **Touch Optimization**: Mobile-friendly interactions
- **Progressive Web App**: PWA capabilities
- **Offline Capability**: Basic offline functionality

## 🔮 Future Enhancements

### Planned Features
- **Multi-language Support**: Process documents in multiple languages
- **Advanced Analytics**: Statistical analysis and trends
- **Export Capabilities**: PDF report generation
- **API Integrations**: Third-party data enrichment
- **Machine Learning**: Pattern recognition and predictions

### Technical Improvements
- **Scalability**: Support for hundreds of companies
- **Performance**: Faster processing and search
- **Accuracy**: Enhanced AI extraction precision
- **Integration**: Enterprise system connectivity

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE.md](LICENSE.md) file for details.

## 🆘 Support

- **Documentation**: Complete setup and usage guides
- **Issue Tracking**: GitHub Issues for bug reports
- **Feature Requests**: Enhancement suggestions welcome
- **Community**: Active development and support

---

**Built with ❤️ for IPO Due Diligence Excellence**

*Powered by Google Gemini AI, LangChain, ChromaDB, and React*