

import pymupdf
import pymupdf4llm
import pathlib
import os
import fitz  # PyMuPDF

# Input and output directories
INPUT_DIR = r"D:\OneDrive-Sean\OneDrive\_Notes\notes-shadowrun\pdfs"
OUTPUT_DIR = r"D:/temp/output/markdown/"
os.makedirs(OUTPUT_DIR, exist_ok=True)

for filename in os.listdir(INPUT_DIR):
    if filename.lower().endswith('.pdf'):
        pdf_path = os.path.join(INPUT_DIR, filename)
        doc = pymupdf.open(pdf_path)
        md_text = pymupdf4llm.to_markdown(doc, force_text=True, detect_bg_color=False, ignore_graphics=True)
        md_filename = os.path.splitext(filename)[0] + ".md"
        output_path = os.path.join(OUTPUT_DIR, md_filename)
        pathlib.Path(output_path).write_bytes(md_text.encode())
        print(f"Processed {filename} -> {output_path}")


