"""
build_definitive_package.py

Builds:
- RWGuard_Final_Submission.zip (root and in deliverables/)
- RWGuard_Final_Submission.zip.sha256

Verifies:
- CRC-32 integrity of all zip members
- Primary checkpoint SHA-256 == 37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573
- Defended checkpoint SHA-256 == 27954fd43360830d76fa107036567e9486844fa85d6a058c84d438b2e6caefed
- Original baseline manuscript DOCX SHA-256 == 3c65624ee9389770f7808cc3b8e5cc73236adff7cab7cd631ea6bafb9b98d6ec
"""

import os
import sys
import zipfile
import hashlib
import shutil

def sha256_file(filepath):
    h = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()

def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()

def main():
    target_zip = "RWGuard_Final_Submission.zip"
    deliv_zip = "deliverables/RWGuard_Final_Submission.zip"
    target_sha = "RWGuard_Final_Submission.zip.sha256"
    deliv_sha = "deliverables/RWGuard_Final_Submission.zip.sha256"
    
    os.makedirs("deliverables", exist_ok=True)
    
    # 1. Verify Checkpoints
    chk_primary = "checkpoints/final/rwguard_final_7scheme.pt"
    assert os.path.exists(chk_primary), "Primary checkpoint missing!"
    prim_hash = sha256_file(chk_primary)
    assert prim_hash == "37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573", f"Primary hash mismatch: {prim_hash}"
    
    chk_defended = "runs/adv_eps1/best.pt"
    assert os.path.exists(chk_defended), "Defended checkpoint missing!"
    def_hash = sha256_file(chk_defended)
    assert def_hash == "27954fd43360830d76fa107036567e9486844fa85d6a058c84d438b2e6caefed", f"Defended hash mismatch: {def_hash}"

    print("Primary and defended checkpoints verified.")

    entries = []
    
    # Root deliverables
    entries.append(("RWGuard_Final_Report.docx", "RWGuard_Final_Report.docx"))
    entries.append(("RWGuard_Final_Report.pdf", "RWGuard_Final_Report.pdf"))
    entries.append(("README_FINAL_SUBMISSION.md", "README_FINAL_SUBMISSION.md"))
    entries.append(("FINAL_EXECUTION_SUMMARY.md", "FINAL_EXECUTION_SUMMARY.md"))
    
    # manuscript/
    entries.append(("manuscript/RWGuard_Final_Report.docx", "manuscript/RWGuard_Final_Report.docx"))
    entries.append(("manuscript/RWGuard_Final_Report.pdf", "manuscript/RWGuard_Final_Report.pdf"))
    entries.append(("manuscript/corrected_final_manuscript.docx", "manuscript/corrected_final_manuscript.docx"))
    entries.append(("manuscript/corrected_final_manuscript.pdf", "manuscript/corrected_final_manuscript.pdf"))
    
    # checkpoints/
    entries.append((chk_primary, "checkpoints/rwguard_final_7scheme.pt"))
    entries.append((chk_defended, "checkpoints/adv_defended_eps1.pt"))
    if os.path.exists("checkpoints/CHECKPOINT_SHA256_MANIFEST.txt"):
        entries.append(("checkpoints/CHECKPOINT_SHA256_MANIFEST.txt", "checkpoints/CHECKPOINT_SHA256_MANIFEST.txt"))
        
    # configs/
    if os.path.exists("configs/final_model_config.json"):
        entries.append(("configs/final_model_config.json", "configs/final_model_config.json"))

    # figures/
    if os.path.exists("figures"):
        for root, dirs, files in os.walk("figures"):
            for f in sorted(files):
                full_p = os.path.join(root, f).replace("\\", "/")
                entries.append((full_p, full_p))

    # references/
    if os.path.exists("references"):
        for root, dirs, files in os.walk("references"):
            for f in sorted(files):
                full_p = os.path.join(root, f).replace("\\", "/")
                entries.append((full_p, full_p))

    # audit/data_leakage/
    if os.path.exists("audit/data_leakage"):
        for root, dirs, files in os.walk("audit/data_leakage"):
            for f in sorted(files):
                full_p = os.path.join(root, f).replace("\\", "/")
                entries.append((full_p, full_p))

    # audit/final/
    if os.path.exists("audit/final"):
        for root, dirs, files in os.walk("audit/final"):
            for f in sorted(files):
                full_p = os.path.join(root, f).replace("\\", "/")
                entries.append((full_p, full_p))

    # results/
    if os.path.exists("results"):
        for root, dirs, files in os.walk("results"):
            for f in sorted(files):
                full_p = os.path.join(root, f).replace("\\", "/")
                entries.append((full_p, full_p))

    # predictions/
    pred_files = [
        "final_faculty_remediation/predictions/fresh_primary_test_predictions.csv",
        "results/final_primary/fresh_predictions.csv",
        "results/final_primary/fresh_predictions.npz",
        "audit/final_independent_verification/primary_per_sample_predictions.csv"
    ]
    for pf in pred_files:
        if os.path.exists(pf):
            arc = f"predictions/{os.path.basename(pf)}"
            entries.append((pf, arc))

    # scripts/
    if os.path.exists("scripts"):
        for root, dirs, files in os.walk("scripts"):
            for f in sorted(files):
                full_p = os.path.join(root, f).replace("\\", "/")
                entries.append((full_p, full_p))

    # De-duplicate entries
    seen = set()
    unique_entries = []
    for src, arc in entries:
        if arc not in seen and os.path.exists(src):
            seen.add(arc)
            unique_entries.append((src, arc))
            
    print(f"Collected {len(unique_entries)} files to pack into {target_zip}...")
    
    with zipfile.ZipFile(target_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for src, arc in unique_entries:
            zf.write(src, arc)
            
    # Verify ZIP integrity
    with zipfile.ZipFile(target_zip, "r") as zf:
        bad_file = zf.testzip()
        assert bad_file is None, f"ZIP corruption detected in {bad_file}"
        namelist = zf.namelist()
        
        with zf.open("checkpoints/rwguard_final_7scheme.pt") as cf:
            assert sha256_bytes(cf.read()) == "37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573"
            
        with zf.open("checkpoints/adv_defended_eps1.pt") as df:
            assert sha256_bytes(df.read()) == "27954fd43360830d76fa107036567e9486844fa85d6a058c84d438b2e6caefed"

        with zf.open("manuscript/corrected_final_manuscript.docx") as mf:
            assert sha256_bytes(mf.read()) == "3c65624ee9389770f7808cc3b8e5cc73236adff7cab7cd631ea6bafb9b98d6ec"

    zip_size = os.path.getsize(target_zip)
    zip_hash = sha256_file(target_zip)
    
    with open(target_sha, "w", encoding="utf-8") as f:
        f.write(f"{zip_hash}  {os.path.basename(target_zip)}\n")
        
    # Copy to deliverables/
    shutil.copy2(target_zip, deliv_zip)
    shutil.copy2(target_sha, deliv_sha)
    
    print(f"Successfully generated: {target_zip} and {deliv_zip}")
    print(f"Archive Size: {zip_size:,} bytes")
    print(f"Member Count: {len(namelist)} files")
    print(f"SHA-256 Checksum: {zip_hash}")

if __name__ == "__main__":
    main()
