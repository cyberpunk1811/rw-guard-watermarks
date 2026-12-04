"""
Script: scripts/build_leakage_audit_submission_zip.py
Purpose: Build updated submission archive RW_GUARD_FINAL_FACULTY_SUBMISSION_WITH_LEAKAGE_AUDIT.zip
         incorporating all baseline files plus complete data-leakage audit artifacts,
         bibliography recovery packages, integration guides, and reproduction scripts.
"""

import os
import zipfile
import hashlib

def sha256_of_bytes(data: bytes) -> str:
    h = hashlib.sha256()
    h.update(data)
    return h.hexdigest()

def sha256_of_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()

def main():
    base_zip_path = "deliverables/RW_GUARD_FINAL_FACULTY_SUBMISSION.zip"
    out_zip_path = "deliverables/RW_GUARD_FINAL_FACULTY_SUBMISSION_WITH_LEAKAGE_AUDIT.zip"
    out_sha_path = "deliverables/RW_GUARD_FINAL_FACULTY_SUBMISSION_WITH_LEAKAGE_AUDIT.sha256"
    
    print(f"Reading baseline archive: {base_zip_path}")
    assert os.path.exists(base_zip_path), f"Baseline ZIP not found at {base_zip_path}"
    
    base_sha = sha256_of_file(base_zip_path)
    print(f"Baseline ZIP SHA-256: {base_sha}")
    
    # Files to add from workspace
    additional_files = []
    
    # 1. audit/data_leakage/
    audit_leakage_dir = "audit/data_leakage"
    for root, dirs, files in os.walk(audit_leakage_dir):
        for f in sorted(files):
            full_p = os.path.join(root, f)
            arc_p = full_p.replace("\\", "/")
            additional_files.append((full_p, arc_p))
            
    # 2. references/
    ref_dir = "references"
    for root, dirs, files in os.walk(ref_dir):
        for f in sorted(files):
            full_p = os.path.join(root, f)
            arc_p = full_p.replace("\\", "/")
            additional_files.append((full_p, arc_p))
            
    # 3. New docs
    new_docs = [
        "docs/MANUSCRIPT_INTEGRATION_GUIDE.md",
        "docs/DATA_LEAKAGE_AUDIT_SUMMARY.md",
        "docs/REFERENCE_RECOVERY_SUMMARY.md"
    ]
    for d in new_docs:
        assert os.path.exists(d), f"Expected doc missing: {d}"
        additional_files.append((d, d.replace("\\", "/")))
        
    # 4. Reproduction scripts
    new_scripts = [
        "scripts/run_data_leakage_audit.py",
        "scripts/generate_bibliography_package.py"
    ]
    for s in new_scripts:
        assert os.path.exists(s), f"Expected script missing: {s}"
        additional_files.append((s, s.replace("\\", "/")))
        
    print(f"Total additional files to add: {len(additional_files)}")
    
    # Create the updated archive
    print(f"Writing updated archive: {out_zip_path} ...")
    with zipfile.ZipFile(base_zip_path, "r") as in_z, zipfile.ZipFile(out_zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as out_z:
        # Copy baseline entries bit-for-bit
        existing_arc_names = set()
        for item in in_z.infolist():
            existing_arc_names.add(item.filename)
            data = in_z.read(item.filename)
            out_z.writestr(item, data)
        print(f"Copied {len(existing_arc_names)} baseline items.")
        
        # Add new entries
        added_count = 0
        for full_p, arc_p in additional_files:
            if arc_p in existing_arc_names:
                print(f"Warning: Overwriting existing item {arc_p}")
            with open(full_p, "rb") as fp:
                data = fp.read()
            out_z.writestr(arc_p, data)
            added_count += 1
            
        print(f"Added {added_count} new items to updated ZIP.")
        
    # Test integrity of the generated ZIP
    print("Testing ZIP CRC-32 integrity...")
    with zipfile.ZipFile(out_zip_path, "r") as z:
        bad_file = z.testzip()
        if bad_file is not None:
            raise RuntimeError(f"Corrupt file in updated ZIP: {bad_file}")
        total_members = len(z.namelist())
        print(f"ZIP Integrity Check PASSED! Total members: {total_members}")
        
    # Compute SHA-256
    out_sha = sha256_of_file(out_zip_path)
    out_size = os.path.getsize(out_zip_path)
    print(f"Updated Archive Size: {out_size} bytes")
    print(f"Updated Archive SHA-256: {out_sha}")
    
    with open(out_sha_path, "w", encoding="utf-8") as f:
        f.write(f"{out_sha}  RW_GUARD_FINAL_FACULTY_SUBMISSION_WITH_LEAKAGE_AUDIT.zip\n")
    print(f"Saved SHA-256 hash file: {out_sha_path}")
    
    # Verify bit-identity of critical baseline files inside new ZIP
    print("\nVerifying critical payload integrity inside updated archive...")
    expected_critical_hashes = {
        "checkpoints/rwguard_final_7scheme.pt": "37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573",
        "checkpoints/adv_defended_eps1.pt": "27954fd43360830d76fa107036567e9486844fa85d6a058c84d438b2e6caefed",
        "manuscript/corrected_final_manuscript.docx": "3c65624ee9389770f7808cc3b8e5cc73236adff7cab7cd631ea6bafb9b98d6ec",
        "manuscript/corrected_final_manuscript.pdf": "240017de1a4167975353b7127a4420126dfee0a3b73b83b5ee12aad27d842403"
    }
    
    with zipfile.ZipFile(out_zip_path, "r") as z:
        for arc_name, exp_hash in expected_critical_hashes.items():
            content = z.read(arc_name)
            calc_hash = sha256_of_bytes(content)
            assert calc_hash == exp_hash, f"Hash mismatch for {arc_name}: expected {exp_hash}, got {calc_hash}"
            print(f"  [PASS] {arc_name} (Size: {len(content)} bytes, SHA-256: {calc_hash})")
            
    print("\nAll critical payload files verified 100% bit-identical!")

if __name__ == "__main__":
    main()
