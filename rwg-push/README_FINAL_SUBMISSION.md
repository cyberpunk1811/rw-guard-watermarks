# RW-GUARD — FINAL SUBMISSION PACKAGE

**Project Name:** RW-Guard: Robust Detection and Forensic Analysis of Image Re-Watermarking  
**Submission Package:** `RWGuard_Final_Submission.zip`  
**Primary Manuscript:** `RWGuard_Final_Report.docx` and `RWGuard_Final_Report.pdf`  
**Primary Checkpoint:** `checkpoints/final/rwguard_final_7scheme.pt` (SHA-256: `37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573`)  
**Defended Checkpoint:** `runs/adv_eps1/best.pt` (SHA-256: `27954fd43360830d76fa107036567e9486844fa85d6a058c84d438b2e6caefed`)

---

## 1. Directory Structure

```
RWGuard_Final_Submission/
├── RWGuard_Final_Report.docx       # Definitive academic manuscript
├── RWGuard_Final_Report.pdf        # Definitive PDF export (Word COM 16.0)
├── README_FINAL_SUBMISSION.md      # This document
├── FINAL_EXECUTION_SUMMARY.md      # Comprehensive execution and audit summary
├── checkpoints/
│   ├── rwguard_final_7scheme.pt    # Frozen primary seven-scheme checkpoint
│   ├── adv_defended_eps1.pt        # Adversarially defended checkpoint
│   └── CHECKPOINT_SHA256_MANIFEST.txt
├── configs/
│   └── final_model_config.json     # Primary ForensicNet hyperparameters
├── figures/
│   ├── Figure_1.png to Figure_7.png # High-resolution figures at 400 DPI
│   └── Figure_ROC.png              # 400 DPI In-Distribution ROC Curve
├── references/
│   ├── RWGuard_References.bib      # Canonical BibTeX (28 verified references)
│   ├── citation_mapping.csv        # Complete reference callout and DOI mapping
│   └── REFERENCE_FINALIZATION_REPORT.md
├── audit/
│   ├── final/                      # Definitive reconciliation deliverables
│   │   ├── FINAL_ACCEPTANCE_MATRIX.csv
│   │   ├── FINAL_VERIFICATION_REPORT.md
│   │   ├── numerical_reconciliation.csv
│   │   ├── numerical_reconciliation_report.md
│   │   ├── leakage_reconciliation.csv
│   │   └── leakage_reconciliation_report.md
│   └── data_leakage/               # Complete 15-file leakage audit + contact sheets
├── results/                        # Machine-readable evaluation outputs
│   ├── final_primary/              # Predictions and metrics for primary model
│   ├── shortcut_controls/          # Logistic regression, RF, and noise baselines
│   ├── neural_generalization/      # StegaStamp and TrustMark evaluation
│   ├── attack_outcomes/            # 500-attack outcome stratification
│   └── statistics/                 # Consolidated statistical tables and analysis
└── scripts/                        # Reproducibility and verification scripts
```

---

## 2. Environment Setup and Reproduction Instructions

### Prerequisites:
- Python 3.10+ (tested on Python 3.13)
- PyTorch >= 2.0.0
- scikit-learn, numpy, scipy, Pillow, python-docx, matplotlib

### Verification Commands:
1. **Run Master review Verification Gates:**
   ```bash
   python scripts/verify_review_submission.py
   ```
   *Expected outcome: 11/11 Gates Passed.*

2. **Run Automated Regression Tests:**
   ```bash
   pytest tests/
   ```
   *Expected outcome: 22 passed.*

3. **Verify Checkpoint Cryptographic Integrity:**
   ```bash
   certutil -hashfile checkpoints/rwguard_final_7scheme.pt SHA256
   # Must equal: 37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573
   ```

---

## 3. Core Experimental Results Summary

- **In-Distribution Test ROC-AUC:** **0.8543** [95% CI: 0.8408, 0.8674] (1,500 sources, 3,000 samples).
- **ROC-Derived Test TPR @ 1% FPR:** **7.87%** [95% CI: 5.00%, 10.60%] (at empirical threshold 1.6040).
- **Fixed-Validation-Threshold TPR:** **18.67%** [95% CI: 16.80%, 20.67%] (at fixed threshold tau=1.3394016).
- **Fixed-Validation-Threshold FPR:** **3.33%** [95% CI: 2.47%, 4.33%] (at fixed threshold tau=1.3394016).
- **Resolution Stability:** 128 px (AUC 0.8463), 256 px (AUC 0.8543), 384 px (AUC 0.8579), 512 px (AUC 0.8501), 1024 px (AUC 0.7998).
- **PACS Cross-Domain Generalization:** Photo (AUC 0.8192), Art (AUC 0.8616), Cartoon (AUC 0.8677), Sketch (AUC 0.8247).
- **Ownership Forgery Collisions:** 85.0% dual message survival (425/500), 13.4% successful overwrite (67/500), 1.6% failed embedding (8/500).
- **Data Leakage Safeguards:** 0 exact duplicates across 6.75M pairs; 21 near-duplicates; sensitivity shift is negligible (+0.0006 AUC).
