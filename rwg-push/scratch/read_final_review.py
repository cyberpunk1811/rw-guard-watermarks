import docx

doc = docx.Document(r'C:\Users\advai\.gemini\antigravity\brain\3607de8d-963e-49ed-ab52-992ed93ae4d1\.user_uploaded\media_1793960388142_4932b3e3.docx')

print(f"Total paragraphs: {len(doc.paragraphs)}")
print(f"Total tables: {len(doc.tables)}")

for i in range(118, len(doc.paragraphs)):
    t = doc.paragraphs[i].text.strip()
    if t:
        print(f"P[{i}]: {repr(t)}")

print("\n--- TABLES IN FINAL REVIEW.DOCX ---")
for t_idx, table in enumerate(doc.tables):
    print(f"\nTable {t_idx} (rows: {len(table.rows)}, cols: {len(table.columns)}):")
    for r_idx, row in enumerate(table.rows):
        cells = [c.text.strip().replace("\n", " ") for c in row.cells]
        print(f"  R{r_idx}: {' | '.join(cells)}")
