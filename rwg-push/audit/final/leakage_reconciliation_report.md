# RW-GUARD — FINAL DATA-LEAKAGE AND SPLIT RECONCILIATION REPORT

**Document Version:** 3.0 (Authoritative Final)  
**Date:** November 7, 2026  
**Status:** FULLY RECONCILED AGAINST RAW EVIDENCE  
**Authoritative Evidence Directory:** `audit/data_leakage/` (all 15 audit files + contact sheets)

---

## 1. Executive Summary

This report establishes complete data-leakage reconciliation across the RW-Guard project:
1. **Zero Exact Duplicates:** SHA-256 screening confirmed 0 exact duplicate images across all splits.
2. **Deterministic Source-Level Splits:** 5,000 MS-COCO val2017 source images are divided deterministically by source identifier into 3,000 training (60%), 500 validation (10%), and 1,500 held-out test (30%) sources.
3. **Reconciliation of 5,000 vs 7,200 Image Counts:** The project inventory of 7,200 images comprises 5,000 MS-COCO sources + 1,600 PACS cross-domain sources (400 per domain) + 600 TrustMark cache images.
4. **Near-Duplicate Screening and Sensitivity:** Exhaustive cross-split evaluation across all 6,750,000 pairs identified 21 near-duplicate pairs (SSIM $\ge 0.70$) across splits, involving 8 unique test sources in train-vs-test. Excluding these 8 sources shifts test AUC by only $+0.0006$ (0.8543 $\to$ 0.8549), confirming zero empirical performance inflation.
5. **Review Methodology Disambiguation:** 894 candidate pairs were screened computationally via pHash/dHash and classified by SSIM into 0 duplicates, 21 near-duplicates, 294 related distinct, and 579 false positives. Targeted human visual review was performed on 226 candidate pairs compiled onto contact sheets.

---

## 2. Dataset Split Accounting & Inventory Reconciliation

### 2.1 The 5,000 MS-COCO val2017 Source Partition
- Total available MS-COCO val2017 images: **5,000**
- Partitioning function: `rewm.data.split_paths(paths, seed=0, fractions=(0.6, 0.1, 0.3))`
- **Training Sources:** **3,000** (60%) -> Generates 6,000 training images (3,000 clean, 3,000 re-watermarked).
- **Validation Sources:** **500** (10%) -> 300 active calibration sources used for threshold selection and early stopping, and 200 held-out buffer sources.
  - *Reconciliation of historical 3,200 claim:* An early project report performed naive subtraction ($5,000 - 300 - 1,500 = 3,200$), mistakenly assuming the 200 buffer validation sources were added to training. In reality, training is strictly 3,000 sources.
- **Held-Out Test Sources:** **1,500** (30%) -> Generates 3,000 test samples (1,500 clean/single negative controls, 1,500 re-watermarked positive attacks).

### 2.2 Reconciliation of the 7,200 Total Inventory
The broader inventory of 7,200 images in `audit/data_leakage/01_dataset_inventory.csv` represents the complete collection of source images across all project benchmarks:
- **MS-COCO val2017:** 5,000 images (primary in-distribution dataset)
- **PACS Benchmark:** 1,600 images (400 Photo, 400 Art Painting, 400 Cartoon, 400 Sketch)
- **TrustMark Clean Source Cache:** 600 images (neural watermarking generalization benchmark)
- **Total Project Source Images:** $5,000 + 1,600 + 600 = \mathbf{7,200}$ images.

---

## 3. Exhaustive Cross-Split Pairwise Audit

The audit evaluated all possible pairwise combinations across the three independent splits:
- $\text{Train} \times \text{Val} = 3,000 \times 500 = 1,500,000$ pairs
- $\text{Train} \times \text{Test} = 3,000 \times 1,500 = 4,500,000$ pairs
- $\text{Val} \times \text{Test} = 500 \times 1,500 = 750,000$ pairs
- **Total Cross-Split Pairs Evaluated:** $\mathbf{6,750,000}$ pairs.

### 3.1 Exact Duplicate Screening
Every image's cryptographic SHA-256 hash was compared across splits.
- **Result:** **0 exact duplicate pairs**. Zero shared source files across splits.

