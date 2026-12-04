import docx

doc = docx.Document(r'C:\Users\advai\.gemini\antigravity\brain\3607de8d-963e-49ed-ab52-992ed93ae4d1\.user_uploaded\media_1793960388142_4932b3e3.docx')

with open(r'D:\projects\rwg-push\scratch\final_review_dump.txt', 'w', encoding='utf-8') as out:
    out.write(f"Total paragraphs: {len(doc.paragraphs)}\n")
    out.write(f"Total tables: {len(doc.tables)}\n\n")

    for i, p in enumerate(doc.paragraphs):
        t = p.text.strip()
        if t:
            out.write(f"P[{i}]: {t}\n")

    out.write("\n--- TABLES IN FINAL REVIEW.DOCX ---\n")
    for t_idx, table in enumerate(doc.tables):
        out.write(f"\nTable {t_idx} (rows: {len(table.rows)}, cols: {len(table.columns)}):\n")
        for r_idx, row in enumerate(table.rows):
            cells = [c.text.strip().replace("\n", " ") for c in row.cells]
            out.write(f"  R{r_idx}: {' | '.join(cells)}\n")

print("Dumped to D:\\projects\\rwg-push\\scratch\\final_review_dump.txt")
