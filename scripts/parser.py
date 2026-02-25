import os
import fitz

RAW_DIR = "data/raw"
PROCESSED_DIR = "data/processed"

os.makedirs(PROCESSED_DIR, exist_ok=True)

def parse_legal_pdf():
    pdf_files = [f for f in os.listdir(RAW_DIR) if f.endswith(".pdf")]
    
    if not pdf_files:
        print(f"No PDF found in {RAW_DIR}")
        return

    for filename in pdf_files:
        pdf_path = os.path.join(RAW_DIR, filename)
        
        try:
            doc = fitz.open(pdf_path)
            full_text = ""
            
            for page_num, page in enumerate(doc):
                page_text = page.get_text("text")
                full_text += f"\n--- PAGE {page_num + 1} ---\n" 
                full_text += page_text
            
            output_filename = filename.replace(".pdf", ".txt")
            output_path = os.path.join(PROCESSED_DIR, output_filename)
            
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(full_text.strip())
                
            print(f"Success: {output_filename}")
            
        except Exception as e:
            print(f"Error {filename}: {e}")

if __name__ == "__main__":
    parse_legal_pdf()