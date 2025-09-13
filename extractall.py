import pymupdf
import pymupdf4llm
import pathlib
import os
import fitz  # PyMuPDF

INPUT_DIR = r"D:\OneDrive-Sean\OneDrive\_Notes\notes-shadowrun\pdfs"
OUTPUT_DIR = r"D:/temp/output/markdown/"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def label_special_blocks(page):
    labeled_blocks = []
    for block in page.get_text("dict")["blocks"]:
        # Heuristic: If block has a background color, border, or is a text box, label it
        if block.get("type") == 0:  # text block
            bbox = block.get("bbox")
            # Example heuristics: block width < 60% of page, or block is offset from main text
            page_width = page.rect.width
            block_width = bbox[2] - bbox[0]
            if block_width < 0.6 * page_width or bbox[0] > 0.2 * page_width:
                text = "".join([span["text"] for line in block["lines"] for span in line["spans"]])
                # You can refine this logic to detect sidebars, callouts, etc.
                labeled_blocks.append(f"> [SPECIAL BLOCK]\n{text}\n")
    return labeled_blocks

for filename in os.listdir(INPUT_DIR):
    if filename.lower().endswith('.pdf'):
        pdf_path = os.path.join(INPUT_DIR, filename)
        doc = pymupdf.open(pdf_path)
        md_text = pymupdf4llm.to_markdown(doc, force_text=True, detect_bg_color=False, ignore_graphics=True)
        # Add special block detection
        special_blocks = []
        for page in doc:
            special_blocks.extend(label_special_blocks(page))
        # Append special blocks to the end of the markdown (or insert as needed)
        if special_blocks:
            md_text += "\n\n" + "\n".join(special_blocks)
        md_filename = os.path.splitext(filename)[0] + ".md"
        output_path = os.path.join(OUTPUT_DIR, md_filename)
        pathlib.Path(output_path).write_bytes(md_text.encode())
        print(f"Processed {filename} -> {output_path}")