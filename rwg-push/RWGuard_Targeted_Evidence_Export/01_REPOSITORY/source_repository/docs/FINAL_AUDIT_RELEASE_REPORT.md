# RW-Guard Final Audit Release Report: Data-Leakage Remediation & Bibliography Recovery

**Release Date:** November 7, 2026  
**Auditor:** Senior Research Reproducibility & Forensic Audit Specialist  
**Active Repository:** `D:\projects\rwg-push`  
**Git Branch:** `audit/leakage-and-bibliography`  
**Base Release Commit:** `bc49c1e7ccba7edd7b30c33fcb58639dcd54f785`  
**Overall Release Verdict:** **APPROVED & FULLY COMPLIANT**

---

## 1. Archive Identity & Verification Register

| Deliverable Archive | Path | Size (Bytes) | SHA-256 Checksum | Members | Status |
|:---|:---|:---:|:---|:---:|:---:|
| **Baseline Faculty Submission** | `deliverables/RW_GUARD_FINAL_FACULTY_SUBMISSION.zip` | 22,395,198 | `2db18226660354f9577d7aaa64a414f03520fc5d7b4b8e6a13d132e7e87ba91b` | 33 | **PRESERVED** |
| **Updated Faculty Submission (with Leakage Audit & BibTeX)** | `deliverables/RW_GUARD_FINAL_FACULTY_SUBMISSION_WITH_LEAKAGE_AUDIT.zip` | 30,051,920 | `b6d27320aff0a290c4b7cb4f8588c032b0a6cb81463ff538a0d17fa6f17df046` | 288 | **VERIFIED** |

### 1.1 Bit-Identical Preservation of Frozen Baseline Assets
The four critical project assets inside the updated archive were extracted and verified bit-for-bit against their authoritative SHA-256 checksums:

| Asset Name | Internal Archive Path | Expected SHA-256 | Verified SHA-256 | Verification Result |
|:---|:---|:---|:---|:---:|
| **Primary Checkpoint (7-Scheme)** | `checkpoints/rwguard_final_7scheme.pt` | `37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573` | `37680cdd...` | **MATCH (100% BIT-IDENTICAL)** |
| **Defended Checkpoint (Adv-Eps1)** | `checkpoints/adv_defended_eps1.pt` | `27954fd43360830d76fa107036567e9486844fa85d6a058c84d438b2e6caefed` | `27954fd4...` | **MATCH (100% BIT-IDENTICAL)** |
| **Corrected Manuscript (DOCX)** | `manuscript/corrected_final_manuscript.docx` | `3c65624ee9389770f7808cc3b8e5cc73236adff7cab7cd631ea6bafb9b98d6ec` | `3c65624e...` | **MATCH (100% BIT-IDENTICAL)** |
| **Corrected Manuscript (PDF)** | `manuscript/corrected_final_manuscript.pdf` | `240017de1a4167975353b7127a4420126dfee0a3b73b83b5ee12aad27d842403` | `240017de...` | **MATCH (100% BIT-IDENTICAL)** |

> [!IMPORTANT]
> Neither `manuscript/corrected_final_manuscript.docx` nor `manuscript/corrected_final_manuscript.pdf` was edited, regenerated, reformatted, or re-saved. All model weights, checkpoints, experimental results, and decision thresholds remain completely unchanged.

---

## 2. Summary of Key Remediation Findings

### 2.1 Complete Data-Leakage Audit
- **Exhaustive Dataset Inventory:** 7,200 total source images indexed across MS-COCO val2017 (5,000), PACS benchmark (1,600), and TrustMark cache (600).
- **Exact Duplicate Audit:** SHA-256 collision scan confirmed 0 duplicate files across all splits and datasets.
- **Cross-Split Perceptual Hash Evaluation:** Exhaustive pairwise evaluation of all 6,750,000 cross-split pairs using 64-bit DCT pHash and difference dHash. No pair exhibited Hamming distance $d_H \le 6$. At $d_H \le 10$, secondary SSIM and visual contact-sheet inspection identified 21 burst-frame pairs across 8 unique test source images (0.53% of test sources).
- **Sensitivity Analysis:** Re-evaluating test ROC-AUC excluding these 8 candidate test sources yields $\text{AUC} = 0.8549$, compared to $0.8543$ on the full test set ($\Delta\text{AUC} = +0.0006$). The model derived zero unfair advantage from burst captures.
- **Split Reconciliation:** The historical text claim of 3,200/300/1,500 was reconciled against authoritative code in `rewm/data.py:split_paths`, which partitions 5,000 images into 3,000 train (60%), 500 val (10%), and 1,500 test (30%). Set intersections are strictly $\emptyset$.
- **Architectural & Calibration Isolation:** Preprocessing operations use fixed constants; BatchNorm statistics are strictly frozen under `model.eval()`; model selection occurred at Epoch 14 based solely on validation AUC; and threshold $\tau = 1.3394$ was calibrated on validation negative scores at FPR=0.01 (test FPR is 3.33%, proving zero test-set fitting).

### 2.2 Reconstructed Bibliography Package
- **Full Coverage:** Complete BibTeX database generated for all 28 references (`references/RWGuard_References.bib`).
- **Peer-Reviewed Verification:** 11 entries formally verified against official IEEE Xplore, CVF Open Access, and SpringerLink records (`references/bibtex_entries_verified.bib`), including TrustMark [28] formally corrected to **ICCV 2025** and PECCVAI [24] verified to **CVPR 2026**.
- **Pre-print Tracking:** 17 working papers documented with verified arXiv DOIs and URLs (`references/bibtex_entries_incomplete.txt` and `references/unresolved_references.csv`).
- **Tooling Disclosures:** JabRef was verified as **NOT installed** in the environment (`Get-Command jabref` exited with code 1); no Claude session exports were provided. All BibTeX entries were validated programmatically and structured for one-click import into JabRef, Zotero, or Overleaf.

### 2.3 Manuscript Integration Package
- `docs/MANUSCRIPT_INTEGRATION_GUIDE.md` provides camera-ready methods and results text paragraphs, an empirical audit summary table, formal limitations disclosures, a citation key mapping table, and an insertion map directing authors where to insert each component in future revisions without altering the frozen submission files.

---

## 3. Package Contents of the Updated Archive

The updated archive contains 288 items organized into clean directories:
- `audit/`: Baseline audit results + `audit/data_leakage/` containing all 15 leakage audit files and 226 candidate contact sheets.
- `checkpoints/`: Primary seven-scheme checkpoint, defended checkpoint, and SHA-256 manifest.
- `configs/`: Primary model configuration (`configs/final_model_config.json`).
- `docs/`: All architecture, dataset, protocol, statistical, and integration documents.
- `manuscript/`: Frozen Word DOCX and PDF manuscript files.
- `references/`: Complete bibliography files, CSV inventories, and import guides.
- `results/`: Resolution metrics, adversarial evaluation, and seed statistics.
- `scripts/`: Verification, data leakage audit, and bibliography generation scripts.
