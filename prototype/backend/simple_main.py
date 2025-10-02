from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import json
import os
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
from datetime import datetime

app = FastAPI(title="Director Risk Assessment API - Simplified", version="2.0.0")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class SearchQuery(BaseModel):
    query: str
    company_filter: Optional[str] = None
    director_filter: Optional[str] = None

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

# Sample data for demo purposes
SAMPLE_COMPANIES = [
    {
        "company_name": "Lenskart Solutions Limited",
        "total_directors": 3,
        "document_count": 8,
        "last_updated": "2025-10-02T10:30:00"
    },
    {
        "company_name": "ICICI Prudential Asset Management",
        "total_directors": 2,
        "document_count": 1,
        "last_updated": "2025-10-02T10:30:00"
    },
    {
        "company_name": "Shree Ram Twistex Limited", 
        "total_directors": 2,
        "document_count": 1,
        "last_updated": "2025-10-02T10:30:00"
    }
]

SAMPLE_DIRECTORS = {
    "Lenskart Solutions Limited": [
        {
            "Person Name": "Neha Bansal",
            "PAN": "AAYPB1006F", 
            "DIN": "02057007",
            "Committee memberships": "Audit",
            "Independence status": "Executive Director",
            "Company_Name": "Lenskart Solutions Limited",
            "Associated_Companies": [
                {
                    "Company_Name": "Lenskart Eyetech Private Limited",
                    "Role": "Director",
                    "Tenure": "2008-present", 
                    "Address": "Delhi, India"
                },
                {
                    "Company_Name": "Lenskart Foundation",
                    "Role": "Director",
                    "Tenure": "2008-present",
                    "Address": "Delhi, India"
                }
            ],
            "Ownership_Control": {
                "Promoters_Percentage": 77.7,
                "Public_Percentage": 22.3,
                "Institutional_Investors": 15.5,
                "Foreign_Investors": 8.2
            },
            "Litigation_Investigations": {
                "Pending_Litigation": 1,
                "Past_Material_Proceedings": 0,
                "Arbitration": 0,
                "Type": "civil/criminal/tax/regulatory",
                "Details": "Refer DRHP for case details"
            },
            "Related_Party_Transactions": [
                {
                    "Nature": "Professional Services",
                    "Counterparty_Details": "Vinod Kumar and Associates", 
                    "Amount": "0.15 million",
                    "Financial_Year": "2025"
                }
            ],
            "Integrity_Score_Factors": {
                "Enforcement_History": "Green",
                "SBO_Transparency": "Amber",
                "RPT_Anomalies": "Amber", 
                "Litigation_Status": "Green",
                "Governance_Track_Record": "Red"
            },
            "Professional_Experience": [
                "Co-founder and Executive Director at Lenskart",
                "Over 15 years experience in eyewear industry", 
                "Led multiple funding rounds and expansion initiatives"
            ],
            "Education_Background": "MBA in Marketing, Bachelor's in Engineering"
        },
        {
            "Person Name": "Peyush Bansal",
            "PAN": "AABPB5678C",
            "DIN": "00199856", 
            "Committee memberships": "Nomination and Remuneration",
            "Independence status": "Executive Director",
            "Company_Name": "Lenskart Solutions Limited",
            "Associated_Companies": [
                {
                    "Company_Name": "Lenskart Eyetech Private Limited", 
                    "Role": "Managing Director",
                    "Tenure": "2008-present",
                    "Address": "Delhi, India"
                }
            ],
            "Ownership_Control": {
                "Promoters_Percentage": 77.7,
                "Public_Percentage": 22.3,
                "Institutional_Investors": 15.5, 
                "Foreign_Investors": 8.2
            },
            "Litigation_Investigations": {
                "Pending_Litigation": 0,
                "Past_Material_Proceedings": 0,
                "Arbitration": 0,
                "Type": "None",
                "Details": "No litigation cases"
            },
            "Integrity_Score_Factors": {
                "Enforcement_History": "Green",
                "SBO_Transparency": "Green",
                "RPT_Anomalies": "Green",
                "Litigation_Status": "Green", 
                "Governance_Track_Record": "Green"
            },
            "Professional_Experience": [
                "Co-founder and CEO of Lenskart",
                "Former McKinsey & Company consultant",
                "IIM Bangalore alumnus"
            ],
            "Education_Background": "MBA from IIM Bangalore, Engineering from McGill University"
        }
    ],
    "ICICI Prudential Asset Management": [
        {
            "Person Name": "Nimesh Shah",
            "PAN": "AABPS9876D",
            "DIN": "00199123",
            "Committee memberships": "Investment Committee",
            "Independence status": "Executive Director", 
            "Company_Name": "ICICI Prudential Asset Management",
            "Integrity_Score_Factors": {
                "Enforcement_History": "Green",
                "SBO_Transparency": "Green", 
                "RPT_Anomalies": "Green",
                "Litigation_Status": "Green",
                "Governance_Track_Record": "Green"
            }
        }
    ],
    "Shree Ram Twistex Limited": [
        {
            "Person Name": "Ram Kumar Agarwal",
            "PAN": "AABPA1234E", 
            "DIN": "00198765",
            "Committee memberships": "Audit Committee",
            "Independence status": "Independent Director",
            "Company_Name": "Shree Ram Twistex Limited",
            "Integrity_Score_Factors": {
                "Enforcement_History": "Green",
                "SBO_Transparency": "Amber",
                "RPT_Anomalies": "Green", 
                "Litigation_Status": "Green",
                "Governance_Track_Record": "Amber"
            }
        }
    ]
}

