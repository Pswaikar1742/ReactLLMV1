from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import json
import os
from typing import Dict, Any

# Create FastAPI application
app = FastAPI(title="Veritas IPO Intelligence Engine API", version="1.0.0")

# Configure CORS to allow all origins for easy development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

def calculate_integrity_score(litigation_text: str) -> Dict[str, str]:
    """
    Calculate a mock Integrity Score based on litigation text content.
    Returns a dictionary with score categories and their status (Green/Amber/Red).
    """
    score = {
        "Enforcement History": "Green",
        "SBO Transparency": "Green", 
        "RPT Anomalies": "Green",
        "Litigation Status": "Green",
        "Governance Track Record": "Amber"
    }
    
    if litigation_text:
        litigation_lower = litigation_text.lower()
        
        # Check for litigation status indicators
        if any(keyword in litigation_lower for keyword in ["fir", "fraud", "criminal", "investigation"]):
            score["Litigation Status"] = "Amber"
        
        # Check for governance track record indicators  
        if any(keyword in litigation_lower for keyword in ["falsify", "manipulate", "misconduct", "violation"]):
            score["Governance Track Record"] = "Red"
        elif any(keyword in litigation_lower for keyword in ["pending", "proceedings", "legal"]):
            score["Governance Track Record"] = "Amber"
    
    return score

@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "message": "Veritas IPO Intelligence Engine API",
        "version": "1.0.0",
        "endpoints": {
            "director_profile": "/api/director/{name}",
            "health": "/health"
        }
    }

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "message": "API is running successfully"}

@app.get("/api/director/{name}")
async def get_director_profile(name: str) -> Dict[str, Any]:
    """
    Get director profile information including calculated integrity score.
    
    Args:
        name: Director name to search for
        
    Returns:
        Complete JSON object with profile data and integrity score
        
    Raises:
        HTTPException: 404 if director not found, 500 for server errors
    """
    try:
        # Read the processed_data.json file
        json_file_path = "processed_data.json"
        
        if not os.path.exists(json_file_path):
            raise HTTPException(
                status_code=500, 
                detail="Data file not found. Please run the extractor script first."
            )
        
        with open(json_file_path, 'r', encoding='utf-8') as f:
            profile_data = json.load(f)
        
        # Check if the Person Name matches (case-insensitive)
        stored_name = profile_data.get("Person Name", "").strip().lower()
        search_name = name.strip().lower()
        
        if stored_name != search_name:
            raise HTTPException(
                status_code=404,
                detail=f"Director '{name}' not found. Available director: {profile_data.get('Person Name', 'Unknown')}"
            )
        
        # Calculate integrity score based on litigation text
        litigation_text = profile_data.get("Litigation & Investigations", "")
        integrity_score = calculate_integrity_score(litigation_text)
        
        # Add integrity score to the profile data
        profile_data["integrity_score"] = integrity_score
        
        # Ensure ownership data is properly formatted for charts
        if "Ownership & Control" in profile_data:
            ownership = profile_data["Ownership & Control"]
            if isinstance(ownership, dict):
                # Convert to format suitable for charts
                profile_data["ownership_chart_data"] = [
                    {"name": "Promoters", "value": ownership.get("Promoters", 19.96)},
                    {"name": "Investors", "value": ownership.get("Investors", 42.74)},
                    {"name": "Public", "value": ownership.get("Public", 37.30)}
                ]
        
        return profile_data
        
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except FileNotFoundError:
        raise HTTPException(
            status_code=500,
            detail="Data file not found. Please run the extractor script first."
        )
    except json.JSONDecodeError:
        raise HTTPException(
            status_code=500,
            detail="Invalid data format. Please regenerate the data file."
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {str(e)}"
        )

# Additional endpoint to list available directors (for debugging)
@app.get("/api/directors")
async def list_directors():
    """
    List all available directors in the database.
    """
    try:
        json_file_path = "processed_data.json"
        
        if not os.path.exists(json_file_path):
            return {"directors": [], "message": "No data file found"}
        
        with open(json_file_path, 'r', encoding='utf-8') as f:
            profile_data = json.load(f)
        
        return {
            "directors": [profile_data.get("Person Name", "Unknown")],
            "count": 1
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error reading directors: {str(e)}"
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)