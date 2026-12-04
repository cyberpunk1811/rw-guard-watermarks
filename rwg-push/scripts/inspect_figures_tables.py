"""
inspect_figures_tables.py - Inspect and verify all figures, tables, numbers and citations in RWGuard_Final_Report_Amended.docx
"""
import os
import sys
import re
import csv
import docx

def main():
    doc_path = "manuscript/RWGuard_Final_Report_Amended.docx"
    doc = docx.Document(doc_path)
    
    print(f"Total paragraphs: {len(doc.paragraphs)}")
    print(f"Total tables: {len(doc.tables)}")
    print(f"Total inline shapes: {len(doc.inline_shapes)}")
    
    # 1. Inspect Images & surrounding text
    print("\n--- INLINE SHAPES / FIGURES ---")
    fig_idx = 1
    for i, p in enumerate(doc.paragraphs):
        has_blip = False
        for r in p.runs:
            if r._element.xpath('.//a:blip'):
                has_blip = True
                break
        if has_blip:
            # Check p.text or adjacent paragraphs for caption
            prev_txt = doc.paragraphs[i-1].text.strip() if i > 0 else ""
            curr_txt = p.text.strip()
            next_txt = doc.paragraphs[i+1].text.strip() if i+1 < len(doc.paragraphs) else ""
            print(f"Figure {fig_idx} (found at P{i}):")
            print(f"  Prev P{i-1}: {prev_txt[:100]}")
            print(f"  Curr P{i}: {curr_txt[:100]}")
            print(f"  Next P{i+1}: {next_txt[:100]}")
            fig_idx += 1

    # 2. Inspect Tables
    print("\n--- TABLES ---")
    for i, t in enumerate(doc.tables):
        rows = len(t.rows)
        cols = len(t.columns)
        first_row = [c.text.strip().replace('\n', ' ') for c in t.rows[0].cells]
        print(f"Table index {i}: ({rows}x{cols}) Header: {first_row[:4]}")

if __name__ == "__main__":
    main()
