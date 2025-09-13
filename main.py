import os
import sys
import fitz  # pymupdf4llm is a drop-in replacement for PyMuPDF

PDF_DIR = 'pdfs'  # Change this to your PDF folder

def process_pdf(file_path):
    doc = fitz.open(file_path)
    print(f'Processing: {file_path}')
    print(f'Number of pages: {doc.page_count}')
    # Example: print first page text
    if doc.page_count > 0:
        page = doc.load_page(0)
        print(page.get_text())
    doc.close()

def main():
    if not os.path.exists(PDF_DIR):
        print(f'PDF directory "{PDF_DIR}" does not exist.')
        sys.exit(1)
    for filename in os.listdir(PDF_DIR):
        if filename.lower().endswith('.pdf'):
            process_pdf(os.path.join(PDF_DIR, filename))

if __name__ == '__main__':
    main()
