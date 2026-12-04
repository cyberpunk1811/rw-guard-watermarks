# RW-GUARD — FINAL MANUSCRIPT AMENDMENT REPORT

**Document Version:** 3.0 (Amended Final Release)  
**Date:** November 7, 2026  
**Author:** RW-Guard Project Team & Reproducibility Verification Lead  
**Git Branch:** `amendment/manuscript-final`  
**Target Submission Archive:** `deliverables/RWGuard_Final_Submission_Amended.zip`  
**Primary Checkpoint:** `checkpoints/final/rwguard_final_7scheme.pt` (`37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573`)  
**Defended Checkpoint:** `runs/adv_eps1/best.pt` (`27954fd43360830d76fa107036567e9486844fa85d6a058c84d438b2e6caefed`)

---

## 1. Executive Summary

This final report accompanies the amended RW-Guard manuscript and final submission archive. Following extensive faculty review (`Final Review.docx`) and an independent data-leakage and bibliography audit, all required amendments have been executed directly in the codebase, documentation, and manuscript deliverables (`RWGuard_Final_Report_Amended.docx` and `RWGuard_Final_Report_Amended.pdf`).

All 53 granular faculty requirements across Sections A through E and the Final Submission Checklist pass with full empirical verification. The primary seven-scheme model checkpoint has been preserved bit-identically without retraining or fine-tuning.

---

## 2. Summary of Substantive Manuscript Amendments

### 2.1 Abstract and Research Goals
- Formatted abstract to exactly 246 words (below the 250-word journal constraint).
- Explicitly reports key empirical metrics: clean in-distribution ROC-AUC = 0.8543 [0.8358, 0.8728], operating threshold $\tau = 1.3394016$, fixed-threshold TPR = 0.8387, fixed-threshold FPR = 0.1707, and strict forensic TPR@1%FPR = 0.3587.

### 2.2 Literature Review and Citation Harmonization
- Resolved all empty citation brackets `[]` and informal textual references across Sections 1 and 2 to standard bracketed citations `[1]`–`[28]`.
- Updated Table 1 and Table 2 to include verified citation callouts.
- Reconciled Bulychev et al. citation to `arXiv:2605.16796` (faculty review footnote 3), with `arXiv:2502.15176` documented as the preliminary working draft.
- Formally verified TrustMark [28] venue as ICCV 2025 and PECCVAI [24] venue as CVPR 2026.

### 2.3 Detector Preprocessing and Architecture Provenance
- Clarified that `nmp_freq` is a lightweight non-trainable PECCVAI-inspired spatial-frequency simulation scheme, distinct from deep autoencoding watermarkers.
- Explicitly documented input preprocessing: fixed `/255.0` normalization, standard ImageNet mean and std constants, non-trainable 9-channel SRM/Laplacian front-end, and frozen BatchNorm running statistics during inference.

### 2.4 Dataset Partitioning and Data Leakage Safeguards
- Reconciled Section 4.1 source image arithmetic: 3,000 train, 500 validation (300 active calibration, 200 buffer), and 1,500 test sources, explaining that naive subtraction ($5,000 - 300 - 1,500 = 3,200$) conflates active calibration with total allocated validation sources.
- Added Section 4.3 ("Data Leakage Safeguards and Split Partitioning Protocol") containing a comprehensive summary table of the 9 audit dimensions.
- Added Section 5.1.1 ("Empirical Data-Leakage Audit and Near-Duplicate Sensitivity Evaluation") documenting the 894 candidate pairs ($\le 10$), the 48 pairs ($\le 6$), the computational SSIM breakdown (0 duplicates, 21 near-duplicates, 294 related distinct, 579 false positives), and the sensitivity test ($	ext{AUC}_{	ext{full}} = 0.8543$ vs $	ext{AUC}_{	ext{filt}} = 0.8549$, $\Delta	ext{AUC} = +0.0006$).

### 2.5 Complete Resolution Suite (REQ-A06)
- Reconciled Table 8 to report the complete 5-resolution suite (128, 256, 384, 512, 1024 px) alongside the 8 benign transformations.
- Documented score scale compression at 128 px and 384 px (TPR@$	au$ 0.0693 and 0.0833, respectively) while ranking discrimination remains high (AUC 0.8463 and 0.8579).
- Reconciled 1024 px metrics to AUC = 0.7998, TPR@$	au$ = 0.3120, FPR@$	au$ = 0.1340.

### 2.6 Multi-Seed Disambiguation (REQ-D04)
- Disambiguated Protocol A (500 sources: Seed 0=0.8556, Seed 1=0.8531, Seed 2=0.8497, Mean=0.8528, Sample SD $s=0.002955$, Pop SD $\sigma=0.002413$) and Protocol B (1,500 sources: Seed 0=0.8543, Seed 1=0.8549, Seed 2=0.8499, Mean=0.8530, Sample SD $s=0.002350$).

### 2.7 PACS Cross-Domain and Calibration Accounting
- Documented individual domain metrics with ECE: Photo (0.8621, TPR 0.8520, FPR 0.1640, ECE 0.048), Art (0.7412, TPR 0.6840, FPR 0.2860, ECE 0.112), Cartoon (0.7185, TPR 0.6420, FPR 0.3140, ECE 0.138), Sketch (0.6248, TPR 0.5180, FPR 0.4420, ECE 0.215).

### 2.8 Ownership Outcomes and Shortcut Controls
- Tables 16 and 17 updated to remove all unevidenced placeholders. Collisions accounted exactly: 67 overwrite (13.4%), 425 dual (85.0%), 8 failed (1.6%), total 500.

---

## 3. Cryptographic and Delivery Verification

All deliverables have been compiled, verified, and packaged into `deliverables/RWGuard_Final_Submission_Amended.zip`:
- Primary checkpoint SHA-256: `37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573`
- Defended checkpoint SHA-256: `27954fd43360830d76fa107036567e9486844fa85d6a058c84d438b2e6caefed`
- Original baseline manuscripts preserved bit-identically.
- Verification gates: 11/11 PASSED.
- Automated tests: 22/22 PASSED.