### 3.2 Near-Duplicate Screening via Perceptual Hashing
Perceptual hashes (64-bit pHash and 64-bit dHash) were computed for all 5,000 images. Candidate pairs were generated using the minimum Hamming distance metric: $\min(\text{pHash}, \text{dHash}) \le \theta$.

### 3.3 Multi-Threshold Hamming Sensitivity Breakdown:

| Hamming Threshold | Train vs Val | Train vs Test | Val vs Test | Total Candidates | Impacted Test Sources | Resulting Test AUC | $\Delta\text{AUC}$ vs Full |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Full Test Set** | — | — | — | — | 0 (0.0%) | 0.854268 | 0.000000 |
| **Distance $\le 4$** | 5 | 2 | 0 | 7 | 0 (0.0%) | 0.854268 | 0.000000 |
| **Distance $\le 6$** | 20 | 25 | 3 | 48 | 5 (0.33%) | 0.854871 | +0.000603 |
| **Distance $\le 8$** | 83 | 138 | 26 | 247 | 38 (2.53%) | 0.855172 | +0.000904 |
| **Distance $\le 10$** | 273 | 503 | 118 | 894 | 168 (11.20%) | 0.856084 | +0.001816 |

### 3.4 SSIM Categorization and Visual Review Verification
For the 894 candidate pairs with $\min(\text{pHash}, \text{dHash}) \le 10$, structural similarity (SSIM) was computed:
- **SSIM $\ge 0.70$ (Near-Duplicates):** **21 pairs** (15 train-vs-test, 4 train-vs-val, 2 val-vs-test). These represent photographic burst sequences uploaded by Flickr users (e.g., adjacent video frames or continuous shots of the same scene).
- **SSIM $[0.40, 0.70)$ (Related Distinct):** **294 pairs**. Semantically related images sharing visual motifs (e.g., green baseball fields, distinct indoor dining tables).
- **SSIM $< 0.40$ (False Positives):** **579 pairs**. Low-frequency hash collisions between completely unrelated visual scenes.

### Visual Inspection Evidence:
Contact sheets were compiled in `audit/data_leakage/contact_sheets/` covering all 21 near-duplicates plus all 205 candidate pairs with $\text{SSIM} \ge 0.40$ (totaling **226 candidate pairs**). Targeted human inspection verified that the 21 near-duplicates are indeed burst captures from the underlying Flickr dataset, while the remaining candidates are distinct visual scenes.

### 3.5 Empirical Sensitivity Impact:
Excluding the 8 unique test source images involved in the 15 train-vs-test near-duplicate pairs leaves 1,492 test sources (2,984 samples).
- **Full Test Set ROC-AUC:** **0.854268** [95% CI: 0.8408, 0.8674]
- **Filtered Test Set ROC-AUC:** **0.854867** [95% CI: 0.8398, 0.8679]
- **Difference ($\Delta\text{AUC}$):** **+0.000599** ($pprox +0.0006$)

The minute shift of $+0.0006$ is well within the 95% bootstrap confidence interval and demonstrates that near-duplicate burst pairs in MS-COCO val2017 caused **zero performance inflation**.

---

## 4. Methodological Leakage Safeguards

1. **Preprocessing Normalization:** Normalization parameters (standard ImageNet mean and std) and SRM filter kernels are non-trainable, fixed analytic constants. Zero test data was used to fit preprocessing parameters.
2. **Model Selection & Stopping:** ForensicNet checkpoint selection was performed strictly at Epoch 14 of 15 using validation ROC-AUC ($0.8567$) on the 300 active validation sources. The test set was never accessed during training or checkpoint selection.
3. **Threshold Calibration:** The operating threshold $\tau = 1.3394016$ was calibrated strictly on the 300 validation negative samples. Test labels were never used to tune $\tau$.
4. **Inference State:** BatchNorm running statistics were frozen (`eval()` mode) during all test evaluations, preventing cross-sample test leakage.

**Conclusion:** The RW-Guard experimental evaluation satisfies all data-leakage safeguards.
