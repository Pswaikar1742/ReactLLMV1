#!/bin/bash

# Enhanced Director Risk Assessment System Setup Script

echo "🚀 Setting up Enhanced Director Risk Assessment System with RAG Pipeline..."

# Navigate to backend directory
cd /home/psw/ReactLLMV1/prototype/backend

echo "📦 Installing Python dependencies..."

# Install Python packages
pip install fastapi==0.104.1
pip install uvicorn[standard]==0.24.0
pip install python-dotenv==1.0.0
pip install google-generativeai==0.3.2
pip install pandas==2.1.3
pip install openpyxl==3.1.2
pip install PyMuPDF==1.23.8
pip install python-multipart==0.0.6
pip install pathlib==1.0.1
pip install langchain==0.1.0
pip install langchain-google-genai==0.0.6
pip install chromadb==0.4.18
pip install sentence-transformers==2.2.2
pip install numpy==1.24.3
pip install faiss-cpu==1.7.4
pip install tiktoken==0.5.2
pip install langchain-community==0.0.10
pip install pydantic==2.5.0

echo "✅ Python dependencies installed successfully!"

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  Creating .env file template..."
    echo "# Add your Google Gemini API key here" > .env
    echo "GOOGLE_API_KEY=your_gemini_api_key_here" >> .env
    echo "📝 Please add your Google Gemini API key to the .env file!"
else
    echo "✅ .env file already exists"
fi

echo "📊 Setting up vector database directory..."
mkdir -p chroma_db

echo "📁 Copying datasets to backend data folder..."
mkdir -p data
cp -r ../../Datasets/* ./data/ 2>/dev/null || echo "No datasets folder found, skipping copy"

# Navigate to frontend directory
cd ../frontend

echo "📦 Installing Node.js dependencies..."
npm install

echo "🔧 Installing additional React dependencies..."
npm install react-router-dom@^6.8.0
npm install @mui/material@^5.15.0
npm install @mui/icons-material@^5.15.0
npm install @emotion/react@^11.11.0
npm install @emotion/styled@^11.11.0
npm install react-virtualized@^9.22.5
npm install lodash@^4.17.21
npm install react-markdown@^8.0.7
npm install react-syntax-highlighter@^15.5.0

echo "✅ Frontend dependencies installed successfully!"

# Go back to root
cd ../../

echo """
🎉 Setup Complete! 

📋 Next Steps:
1. Add your Google Gemini API key to: prototype/backend/.env
2. Start the backend server: cd prototype/backend && python enhanced_main.py
3. Start the frontend server: cd prototype/frontend && npm start

🔧 System Features:
- ✅ RAG Pipeline with ChromaDB vector storage
- ✅ Multi-company document processing (Lenskart, ICICI, Shree Ram Twistex)
- ✅ Enhanced AI search with LangChain
- ✅ Comprehensive director profile analysis
- ✅ Integrity score visualization
- ✅ Real-time document processing

🌟 Enhanced Capabilities:
- Smart search across all documents
- Company-wise director filtering
- Advanced litigation tracking
- Related party transaction analysis
- Professional experience mapping
- Regulatory enforcement monitoring

🚀 Ready to launch your enhanced IPO intelligence platform!
"""