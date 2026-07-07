import io
import sys
from pypdf import PdfReader
import pandas as pd

def extract_pdf():
    try:
        reader = PdfReader("Artificial intelligence P1.pdf")
        text = ""
        for i, page in enumerate(reader.pages):
            text += f"--- Page {i+1} ---\n"
            text += page.extract_text() + "\n"
        
        with open("pdf_text.txt", "w", encoding="utf-8") as f:
            f.write(text)
        print("PDF extracted successfully to pdf_text.txt")
    except Exception as e:
        print(f"Error extracting PDF: {e}")

def extract_excel():
    try:
        df = pd.read_excel("Dataset for Data Analytics.xlsx")
        
        # Capture info output
        buffer = io.StringIO()
        df.info(buf=buffer)
        info_str = buffer.getvalue()
        
        with open("data_info.txt", "w", encoding="utf-8") as f:
            f.write("=== DATA INFO ===\n")
            f.write(info_str + "\n")
            f.write("=== HEAD (5 ROWS) ===\n")
            f.write(df.head().to_string() + "\n")
            
            f.write("=== BASIC STATS ===\n")
            f.write(df.describe().to_string() + "\n")
            
        print("Excel extracted successfully to data_info.txt")
    except Exception as e:
        print(f"Error extracting Excel: {e}")

if __name__ == "__main__":
    extract_pdf()
    extract_excel()
