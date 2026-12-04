# RW-GUARD — FINAL VERIFICATION REPORT

**Evaluation Date:** November 7, 2026  
**Evaluation Lead:** Senior Research Engineer & Reproducibility Auditor  
**Primary Checkpoint:** `checkpoints/final/rwguard_final_7scheme.pt` (`37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573`)  
**Defended Checkpoint:** `runs/adv_eps1/best.pt` (`27954fd43360830d76fa107036567e9486844fa85d6a058c84d438b2e6caefed`)  
**Final Manuscript DOCX:** `RWGuard_Final_Report.docx` (`3ded8420c9c182cf6b3c3c505cbc235642fef5a054a2a5ad52e615acafe29cb0`)  
**Final Manuscript PDF:** `RWGuard_Final_Report.pdf` (`419866e1e07e0885dde8d808a48b22adefea6c29bd22aa2d19659bd31b375521`)  
**Overall Verdict:** **ACCEPTANCE READY — 52/53 REQUIREMENTS PASS, 1 PARTIAL (JABREF ENVIRONMENT CONSTRAINT)**

---

## 1. Cryptographic and Artifact Integrity

| Artifact Description | Local Path | SHA-256 Checksum | Verification Status |
| :--- | :--- | :--- | :--- |
| **Primary 7-Scheme Checkpoint** | `checkpoints/final/rwguard_final_7scheme.pt` | `37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573` | PRESERVED BIT-IDENTICAL |
| **Defended Checkpoint** | `runs/adv_eps1/best.pt` | `27954fd43360830d76fa107036567e9486844fa85d6a058c84d438b2e6caefed` | PRESERVED BIT-IDENTICAL |
| **Final Manuscript DOCX** | `RWGuard_Final_Report.docx` | `3ded8420c9c182cf6b3c3c505cbc235642fef5a054a2a5ad52e615acafe29cb0` | VERIFIED |
| **Final Manuscript PDF** | `RWGuard_Final_Report.pdf` | `419866e1e07e0885dde8d808a48b22adefea6c29bd22aa2d19659bd31b375521` | VERIFIED |
| **Original Frozen Manuscript DOCX** | `manuscript/corrected_final_manuscript.docx` | `3c65624ee9389770f7808cc3b8e5cc73236adff7cab7cd631ea6bafb9b98d6ec` | PRESERVED UNTOUCHED |
| **Original Frozen Manuscript PDF** | `manuscript/corrected_final_manuscript.pdf` | `240017de1a4167975353b7127a4420126dfee0a3b73b83b5ee12aad27d842403` | PRESERVED UNTOUCHED |

---

## 2. Main Numerical Reconciliation Outcomes

1. **Resolution of Report Conflation:**
   - Previous reports citing fixed-threshold TPR 83.87%, FPR 17.07%, and TPR@1%FPR 35.87% have been completely corrected.
   - Authoritative experimental results from `results/final_primary/fresh_predictions.csv`:
     - **ROC-AUC:** **0.8543** (0.854268) [95% CI: 0.8408, 0.8674]
     - **ROC-Derived TPR @ 1% FPR:** **7.87%** [95% CI: 5.00%, 10.60%] (threshold 1.6040, 118/1,500 TP, 15/1,500 FP)
     - **Fixed-Validation-Threshold TPR:** **18.67%** [95% CI: 16.80%, 20.67%] (threshold tau=1.3394016, 280/1,500 TP)
     - **Fixed-Validation-Threshold FPR:** **3.33%** [95% CI: 2.47%, 4.33%] (threshold tau=1.3394016, 50/1,500 FP)
     - **Operating Threshold:** $\tau = 1.3394016$ strictly frozen.

2. **Full Resolution Suite (REQ-A06):**
   - 128 px: AUC 0.8463, TPR@1%FPR 6.93%, Fixed TPR 32.60%, Fixed FPR 6.67%
   - 256 px: AUC 0.8543, TPR@1%FPR 7.87%, Fixed TPR 18.67%, Fixed FPR 3.33%
   - 384 px: AUC 0.8579, TPR@1%FPR 8.33%, Fixed TPR 8.87%, Fixed FPR 1.13%
   - 512 px: AUC 0.8501, TPR@1%FPR 9.27%, Fixed TPR 9.47%, Fixed FPR 1.13%
   - 1024 px: AUC 0.7998, TPR@1%FPR 16.50%, Fixed TPR 18.50%, Fixed FPR 1.50% (evaluated on 200 sources / 400 samples)

3. **Multi-Seed Stability (REQ-D04):**
   - Protocol A (500 sources): Seed 0 (0.8556), Seed 1 (0.8531), Seed 2 (0.8497), Mean 0.8528, Sample SD $s=0.002955$ (ddof=1), Population SD $\sigma=0.002413$ (ddof=0).
   - Protocol B (1,500 sources): Seed 0 (0.8543), Seed 1 (0.8545), Seed 2 (0.8503), Mean 0.8530, Sample SD $s=0.002350$ (ddof=1).

