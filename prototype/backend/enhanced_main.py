from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import json
import os
from pathlib import Path
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
from enhanced_extractor import EnhancedDirectorExtractor
import asyncio
from datetime import datetime

app = FastAPI(title="Director Risk Assessment API", version="2.0.0")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global extractor instance
extractor = None

# Pydantic models
class SearchQuery(BaseModel):
    query: str
    company_filter: Optional[str] = None
    director_filter: Optional[str] = None

class DirectorSearchResponse(BaseModel):
    results: List[Dict[str, Any]]
    total_count: int
    query_time: float

class RAGQueryResponse(BaseModel):
    answer: str
    confidence: float
    source_documents: List[Dict[str, Any]]
    query_time: float

class CompanyInfo(BaseModel):
    company_name: str
    total_directors: int
    document_count: int
    last_updated: str

@app.on_event("startup")
async def startup_event():
    """Initialize the enhanced extractor on startup"""
    global extractor
    try:
        print("Initializing Enhanced Director Extractor...")
        extractor = EnhancedDirectorExtractor()
        print("Extractor initialized successfully!")
    except Exception as e:
        print(f"Error initializing extractor: {e}")

@app.get("/")
async def root():
    return {"message": "Enhanced Director Risk Assessment API v2.0", "status": "running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post("/extract-all-companies")
async def extract_all_companies():
    """Extract director information from all company documents"""
    global extractor
    if not extractor:
        raise HTTPException(status_code=500, detail="Extractor not initialized")
    
    try:
        print("Starting extraction for all companies...")
        result = await asyncio.get_event_loop().run_in_executor(
            None, extractor.process_all_companies
        )
        
        return {
            "status": "success",
            "message": "All companies processed successfully",
            "companies_processed": len(result),
            "total_directors": sum(len(company.get("directors", [])) for company in result),
            "data": result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing companies: {str(e)}")

@app.post("/search-directors", response_model=DirectorSearchResponse)
async def search_directors(search_request: SearchQuery):
    """Search for directors using RAG pipeline"""
    global extractor
    if not extractor:
        raise HTTPException(status_code=500, detail="Extractor not initialized")
    
    start_time = datetime.now()
    
    try:
        # Construct enhanced query
        enhanced_query = search_request.query
        
        if search_request.company_filter:
            enhanced_query += f" from {search_request.company_filter}"
        
        if search_request.director_filter:
            enhanced_query += f" about {search_request.director_filter}"
        
        # Query RAG system
        result = await asyncio.get_event_loop().run_in_executor(
            None, extractor.query_rag_system, enhanced_query
        )
        
        # Calculate query time
        query_time = (datetime.now() - start_time).total_seconds()
        
        # Parse and structure response
        structured_results = []
        
        # Try to extract structured information from the answer
        if result.get("answer"):
            # This is a simplified parsing - in production, you might want more sophisticated parsing
            structured_results.append({
                "type": "ai_response",
                "content": result["answer"],
                "sources": result.get("source_documents", [])
            })
        
        return DirectorSearchResponse(
            results=structured_results,
            total_count=len(structured_results),
            query_time=query_time
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Search error: {str(e)}")

@app.post("/rag-query", response_model=RAGQueryResponse)
async def rag_query(search_request: SearchQuery):
    """Direct RAG query endpoint"""
    global extractor
    if not extractor:
        raise HTTPException(status_code=500, detail="Extractor not initialized")
    
    start_time = datetime.now()
    
    try:
        result = await asyncio.get_event_loop().run_in_executor(
            None, extractor.query_rag_system, search_request.query
        )
        
        query_time = (datetime.now() - start_time).total_seconds()
        
        return RAGQueryResponse(
            answer=result.get("answer", "No answer found"),
            confidence=0.85,  # You can implement confidence scoring
            source_documents=result.get("source_documents", []),
            query_time=query_time
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"RAG query error: {str(e)}")

@app.get("/companies", response_model=List[CompanyInfo])
async def get_companies():
    """Get list of all companies with basic info"""
    try:
        # Check if processed data exists
        data_file = "all_companies_director_data.json"
        if not os.path.exists(data_file):
            raise HTTPException(status_code=404, detail="No processed data found. Run extraction first.")
        
        with open(data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        companies_info = []
        for company_data in data:
            companies_info.append(CompanyInfo(
                company_name=company_data.get("company", "Unknown"),
                total_directors=len(company_data.get("directors", [])),
                document_count=1,  # This could be enhanced to count actual documents
                last_updated=company_data.get("extraction_timestamp", "Unknown")
            ))
        
        return companies_info
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching companies: {str(e)}")

@app.get("/director/{director_name}")
async def get_director_details(director_name: str):
    """Get detailed information about a specific director"""
    try:
        data_file = "all_companies_director_data.json"
        if not os.path.exists(data_file):
            raise HTTPException(status_code=404, detail="No processed data found")
        
        with open(data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Search for director across all companies
        director_info = []
        for company_data in data:
            for director in company_data.get("directors", []):
                if isinstance(director, dict):
                    director_person_name = director.get("Person Name", "").lower()
                    if director_name.lower() in director_person_name:
                        director_info.append({
                            "company": company_data.get("company"),
                            "director_data": director
                        })
        
        if not director_info:
            raise HTTPException(status_code=404, detail=f"Director '{director_name}' not found")
        
        return {
            "director_name": director_name,
            "found_in_companies": len(director_info),
            "details": director_info
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching director details: {str(e)}")

@app.get("/company/{company_name}/directors")
async def get_company_directors(company_name: str):
    """Get all directors for a specific company"""
    try:
        data_file = "all_companies_director_data.json"
        if not os.path.exists(data_file):
            raise HTTPException(status_code=404, detail="No processed data found")
        
        with open(data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Find company data
        company_data = None
        for comp_data in data:
            if company_name.lower() in comp_data.get("company", "").lower():
                company_data = comp_data
                break
        
        if not company_data:
            raise HTTPException(status_code=404, detail=f"Company '{company_name}' not found")
        
        return {
            "company": company_data.get("company"),
            "total_directors": len(company_data.get("directors", [])),
            "directors": company_data.get("directors", []),
            "extraction_timestamp": company_data.get("extraction_timestamp")
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching company directors: {str(e)}")

@app.post("/advanced-search")
async def advanced_search(
    query: str = Form(...),
    search_type: str = Form("general"),  # general, director, company, litigation
    company_filter: str = Form(None),
    date_range: str = Form(None)
):
    """Advanced search with multiple filters and search types"""
    global extractor
    if not extractor:
        raise HTTPException(status_code=500, detail="Extractor not initialized")
    
    start_time = datetime.now()
    
    try:
        # Construct specialized query based on search type
        if search_type == "director":
            enhanced_query = f"Find director information about: {query}"
        elif search_type == "company":
            enhanced_query = f"Tell me about the company details for: {query}"
        elif search_type == "litigation":
            enhanced_query = f"What litigation or legal issues are related to: {query}"
        elif search_type == "financial":
            enhanced_query = f"What are the financial details, ownership, or transactions related to: {query}"
        else:
            enhanced_query = query
        
        if company_filter:
            enhanced_query += f" specifically for {company_filter}"
        
        result = await asyncio.get_event_loop().run_in_executor(
            None, extractor.query_rag_system, enhanced_query
        )
        
        query_time = (datetime.now() - start_time).total_seconds()
        
        return {
            "query": query,
            "search_type": search_type,
            "enhanced_query": enhanced_query,
            "answer": result.get("answer", "No answer found"),
            "source_documents": result.get("source_documents", []),
            "query_time": query_time,
            "timestamp": datetime.now().isoformat()
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Advanced search error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)