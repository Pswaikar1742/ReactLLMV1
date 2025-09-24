import os
import json
import pandas as pd
import google.generativeai as genai
from dotenv import load_dotenv
import fitz  # PyMuPDF
from pathlib import Path

# Load environment variables
load_dotenv()

def get_target_schema():
    """
    Read the Excel file and return a dictionary representing the desired JSON structure for one director.
    The keys should be the column headers, and the values should be empty placeholders.
    """
    try:
        # Read the Excel file
        excel_path = "./data/director company display v01.xlsx"
        if not os.path.exists(excel_path):
            print(f"Excel file not found at {excel_path}")
            return None
        
        df = pd.read_excel(excel_path)
        
        # Create schema based on column headers
        schema = {}
        for column in df.columns:
            schema[column] = ""
        
        # Add additional fields that might be useful for the profile
        additional_fields = {
            "Ownership & Control": {
                "Promoters": 0,
                "Investors": 0,
                "Public": 0
            },
            "Litigation & Investigations": "",
            "Experience": "",
            "Education": "",
            "Current Role": "",
            "Associated Companies": []
        }
        
        schema.update(additional_fields)
        
        print("Target schema created successfully")
        return schema
        
    except Exception as e:
        print(f"Error reading Excel file: {e}")
        return None

def extract_text_from_pdf(pdf_path):
    """
    Extract text content from a PDF file using PyMuPDF.
    """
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

def extract_data_from_pdfs():
    """
    Main function to extract data from PDFs and process it using Gemini API.
    """
    # 1. Take a folder path as input
    folder_path = "./data"
    
    if not os.path.exists(folder_path):
        print(f"Data folder not found at {folder_path}")
        return
    
    # 2-4. Iterate through PDFs and extract text
    all_text = ""
    pdf_files = []
    
    for file_path in Path(folder_path).glob("*.pdf"):
        print(f"Processing {file_path.name}...")
        pdf_text = extract_text_from_pdf(str(file_path))
        all_text += f"\n\n--- Content from {file_path.name} ---\n\n{pdf_text}"
        pdf_files.append(file_path.name)
    
    if not all_text.strip():
        print("No text extracted from PDFs")
        return
    
    print(f"Successfully extracted text from {len(pdf_files)} PDF files")
    
    # 5. Get the target JSON schema
    target_schema = get_target_schema()
    if not target_schema:
        print("Failed to get target schema")
        return
    
    # 6. Configure Google Gemini API
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("GOOGLE_API_KEY not found in environment variables")
        print("Please add your Gemini API key to the .env file")
        return
    
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    # 7. Create detailed prompt for Gemini
    prompt = f"""
    You are an expert financial analyst specializing in IPO due diligence and director profiling. 
    
    I am providing you with the complete DRHP (Draft Red Herring Prospectus) text from Lenskart Solutions Limited IPO documents.
    
    Your task is to carefully analyze this text and extract comprehensive information about the director "Neha Bansal" to populate the following JSON structure:
    
    {json.dumps(target_schema, indent=2)}
    
    Please follow these specific instructions:
    
    1. Focus specifically on "Neha Bansal" - extract all relevant information about her
    2. For "Person Name", use exactly "Neha Bansal"
    3. Extract her DIN (Director Identification Number) and PAN details
    4. Identify her role (likely Independent Director)
    5. Extract her educational background and professional experience
    6. For "Ownership & Control", extract the shareholding percentages for Promoters, Investors, and Public from the DRHP
    7. For "Litigation & Investigations", extract any legal proceedings, investigations, or regulatory actions mentioned about her or the company
    8. For "Associated Companies", list companies where she serves or has served as director
    9. Fill in all other relevant fields from the DRHP text
    
    Ensure the response is a valid JSON object that matches the provided schema exactly. 
    If specific information is not available, use appropriate placeholder text like "Not specified in DRHP" rather than leaving fields empty.
    
    Here is the complete DRHP text to analyze:
    
    {all_text}
    
    Please provide only the JSON response without any additional text or formatting.
    """
    
    try:
        print("Sending request to Gemini API...")
        response = model.generate_content(prompt)
        
        if not response or not response.text:
            print("No response received from Gemini API")
            return
        
        # Parse the response
        response_text = response.text.strip()
        
        # Clean up the response to extract JSON
        if response_text.startswith("```json"):
            response_text = response_text[7:]
        if response_text.endswith("```"):
            response_text = response_text[:-3]
        
        response_text = response_text.strip()
        
        # 9. Parse and save the JSON response
        try:
            processed_data = json.loads(response_text)
            
            # Save to file
            output_path = "processed_data.json"
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(processed_data, f, indent=2, ensure_ascii=False)
            
            print(f"Successfully processed data and saved to {output_path}")
            print("Data extraction completed!")
            
        except json.JSONDecodeError as e:
            print(f"Error parsing JSON response: {e}")
            print("Raw response:")
            print(response_text)
            
            # Save raw response for debugging
            with open("raw_response.txt", 'w', encoding='utf-8') as f:
                f.write(response_text)
            print("Raw response saved to raw_response.txt for debugging")
    
    except Exception as e:
        print(f"Error calling Gemini API: {e}")

if __name__ == "__main__":
    extract_data_from_pdfs()