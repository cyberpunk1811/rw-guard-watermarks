"""
Script: scripts/export_docx_to_pdf.py
Purpose: Convert RWGuard_Final_Report.docx to PDF using Word COM automation via PowerShell.
"""

import os
import subprocess
import shutil

def main():
    docx_path = os.path.abspath("RWGuard_Final_Report.docx")
    pdf_path = os.path.abspath("RWGuard_Final_Report.pdf")
    
    print(f"Converting {docx_path} to {pdf_path} using Microsoft Word ...")
    
    ps_script = f"""
$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {{
    $doc = $word.Documents.Open("{docx_path.replace('\\', '\\\\')}")
    $doc.SaveAs([ref]"{pdf_path.replace('\\', '\\\\')}", [ref]17) # 17 = wdFormatPDF
    $doc.Close($false)
    Write-Output "Successfully exported PDF via Word COM!"
}} catch {{
    Write-Error $_.Exception.Message
    exit 1
}} finally {{
    $word.Quit()
}}
"""
    
    ps_file = "convert_pdf.ps1"
    with open(ps_file, "w", encoding="utf-8") as f:
        f.write(ps_script)
        
    res = subprocess.run(["powershell", "-ExecutionPolicy", "Bypass", "-File", ps_file], capture_output=True, text=True)
    print("STDOUT:", res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if os.path.exists(ps_file):
        os.remove(ps_file)
        
    assert os.path.exists(pdf_path), "Failed to generate PDF!"
    size = os.path.getsize(pdf_path)
    print(f"Generated PDF: {pdf_path} ({size:,} bytes)")
    
    dest_pdf = os.path.abspath("manuscript/RWGuard_Final_Report.pdf")
    shutil.copy2(pdf_path, dest_pdf)
    print(f"Copied to {dest_pdf}")

if __name__ == "__main__":
    main()
