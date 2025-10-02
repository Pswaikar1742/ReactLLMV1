import os
import json
import pandas as pd
import google.generativeai as genai
from dotenv import load_dotenv
import fitz  # PyMuPDF
from pathlib import Path
import chromadb
from chromadb.config import Settings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import Chroma
from langchain.llms import GoogleGenerativeAI
from langchain.chains import RetrievalQA
from langchain.document_loaders import PyMuPDFLoader
from langchain.schema import Document
import re
from typing import List, Dict, Any
import uuid
from datetime import datetime

# Load environment variables
load_dotenv()

class EnhancedDirectorExtractor:
    def __init__(self):
        self.api_key = os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY not found in environment variables")
        
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        
        # Initialize embeddings
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        
        # Initialize text splitter
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
        )
        
        # Initialize vector database
        self.chroma_client = chromadb.PersistentClient(path="./chroma_db")
        self.collection_name = "company_documents"
        
        # Create or get collection
        try:
            self.collection = self.chroma_client.create_collection(
                name=self.collection_name,
                metadata={"hnsw:space": "cosine"}
            )
        except Exception:
            self.collection = self.chroma_client.get_collection(name=self.collection_name)
        
        # Initialize LangChain components
        self.llm = GoogleGenerativeAI(
            model="gemini-1.5-flash",
            google_api_key=self.api_key,
            temperature=0.1
        )

    def get_target_schema(self):
        """Read Excel file and return schema for director information"""
        try:
            excel_path = "./data/director company display v01.xlsx"
            if not os.path.exists(excel_path):
                # Copy from main datasets folder if not in data folder
                main_excel_path = "../../Datasets/director company display v01.xlsx"
                if os.path.exists(main_excel_path):
                    import shutil
                    os.makedirs("./data", exist_ok=True)
                    shutil.copy2(main_excel_path, excel_path)
                else:
                    print(f"Excel file not found")
                    return None
            
            df = pd.read_excel(excel_path)
            schema = {}
            for column in df.columns:
                schema[column] = ""
            
            # Enhanced schema with more detailed fields
            additional_fields = {
                "Company_Name": "",
                "Document_Type": "",
                "Ownership_Control": {
                    "Promoters_Percentage": 0,
                    "Public_Percentage": 0,
                    "Institutional_Investors": 0,
                    "Foreign_Investors": 0
                },
                "Associated_Companies": [],
                "Litigation_Investigations": {
                    "Pending_Litigation": 0,
                    "Past_Material_Proceedings": 0,
                    "Arbitration": 0,
                    "Type": "",
                    "Details": ""
                },
                "Regulatory_Enforcement": {
                    "SEBI_Orders": [],
                    "Status": "",
                    "Penalties": []
                },
                "Related_Party_Transactions": [],
                "Professional_Experience": [],
                "Education_Background": "",
                "Board_Committees": [],
                "Independence_Status": "",
                "Tenure": "",
                "Integrity_Score_Factors": {
                    "Enforcement_History": "",
                    "SBO_Transparency": "",
                    "RPT_Anomalies": "",
                    "Litigation_Status": "",
                    "Governance_Track_Record": ""
                }
            }
            
            schema.update(additional_fields)
            return schema
        
        except Exception as e:
            print(f"Error reading Excel file: {e}")
            return None

    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """Extract text from PDF using PyMuPDF"""
        try:
            doc = fitz.open(pdf_path)
            text = ""
            for page_num in range(len(doc)):
                page = doc.load_page(page_num)
                text += page.get_text()
            doc.close()
            return text
        except Exception as e:
            print(f"Error extracting text from {pdf_path}: {e}")
            return ""

    def copy_documents_to_data_folder(self):
        """Copy documents from main Datasets folder to backend data folder"""
        import shutil
        
        datasets_path = "../../Datasets"
        data_path = "./data"
        
        os.makedirs(data_path, exist_ok=True)
        
        if os.path.exists(datasets_path):
            for file in os.listdir(datasets_path):
                src = os.path.join(datasets_path, file)
                dst = os.path.join(data_path, file)
                if os.path.isfile(src) and not os.path.exists(dst):
                    shutil.copy2(src, dst)
                    print(f"Copied {file} to data folder")

    def process_company_documents(self, company_name: str, pdf_files: List[str]) -> Dict[str, Any]:
        """Process all documents for a specific company"""
        all_text = ""
        document_chunks = []
        
        for pdf_file in pdf_files:
            print(f"Processing {pdf_file}...")
            text = self.extract_text_from_pdf(pdf_file)
            if text:
                all_text += f"\n\n--- Content from {os.path.basename(pdf_file)} ---\n\n{text}"
                
                # Create chunks for vector storage
                chunks = self.text_splitter.split_text(text)
                for i, chunk in enumerate(chunks):
                    doc = Document(
                        page_content=chunk,
                        metadata={
                            "source": os.path.basename(pdf_file),
                            "company": company_name,
                            "chunk_id": f"{company_name}_{os.path.basename(pdf_file)}_{i}",
                            "timestamp": datetime.now().isoformat()
                        }
                    )
                    document_chunks.append(doc)
        
        # Store in vector database
        self.store_in_vector_db(document_chunks)
        
        return {"text": all_text, "chunks": len(document_chunks)}

    def store_in_vector_db(self, documents: List[Document]):
        """Store document chunks in ChromaDB"""
        try:
            for doc in documents:
                # Generate embedding
                embedding = self.embeddings.embed_query(doc.page_content)
                
                # Store in ChromaDB
                self.collection.add(
                    documents=[doc.page_content],
                    metadatas=[doc.metadata],
                    embeddings=[embedding],
                    ids=[doc.metadata["chunk_id"]]
                )
            print(f"Stored {len(documents)} document chunks in vector database")
        except Exception as e:
            print(f"Error storing documents in vector database: {e}")

    def extract_director_info_with_ai(self, company_text: str, company_name: str) -> Dict[str, Any]:
        """Extract director information using Gemini AI with enhanced prompting"""
        schema = self.get_target_schema()
        if not schema:
            return None
        
        # Enhanced prompt for better extraction
        prompt = f"""
        You are an expert financial analyst and due diligence specialist. Analyze the following DRHP/IPO document for {company_name} and extract comprehensive director information.

        IMPORTANT: Focus on ALL directors mentioned in the document, not just one specific person. Extract information for each director found.

        Target JSON Structure (extract for EACH director):
        {json.dumps(schema, indent=2)}

        EXTRACTION GUIDELINES:
        1. DIRECTOR IDENTIFICATION: Extract ALL directors mentioned in the document
        2. PERSONAL Details: Name, DIN, PAN, Age, Nationality, Address
        3. PROFESSIONAL: Current role, experience, education, previous positions
        4. FINANCIAL: Shareholding details, remuneration, stock options
        5. GOVERNANCE: Board committee memberships, independence status, tenure
        6. LEGAL: Any litigation, investigations, regulatory actions
        7. RELATIONSHIPS: Related party transactions, family connections
        8. INTEGRITY FACTORS: Past enforcement actions, transparency issues

        SPECIFIC SEARCH AREAS:
        - "Board of Directors" section
        - "Key Management Personnel" 
        - "Promoter and Promoter Group"
        - "Risk Factors" (for litigation)
        - "Related Party Transactions"
        - "Management Discussion and Analysis"
        - "Corporate Governance"

        COMPANY CONTEXT:
        Company Name: {company_name}
        Document Type: DRHP/IPO Prospectus

        Return a JSON array where each object represents one director with all available information filled in the schema format.
        If information is not available, use "Not specified in DRHP" rather than leaving blank.

        Document Text:
        {company_text[:50000]}  # Limit text to avoid token limits

        Provide ONLY the JSON response without any additional text.
        """

        try:
            print(f"Extracting director information for {company_name}...")
            response = self.model.generate_content(prompt)
            
            if not response or not response.text:
                print("No response from AI")
                return None
            
            response_text = response.text.strip()
            
            # Clean up response
            if response_text.startswith("```json"):
                response_text = response_text[7:]
            if response_text.endswith("```"):
                response_text = response_text[:-3]
            
            response_text = response_text.strip()
            
            # Parse JSON
            try:
                extracted_data = json.loads(response_text)
                return {
                    "company": company_name,
                    "directors": extracted_data if isinstance(extracted_data, list) else [extracted_data],
                    "extraction_timestamp": datetime.now().isoformat()
                }
            except json.JSONDecodeError as e:
                print(f"JSON parsing error: {e}")
                # Save raw response for debugging
                with open(f"raw_response_{company_name.replace(' ', '_')}.txt", 'w') as f:
                    f.write(response_text)
                return None
                
        except Exception as e:
            print(f"Error in AI extraction: {e}")
            return None

    def setup_rag_pipeline(self):
        """Setup RAG pipeline using LangChain"""
        try:
            # Create vector store from ChromaDB
            vectorstore = Chroma(
                client=self.chroma_client,
                collection_name=self.collection_name,
                embedding_function=self.embeddings
            )
            
            # Create retrieval QA chain
            self.qa_chain = RetrievalQA.from_chain_type(
                llm=self.llm,
                chain_type="stuff",
                retriever=vectorstore.as_retriever(
                    search_type="similarity",
                    search_kwargs={"k": 5}
                ),
                return_source_documents=True
            )
            
            print("RAG pipeline setup complete")
            return True
            
        except Exception as e:
            print(f"Error setting up RAG pipeline: {e}")
            return False

    def query_rag_system(self, query: str) -> Dict[str, Any]:
        """Query the RAG system"""
        try:
            if not hasattr(self, 'qa_chain'):
                self.setup_rag_pipeline()
            
            result = self.qa_chain({"query": query})
            
            return {
                "answer": result["result"],
                "source_documents": [
                    {
                        "content": doc.page_content[:500],
                        "metadata": doc.metadata
                    } for doc in result.get("source_documents", [])
                ]
            }
        except Exception as e:
            print(f"Error in RAG query: {e}")
            return {"answer": f"Error processing query: {e}", "source_documents": []}

    def process_all_companies(self):
        """Process all companies in the datasets"""
        self.copy_documents_to_data_folder()
        
        data_folder = "./data"
        companies_data = []
        
        # Group PDF files by company
        company_files = {
            "Lenskart Solutions Limited": [],
            "ICICI Prudential Asset Management": [],
            "Shree Ram Twistex Limited": []
        }
        
        # Scan for PDF files and categorize
        for file_path in Path(data_folder).glob("*.pdf"):
            filename = file_path.name.lower()
            if "lenskart" in filename:
                company_files["Lenskart Solutions Limited"].append(str(file_path))
            elif "icici" in filename:
                company_files["ICICI Prudential Asset Management"].append(str(file_path))
            elif "shree" in filename or "twistex" in filename:
                company_files["Shree Ram Twistex Limited"].append(str(file_path))
        
        # Process each company
        all_extracted_data = []
        
        for company_name, pdf_files in company_files.items():
            if pdf_files:
                print(f"\n=== Processing {company_name} ===")
                
                # Process documents and store in vector DB
                processing_result = self.process_company_documents(company_name, pdf_files)
                
                # Extract director information with AI
                director_data = self.extract_director_info_with_ai(
                    processing_result["text"], 
                    company_name
                )
                
                if director_data:
                    all_extracted_data.append(director_data)
                    print(f"Extracted data for {len(director_data.get('directors', []))} directors from {company_name}")
        
        # Save all extracted data
        output_file = "all_companies_director_data.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(all_extracted_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n=== Processing Complete ===")
        print(f"Processed {len(all_extracted_data)} companies")
        print(f"Data saved to {output_file}")
        
        # Setup RAG pipeline
        self.setup_rag_pipeline()
        
        return all_extracted_data

def main():
    try:
        extractor = EnhancedDirectorExtractor()
        result = extractor.process_all_companies()
        
        # Test RAG system
        print("\n=== Testing RAG System ===")
        test_queries = [
            "Who are the directors of Lenskart Solutions Limited?",
            "What are the litigation details for any company?",
            "Tell me about the ownership structure of ICICI Prudential",
            "What is the professional experience of directors?"
        ]
        
        for query in test_queries:
            print(f"\nQuery: {query}")
            response = extractor.query_rag_system(query)
            print(f"Answer: {response['answer'][:300]}...")
        
    except Exception as e:
        print(f"Error in main execution: {e}")

if __name__ == "__main__":
    main()