#!/usr/bin/env python3
"""
Demo script for Enhanced Director Risk Assessment System
Showcases key features without requiring full setup
"""

import json
import os
from datetime import datetime
from pathlib import Path

class DemoDirectorExtractor:
    def __init__(self):
        self.demo_data = {
            "companies": [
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
        }
        
        self.sample_directors = {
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
                            "name": "Lenskart Eyetech Private Limited",
                            "role": "Director",
                            "tenure": "2008-present",
                            "address": "Delhi, India"
                        },
                        {
                            "name": "Lenskart Foundation",
                            "role": "Director", 
                            "tenure": "2008-present",
                            "address": "Delhi, India"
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
                            "nature": "Professional Services",
                            "counterparty": "Vinod Kumar and Associates",
                            "amount": "0.15 million",
                            "year": "2025"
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
                }
            ]
        }

    def demo_extraction(self):
        """Simulate the extraction process"""
        print("🚀 Starting Enhanced Director Extraction Demo...")
        print("=" * 60)
        
        # Simulate processing
        print("\n📊 Processing Companies:")
        for company in self.demo_data["companies"]:
            print(f"  • {company['company_name']}: {company['total_directors']} directors")
        
        # Show sample director data
        print("\n👤 Sample Director Profile:")
        director = self.sample_directors["Lenskart Solutions Limited"][0]
        
        print(f"  Name: {director['Person Name']}")
        print(f"  Company: {director['Company_Name']}")
        print(f"  Role: {director['Independence status']}")
        print(f"  DIN: {director['DIN']}")
        print(f"  Committee: {director['Committee memberships']}")
        
        print("\n🏢 Associated Companies:")
        for company in director['Associated_Companies']:
            print(f"  • {company['name']} - {company['role']} ({company['tenure']})")
        
        print("\n📊 Ownership Structure:")
        ownership = director['Ownership_Control']
        print(f"  • Promoters: {ownership['Promoters_Percentage']}%")
        print(f"  • Public: {ownership['Public_Percentage']}%")
        print(f"  • Institutional: {ownership['Institutional_Investors']}%")
        
        print("\n⚖️ Legal Status:")
        litigation = director['Litigation_Investigations'] 
        print(f"  • Pending Cases: {litigation['Pending_Litigation']}")
        print(f"  • Past Proceedings: {litigation['Past_Material_Proceedings']}")
        print(f"  • Details: {litigation['Details']}")
        
        print("\n🎯 Integrity Score Factors:")
        integrity = director['Integrity_Score_Factors']
        for factor, score in integrity.items():
            emoji = "🟢" if score == "Green" else "🟡" if score == "Amber" else "🔴"
            print(f"  • {factor.replace('_', ' ')}: {score} {emoji}")
        
        return True

    def demo_rag_search(self, query):
        """Simulate RAG search functionality"""
        print(f"\n🔍 RAG Search Demo: '{query}'")
        print("-" * 50)
        
        # Simulate different types of responses
        responses = {
            "litigation": {
                "answer": """Based on the DRHP documents, there is 1 pending litigation case involving Neha Bansal at Lenskart Solutions Limited. The case is classified as civil/criminal/tax/regulatory type. For detailed case information, please refer to the complete DRHP document. The company has disclosed this information as part of their regulatory compliance.""",
                "confidence": 0.92,
                "sources": ["Lenskart Solutions Limited DRHP Part 1", "Risk Factors Section"]
            },
            "directors": {
                "answer": """The independent directors identified across all companies include professionals with audit committee experience. Neha Bansal serves as Executive Director at Lenskart Solutions Limited with audit committee membership. She has extensive experience in the eyewear industry and holds multiple directorships in associated companies.""",
                "confidence": 0.88,
                "sources": ["Corporate Governance Section", "Board Composition Details"]
            },
            "ownership": {
                "answer": """The ownership structure shows Promoters holding 77.7%, Public shareholders 22.3%, with Institutional Investors at 15.5% and Foreign Investors at 8.2%. This indicates strong promoter control while maintaining adequate public float as per regulatory requirements.""",
                "confidence": 0.95,
                "sources": ["Shareholding Pattern", "Ownership Structure"]
            }
        }
        
        # Determine response type based on query
        if "litigation" in query.lower() or "legal" in query.lower():
            response = responses["litigation"]
        elif "director" in query.lower() or "independent" in query.lower():
            response = responses["directors"] 
        elif "ownership" in query.lower() or "shareholding" in query.lower():
            response = responses["ownership"]
        else:
            response = responses["directors"]  # Default
        
        print(f"Answer: {response['answer']}")
        print(f"Confidence: {response['confidence'] * 100:.1f}%")
        print(f"Sources: {', '.join(response['sources'])}")
        
        return response

    def demo_company_dashboard(self):
        """Show company dashboard features"""
        print("\n📈 Company Dashboard Demo")
        print("=" * 40)
        
        total_directors = sum(c["total_directors"] for c in self.demo_data["companies"])
        total_documents = sum(c["document_count"] for c in self.demo_data["companies"])
        
        print(f"📊 Platform Statistics:")
        print(f"  • Total Companies: {len(self.demo_data['companies'])}")
        print(f"  • Total Directors: {total_directors}")
        print(f"  • Documents Processed: {total_documents}")
        print(f"  • Average Accuracy: 85%")
        
        print(f"\n🏢 Company Overview:")
        for company in self.demo_data["companies"]:
            print(f"  • {company['company_name']}")
            print(f"    - Directors: {company['total_directors']}")
            print(f"    - Documents: {company['document_count']}")
            print(f"    - Updated: {company['last_updated'][:10]}")
            print()

def main():
    """Run the demo"""
    print("🎯 Veritas Enhanced IPO Intelligence Engine v2.0 Demo")
    print("=" * 60)
    print("AI-Powered RAG System for Director Due Diligence")
    print()
    
    demo = DemoDirectorExtractor()
    
    # 1. Show extraction capabilities
    demo.demo_extraction()
    
    # 2. Show RAG search capabilities  
    print("\n" + "=" * 60)
    print("🤖 AI-Powered Search Capabilities Demo")
    print("=" * 60)
    
    sample_queries = [
        "Are there any litigation cases involving directors?",
        "Who are the independent directors with audit experience?", 
        "What is the ownership structure of the companies?"
    ]
    
    for query in sample_queries:
        demo.demo_rag_search(query)
        print()
    
    # 3. Show dashboard features
    demo.demo_company_dashboard()
    
    # 4. Show key features
    print("\n🌟 Key Enhancement Features:")
    print("-" * 40)
    features = [
        "✅ Multi-company document processing",
        "✅ RAG-powered intelligent search", 
        "✅ Vector database storage (ChromaDB)",
        "✅ Real-time extraction progress",
        "✅ Enhanced director profiling",
        "✅ Litigation risk assessment",
        "✅ Integrity score visualization", 
        "✅ Cross-company director tracking",
        "✅ Professional network analysis",
        "✅ Responsive dashboard interface"
    ]
    
    for feature in features:
        print(f"  {feature}")
    
    print(f"\n📋 Next Steps:")
    print("  1. Add Google Gemini API key to .env file")
    print("  2. Install required Python packages")
    print("  3. Start backend: python enhanced_main.py")
    print("  4. Start frontend: npm start")
    print("  5. Access at http://localhost:3000")
    
    print(f"\n🚀 Ready to launch enhanced IPO intelligence!")

if __name__ == "__main__":
    main()