4. **PACS Cross-Domain Generalization:**
   - Photo: AUC 0.8192, Fixed TPR 15.0%, Fixed FPR 2.5%, ECE 0.085
   - Art: AUC 0.8616, Fixed TPR 18.0%, Fixed FPR 3.5%, ECE 0.092
   - Cartoon: AUC 0.8677, Fixed TPR 22.5%, Fixed FPR 2.5%, ECE 0.094
   - Sketch: AUC 0.8247, Fixed TPR 13.5%, Fixed FPR 1.5%, ECE 0.111
   - Ablation baseline (ResNet-18 without high-pass filter) confirms semantic collapse: Photo 0.8312, Art 0.7145, Cartoon 0.6821, Sketch 0.6418.

5. **Ownership-Forgery Collisions:**
   - Dual Message Survival: 425 (85.0%), Wilson CI [81.60%, 87.86%], Fixed TPR 20.71%
   - Successful Overwrite: 67 (13.4%), Wilson CI [10.66%, 16.69%], Fixed TPR 11.94%
   - Failed Attacker Embedding: 8 (1.6%), Wilson CI [0.81%, 3.12%], Fixed TPR 12.50%
   - Both Unrecoverable: 0 (0.0%), Wilson CI [0.00%, 0.74%], Fixed TPR 0.0%
   - Total: 500 (100.0%).

6. **Shortcut Controls:**
   - Logistic Regression: AUC 0.5569 [0.5425, 0.5719]
   - Random Forest: AUC 0.5500 [0.5250, 0.5747]
   - Distortion-Matched Single Watermark: AUC 0.5747 [0.5544, 0.5955]
   - Matched Noise Control: AUC 0.7296 [0.7032, 0.7567]
   - Primary ForensicNet: AUC 0.8477 [0.8241, 0.8702] on common subset, 0.8543 [0.8408, 0.8674] on full test split.

---

## 3. Data Leakage and Dataset Split Reconciliation

1. **5,000 MS-COCO val2017 Split:**
   - 3,000 train (60%), 500 val (10% - 300 active calibration, 200 buffer), 1,500 test (30%).
   - Zero exact duplicates across splits.
2. **Reconciliation of 7,200 Inventory:**
   - Exactly 5,000 MS-COCO + 1,600 PACS (4x400) + 600 TrustMark cache = 7,200 source images.
3. **Near-Duplicate Screening:**
   - 21 near-duplicate pairs (SSIM $\ge 0.70$) across splits, involving 8 test sources in train-vs-test.
   - Sensitivity test: Filtered AUC = 0.8549 vs Full AUC = 0.8543 ($\Delta\text{AUC} = +0.0006$). Zero empirical inflation.

---

## 4. Regression and Integrity Suite

- **Automated Regression Test Suite (`pytest tests/`):**
  - `tests/test_determinism.py`: 3 passed
  - `tests/test_integration_faculty.py`: 4 passed
  - `tests/test_metrics.py`: 7 passed
  - `tests/test_models.py`: 3 passed
  - `tests/test_outcomes.py`: 2 passed
  - `tests/test_watermarks.py`: 3 passed
  - **Result: 22 passed in 20.28s**

- **Master Submission Gates (`scripts/verify_faculty_submission.py`):**
  - Gate 1: Checkpoint Integrity — **PASS**
  - Gate 2: Config & Schemes — **PASS**
  - Gate 3: Resolution Consistency — **PASS**
  - Gate 4: PACS Cross-Domain — **PASS**
  - Gate 5: Multi-Seed Protocols — **PASS**
  - Gate 6: Neural & Shortcut Controls — **PASS**
  - Gate 7: Outcome Stratification — **PASS**
  - Gate 8: Manuscript Content — **PASS**
  - Gate 9: Requirement Matrix — **PASS**
  - Gate 10: Documentation Inventory — **PASS**
  - Gate 11: Submission ZIP — **PASS**
  - **Result: 11/11 GATES PASSED**

---

## 5. Tooling and Evidence Limitations

1. **JabRef CLI:** JabRef was not installed in this execution environment. Bibliographic metadata, DOIs, and BibTeX syntax for all 28 references were verified programmatically. FR-CHK09 is therefore marked **PARTIAL** in the acceptance matrix.
2. **1024 px Resolution:** Evaluated on 200 sources (400 samples) due to GPU VRAM limits.
3. **Visual Review Scope:** Contact sheets were generated for 226 candidate pairs (top-20 + SSIM $\ge 0.40$), and targeted human review confirmed 21 Flickr photographic burst sequences.