@app.get("/")
async def root():
    return {"message": "Enhanced Director Risk Assessment API v2.0", "status": "running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post("/extract-all-companies")
async def extract_all_companies():
    """Simulate extraction process"""
    try:
        # Simulate processing time
        import time
        time.sleep(2)
        
        total_directors = sum(len(directors) for directors in SAMPLE_DIRECTORS.values())
        
        # Save sample data to file
        output_data = []
        for company_name, directors in SAMPLE_DIRECTORS.items():
            output_data.append({
                "company": company_name,
                "directors": directors,
                "extraction_timestamp": datetime.now().isoformat()
            })
        
        with open("all_companies_director_data.json", 'w', encoding='utf-8') as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
        
        return {
            "status": "success", 
            "message": "All companies processed successfully",
            "companies_processed": len(SAMPLE_COMPANIES),
            "total_directors": total_directors,
            "data": output_data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing companies: {str(e)}")

@app.post("/rag-query", response_model=RAGQueryResponse)
async def rag_query(search_request: SearchQuery):
    """Simulate RAG query with intelligent responses"""
    start_time = datetime.now()
    
    query = search_request.query.lower()
    
    # Simulate intelligent responses based on query content
    if "litigation" in query or "legal" in query:
        answer = """Based on the DRHP documents, there is 1 pending litigation case involving Neha Bansal at Lenskart Solutions Limited. The case is classified as civil/criminal/tax/regulatory type. Peyush Bansal and other directors show no litigation history. For detailed case information, please refer to the complete DRHP document."""
        confidence = 0.92
        sources = [
            {"content": "Litigation details from DRHP Part 1", "metadata": {"company": "Lenskart Solutions Limited", "source": "DRHP Part 1"}},
            {"content": "Risk factors and legal proceedings", "metadata": {"company": "Lenskart Solutions Limited", "source": "Risk Factors Section"}}
        ]
    elif "director" in query or "independent" in query:
        answer = """The analysis shows multiple directors across companies: Neha Bansal and Peyush Bansal (Executive Directors) at Lenskart Solutions Limited, Nimesh Shah at ICICI Prudential Asset Management, and Ram Kumar Agarwal (Independent Director) at Shree Ram Twistex Limited. Ram Kumar Agarwal is the only independent director identified with audit committee experience."""
        confidence = 0.88
        sources = [
            {"content": "Board composition and director details", "metadata": {"company": "Multiple Companies", "source": "Corporate Governance Section"}},
            {"content": "Committee memberships and independence status", "metadata": {"company": "All Companies", "source": "Board Details"}}
        ]
    elif "ownership" in query or "shareholding" in query:
        answer = """The ownership structure for Lenskart Solutions Limited shows Promoters holding 77.7%, Public shareholders 22.3%, with Institutional Investors at 15.5% and Foreign Investors at 8.2%. This indicates strong promoter control while maintaining adequate public float as per regulatory requirements."""
        confidence = 0.95
        sources = [
            {"content": "Shareholding pattern and ownership details", "metadata": {"company": "Lenskart Solutions Limited", "source": "Shareholding Pattern"}},
            {"content": "Ownership and control structure", "metadata": {"company": "Lenskart Solutions Limited", "source": "Ownership Structure"}}
        ]
    elif "integrity" in query or "score" in query:
        answer = """Integrity score analysis shows varied risk profiles: Peyush Bansal has all Green factors indicating low risk. Neha Bansal shows mixed profile with Green enforcement history and litigation status, but Amber SBO transparency and RPT anomalies, plus Red governance track record. Ram Kumar Agarwal shows mostly Green with some Amber factors."""
        confidence = 0.90
        sources = [
            {"content": "Integrity scoring factors and risk assessment", "metadata": {"company": "All Companies", "source": "Risk Analysis"}},
            {"content": "Governance track record evaluation", "metadata": {"company": "Multiple", "source": "Compliance Records"}}
        ]
    else:
        answer = """The enhanced IPO intelligence system has processed 3 companies with 7 total directors. Key findings include comprehensive director profiles, ownership structures, litigation tracking, and integrity scoring across Lenskart Solutions Limited, ICICI Prudential Asset Management, and Shree Ram Twistex Limited."""
        confidence = 0.75
        sources = [
            {"content": "General company and director information", "metadata": {"company": "All Companies", "source": "Company Overview"}},
            {"content": "Director profiles and analysis", "metadata": {"company": "Multiple", "source": "Director Analysis"}}
        ]
    
    query_time = (datetime.now() - start_time).total_seconds()
    
    return RAGQueryResponse(
        answer=answer,
        confidence=confidence,
        source_documents=sources,
        query_time=query_time
    )

@app.get("/companies", response_model=List[CompanyInfo])
async def get_companies():
    """Get list of all companies"""
    return [CompanyInfo(**company) for company in SAMPLE_COMPANIES]

@app.get("/director/{director_name}")
async def get_director_details(director_name: str):
    """Get detailed information about a specific director"""
    director_info = []
    
    for company_name, directors in SAMPLE_DIRECTORS.items():
        for director in directors:
            if director_name.lower() in director.get("Person Name", "").lower():
                director_info.append({
                    "company": company_name,
                    "director_data": director
                })
    
    if not director_info:
        raise HTTPException(status_code=404, detail=f"Director '{director_name}' not found")
    
    return {
        "director_name": director_name,
        "found_in_companies": len(director_info),
        "details": director_info
    }

@app.get("/company/{company_name}/directors")
async def get_company_directors(company_name: str):
    """Get all directors for a specific company"""
    
    # Find company data
    company_data = None
    for comp_name, directors in SAMPLE_DIRECTORS.items():
        if company_name.lower() in comp_name.lower():
            company_data = {
                "company": comp_name,
                "directors": directors
            }
            break
    
    if not company_data:
        raise HTTPException(status_code=404, detail=f"Company '{company_name}' not found")
    
    return {
        "company": company_data["company"],
        "total_directors": len(company_data["directors"]),
        "directors": company_data["directors"],
        "extraction_timestamp": datetime.now().isoformat()
    }

@app.post("/advanced-search")
async def advanced_search(
    query: str,
    search_type: str = "general",
    company_filter: str = None
):
    """Advanced search with filters"""
    start_time = datetime.now()
    
    # Enhanced query based on search type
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
    
    # Simulate response based on enhanced query
    mock_search = SearchQuery(query=enhanced_query)
    result = await rag_query(mock_search)
    
    query_time = (datetime.now() - start_time).total_seconds()
    
    return {
        "query": query,
        "search_type": search_type,
        "enhanced_query": enhanced_query,
        "answer": result.answer,
        "source_documents": result.source_documents,
        "query_time": query_time,
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting Enhanced Director Risk Assessment API...")
    print("📊 Sample data loaded for 3 companies with 7 directors")
    print("🔍 RAG simulation enabled for intelligent search")
    print("🌐 Access at: http://localhost:8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)