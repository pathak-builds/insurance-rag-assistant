import fitz
import re

def extract_text_from_pdf(pdf_path: str) -> str:

    text = ""
    
    try:
        
        doc = fitz.open(pdf_path)
        
        for page in doc:
            text += page.get_text()
            
        doc.close()
        
        return text
    
    except Exception as e :
        
        raise Exception(f"Error while extracting text from PDF: {str(e)}")
    

def clean_text(text: str) -> str:
    
    text = re.sub(r'\s+', ' ', text)
    text = text.strip()
    
    return text

## Testing
# if __name__ == "__main__":
    
#     pdf_path = "sample.pdf"
    
#     extracted_text = extract_text_from_pdf(pdf_path)
    
#     print("\n===== EXTRACTED TEXT =====\n")
#     print(extracted_text[:2000])  # Print first 2000 characters
    
    
      