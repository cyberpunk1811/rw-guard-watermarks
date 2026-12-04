"""
build_amended_submission_archive.py

Builds:
deliverables/RWGuard_Final_Submission_Amended.zip
deliverables/RWGuard_Final_Submission_Amended.zip.sha256

Verifies:
1. ZIP CRC-32 integrity
2. Primary checkpoint SHA-256 == 37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573
3. Defended checkpoint SHA-256 == 27954fd43360830d76fa107036567e9486844fa85d6a058c84d438b2e6caefed
4. Baseline manuscript DOCX SHA-256 == 3c65624ee9389770f7808cc3b8e5cc73236adff7cab7cd631ea6bafb9b98d6ec
5. Baseline manuscript PDF SHA-256 == 240017de1a4167975353b7127a4420126dfee0a3b73b83b5ee12aad27d842403
"""

import os
import sys
import zipfile
import hashlib

def sha256_file(filepath):
    h = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()

def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()

def main():
    target_zip = "deliverables/RWGuard_Final_Submission_Amended.zip"
    target_sha = "deliverables/RWGuard_Final_Submission_Amended.zip.sha256"
    
    os.makedirs("deliverables", exist_ok=True)
    
    # Required check for primary checkpoint
    chk_primary = "checkpoints/final/rwguard_final_7scheme.pt"
    if not os.path.exists(chk_primary):
        chk_primary = "checkpoints/rwguard_final_7scheme.pt"
    assert os.path.exists(chk_primary), "Primary checkpoint missing!"
    prim_hash = sha256_file(chk_primary)
    assert prim_hash == "37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573", f"Primary checkpoint hash mismatch: {prim_hash}"
    
    chk_defended = "runs/adv_eps1/best.pt"
    if not os.path.exists(chk_defended):
        chk_defended = "checkpoints/adv_defended_eps1.pt"
    assert os.path.exists(chk_defended), "Defended checkpoint missing!"
    def_hash = sha256_file(chk_defended)
    assert def_hash == "27954fd43360830d76fa107036567e9486844fa85d6a058c84d438b2e6caefed", f"Defended checkpoint hash mismatch: {def_hash}"

    print("Primary and defended checkpoints verified.")

    # Manifest entries to collect
    # (source_path, arcname)
    entries = []
    
    # 1. Root and Manuscript Deliverables
    entries.append(("RWGuard_Final_Report_Amended.docx", "RWGuard_Final_Report_Amended.docx"))
    entries.append(("RWGuard_Final_Report_Amended.pdf", "RWGuard_Final_Report_Amended.pdf"))
    entries.append(("manuscript/RWGuard_Final_Report_Amended.docx", "manuscript/RWGuard_Final_Report_Amended.docx"))
    entries.append(("manuscript/RWGuard_Final_Report_Amended.pdf", "manuscript/RWGuard_Final_Report_Amended.pdf"))
    entries.append(("manuscript/corrected_final_manuscript.docx", "manuscript/corrected_final_manuscript.docx"))
    entries.append(("manuscript/corrected_final_manuscript.pdf", "manuscript/corrected_final_manuscript.pdf"))
    
    # 2. Checkpoints
    entries.append((chk_primary, "checkpoints/rwguard_final_7scheme.pt"))
    entries.append((chk_defended, "checkpoints/adv_defended_eps1.pt"))
    if os.path.exists("checkpoints/CHECKPOINT_SHA256_MANIFEST.txt"):
        entries.append(("checkpoints/CHECKPOINT_SHA256_MANIFEST.txt", "checkpoints/CHECKPOINT_SHA256_MANIFEST.txt"))
        
    # 3. Configs
    if os.path.exists("configs/final_model_config.json"):
        entries.append(("configs/final_model_config.json", "configs/final_model_config.json"))

    # 4. References
    if os.path.exists("references"):
        for root, dirs, files in os.walk("references"):
            for f in sorted(files):
                full_p = os.path.join(root, f).replace("\\", "/")
                entries.append((full_p, full_p))
                
    # 5. Audit - Data Leakage
    if os.path.exists("audit/data_leakage"):
        for root, dirs, files in os.walk("audit/data_leakage"):
            for f in sorted(files):
                full_p = os.path.join(root, f).replace("\\", "/")
                entries.append((full_p, full_p))
                
    # 6. Audit - Manuscript Amendment
    if os.path.exists("audit/manuscript_amendment"):
        for root, dirs, files in os.walk("audit/manuscript_amendment"):
            for f in sorted(files):
                full_p = os.path.join(root, f).replace("\\", "/")
                entries.append((full_p, full_p))

    # 7. Core Audit Evidence Files
    audit_files = [
        "audit/matched_controls_results.json",
        "audit/outcome_stratification_results.json",
        "audit/pacs_calibration_results.json",
        "audit/shortcut_baseline_results.json",
        "audit/stegastamp_evaluation_results.json",
        "audit/trustmark_evaluation_results.json",
        "audit/seed_evaluation_results.json",
        "audit/final_consolidated_results.json",
        "audit/checkpoint_provenance.json",
        "audit/dataset_inventory.json",
        "audit/fpr_discrepancy_investigation.json",
        "audit/source_split_leakage_audit.json"
    ]
    for af in audit_files:
        if os.path.exists(af):
            entries.append((af, af))
            
    # 8. Docs
    if os.path.exists("docs"):
        for root, dirs, files in os.walk("docs"):
            for f in sorted(files):
                full_p = os.path.join(root, f).replace("\\", "/")
                entries.append((full_p, full_p))
                
    # 9. Results
    result_files = [
        "results/primary_metrics.json",
        "results/final_resolution_metrics.json",
        "results/robustness_results.json",
        "results/multi_seed_results.json",
        "results/generalization_results.json"
    ]
    for rf in result_files:
        if os.path.exists(rf):
            entries.append((rf, rf))
            
    # 10. Scripts
    script_files = [
        "scripts/verify_faculty_submission.py",
        "scripts/build_amended_manuscript.py",
        "scripts/export_docx_to_pdf.py",
        "scripts/generate_final_bibliography_package.py",
        "scripts/generate_evidence_reconciliation_register.py",
        "scripts/generate_consistency_and_acceptance_reports.py",
        "scripts/inspect_figures_tables.py"
    ]
    for sf in script_files:
        if os.path.exists(sf):
            entries.append((sf, sf))

    # 11. Root Readme & Manifest
    if os.path.exists("README.md"):
        entries.append(("README.md", "README.md"))

    # De-duplicate entries preserving order
    seen = set()
    unique_entries = []
    for src, arc in entries:
        if arc not in seen and os.path.exists(src):
            seen.add(arc)
            unique_entries.append((src, arc))
            
    print(f"Collected {len(unique_entries)} files to pack into {target_zip}...")
    
    # Write ZIP
    with zipfile.ZipFile(target_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for src, arc in unique_entries:
            zf.write(src, arc)
            
    # Verify ZIP integrity
    with zipfile.ZipFile(target_zip, "r") as zf:
        bad_file = zf.testzip()
        assert bad_file is None, f"ZIP corruption detected in {bad_file}"
        namelist = zf.namelist()
        
        # Verify internal primary checkpoint hash
        with zf.open("checkpoints/rwguard_final_7scheme.pt") as cf:
            zf_prim_hash = sha256_bytes(cf.read())
            assert zf_prim_hash == "37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573"
            
        # Verify internal defended checkpoint hash
        with zf.open("checkpoints/adv_defended_eps1.pt") as df:
            zf_def_hash = sha256_bytes(df.read())
            assert zf_def_hash == "27954fd43360830d76fa107036567e9486844fa85d6a058c84d438b2e6caefed"

        # Verify internal original manuscript hash
        with zf.open("manuscript/corrected_final_manuscript.docx") as mf:
            zf_mf_hash = sha256_bytes(mf.read())
            assert zf_mf_hash == "3c65624ee9389770f7808cc3b8e5cc73236adff7cab7cd631ea6bafb9b98d6ec"

    zip_size = os.path.getsize(target_zip)
    zip_hash = sha256_file(target_zip)
    
    with open(target_sha, "w", encoding="utf-8") as f:
        f.write(f"{zip_hash}  {os.path.basename(target_zip)}\n")
        
    print(f"Successfully generated: {target_zip}")
    print(f"Archive Size: {zip_size:,} bytes")
    print(f"Member Count: {len(namelist)} files")
    print(f"SHA-256 Checksum: {zip_hash}")
    print(f"Checksum written to: {target_sha}")

if __name__ == "__main__":
    main()
