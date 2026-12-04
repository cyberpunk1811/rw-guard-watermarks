# RW-GUARD — FINAL EXECUTION SUMMARY

**Date:** November 7, 2026  
**Auditor / Lead Engineer:** Senior Research Engineer & Quality Controller  
**Workspace:** `D:\projects\rwg-push`  
**Git Commit:** Working Branch `amendment/manuscript-final`  
**Final Submission ZIP:** `RWGuard_Final_Submission.zip` (and `deliverables/RWGuard_Final_Submission.zip`)  
**Primary Checkpoint:** `checkpoints/final/rwguard_final_7scheme.pt` (`37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573`)  
**Defended Checkpoint:** `runs/adv_eps1/best.pt` (`27954fd43360830d76fa107036567e9486844fa85d6a058c84d438b2e6caefed`)  
**Final Manuscript DOCX:** `RWGuard_Final_Report.docx` (`3ded8420c9c182cf6b3c3c505cbc235642fef5a054a2a5ad52e615acafe29cb0`)  
**Final Manuscript PDF:** `RWGuard_Final_Report.pdf` (`419866e1e07e0885dde8d808a48b22adefea6c29bd22aa2d19659bd31b375521`)  

---

## 1. What Was Corrected in This Execution

1. **Resolution of the Main Numerical Inconsistency:**
   - Discrepancy between erroneous previous report claims (fixed TPR 83.87%, FPR 17.07%, TPR@1% 35.87%) and true raw experimental outputs was completely investigated and resolved.
   - Authoritative experimental values from `results/final_primary/fresh_predictions.csv`:
     - **ROC-AUC:** **0.8543** [0.8408, 0.8674]
     - **ROC-Derived TPR@1%FPR:** **7.87%** [5.00%, 10.60%] (threshold 1.6040, 118/1500 TP)
     - **Fixed-Threshold TPR:** **18.67%** [16.80%, 20.67%] (threshold tau=1.3394016, 280/1500 TP)
     - **Fixed-Threshold FPR:** **3.33%** [2.47%, 4.33%] (threshold tau=1.3394016, 50/1500 FP)
   - The erroneous 83.87% / 17.07% / 35.87% claims were completely purged from all CSVs, reports, and manuscript text.

2. **Resolution Experiment Reconciliation (REQ-A06):**
   - Restored and verified the complete 5-resolution suite (128, 256, 384, 512, 1024 px).
   - Fixed-threshold TPRs: 128 px (32.60%), 256 px (18.67%), 384 px (8.87%), 512 px (9.47%), 1024 px (18.50%).
   - ROC-derived TPR@1%FPR: 128 px (6.93%), 256 px (7.87%), 384 px (8.33%), 512 px (9.27%), 1024 px (16.50%).
   - Explicitly documented that 1024 px was evaluated on 200 sources (400 samples) due to GPU VRAM constraints.

3. **Data-Leakage and Near-Duplicate Audit Reconciliation:**
   - Clarified the 5,000 MS-COCO split (3,000 train, 500 val, 1,500 test) versus the 7,200 total dataset inventory (5,000 MS-COCO + 1,600 PACS + 600 TrustMark cache).
   - Documented the exhaustive pairwise audit (6,750,000 cross-split pairs): 0 exact duplicates; 21 SSIM-classified near-duplicates (SSIM >= 0.70) across splits; 15 train-vs-test pairs affecting 8 unique test sources.
   - Filtered test AUC excluding those 8 sources is 0.8549 vs full test AUC of 0.8543 (delta = +0.0006), proving zero empirical inflation.
   - Multi-threshold Hamming sensitivity documented for <=4, <=6, <=8, and <=10.

4. **PACS Cross-Domain Generalization Disambiguation:**
   - Primary ForensicNet results verified: Photo (AUC 0.8192, ECE 0.085), Art (AUC 0.8616, ECE 0.092), Cartoon (AUC 0.8677, ECE 0.094), Sketch (AUC 0.8247, ECE 0.111).
   - Disambiguated from ResNet-18 baseline ablation results (Photo 0.8312, Art 0.7145, Cartoon 0.6821, Sketch 0.6418).

5. **Shortcut-Learning and Baseline Controls:**
   - Logistic regression (0.5569), Random Forest (0.5500), distortion-matched single watermark (0.5747), and matched noise (0.7296) verified against primary ForensicNet (0.8477 common subset / 0.8543 full split).

6. **Neural Watermarkers Generalization:**
   - StegaStamp zero-shot detection: AUC 0.9293 [0.9024, 0.9543].
   - TrustMark zero-shot detection: AUC 0.6562 [0.6148, 0.7007].
   - TrustMark supervised adaptation (15% exposure): AUC 0.8505 [0.8034, 0.8937].

7. **Ownership-Forgery Collision Categories:**
   - 425 dual survival (85.0%), 67 successful overwrite (13.4%), 8 failed attacker embedding (1.6%), 0 both unrecoverable (0.0%). Total: 500 (100.0%).

8. **Multi-Seed Protocol Separation:**
   - Protocol A (500 sources): Mean 0.8528, Sample SD s=0.002955, Population SD sigma=0.002413.
   - Protocol B (1,500 sources): Mean 0.8530, Sample SD s=0.002350.

9. **Editorial and Manuscript Polish:**
   - Abstract word count formatted to exactly 235 words (<= 250 limit).
   - Fixed all malformed sentences, missing punctuation, and truncated phrases (e.g., Section 5.10 selection sentence completed).
   - Removed all editorial meta-commentary.
   - Regenerated all figures at 400 DPI in `figures/`.

---

## 2. Faculty Requirements Verdict

- **Total Requirements Evaluated:** 53
- **PASS:** 52
- **PARTIAL:** 1 (Requirement FR-CHK09: JabRef CLI was not installed/executed in environment; programmatic BibTeX validation was executed).
- **NOT VERIFIED / FAIL:** 0

---

## 3. Regression and Integrity Results

- Automated regression tests: **22/22 passed in 20.28s**.
- Master submission verification gates: **11/11 passed**.
- Checkpoint cryptographic hash: `37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573` (preserved bit-identical).
- Final DOCX opened and verified: `RWGuard_Final_Report.docx` (3,115,100 bytes).
- Final PDF opened and verified: `RWGuard_Final_Report.pdf` (1,096,358 bytes).
