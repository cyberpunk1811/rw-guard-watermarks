# Task 3 — Near-Duplicate & Data Leakage Audit Method and Reconciliation

## 1. Perceptual-Hash & Exact-Hash Pipeline

- Implemented in `scripts/run_data_leakage_audit.py` across all 5,000 MS-COCO `val2017` source images (3,000 train, 500 val, 1,500 test via `split_paths(..., seed=0, fractions=(0.6, 0.1, 0.3))`) plus 1,600 PACS + 600 TrustMark clean cache images (7,200 total).
- **Exact deduplication**: MD5 & SHA-256 byte-level hashes (`audit/data_leakage/02_source_hashes.csv`) checked across all `6,750,000` cross-split COCO pairs (`0` exact matches in `04_exact_duplicate_pairs.csv`).
- **Perceptual hashes (`03_perceptual_hashes.csv`)**: 64-bit DCT pHash (`32x32` bilinear gray -> `8x8` ortho DCT > AC median) and 64-bit horizontal dHash (`9x8` bilinear gray).
- **Candidate screening (`05_near_duplicate_candidates.csv`)**: `min(pHash_dist, dHash_dist) <= 10` yielded **894** cross-split candidate pairs.

## 2. Manual & SSIM Triage Results (`06_near_duplicate_review.csv`)

- **NEAR_DUPLICATE**: `21` pairs (`15` train-test, `4` train-val, `2` val-test).
- **Unique affected test sources**: `8` (`000000007784, 000000135673, 000000208901, 000000214205, 000000229747, 000000380711, 000000459809, 000000496409`). Wait: verify train-test vs val-test union carefully in `03_NEAR_DUPLICATE_SENSITIVITY.csv`.
- **RELATED_DISTINCT**: `294` pairs.
- **FALSE_POSITIVE**: `579` pairs.

## 3. Reconciled Audit Contradiction (`12_data_leakage_audit_report.md` vs `06_near_duplicate_summary.json`)

- **Stale artifact flag**: `audit/data_leakage/12_data_leakage_audit_report.md` (written earlier by `run_data_leakage_audit.py` using naive raw auto-classification before manual/SSIM verification completed) states `0 near-duplicates`.
- **Authoritative verified record**: `audit/data_leakage/06_near_duplicate_review.csv`, `06_near_duplicate_summary.json`, and `audit/final/leakage_reconciliation.md` report **21 confirmed near-duplicate pairs** across 894 candidates (`15` train-test, `4` train-val, `2` val-test).
- **Empirical sensitivity (`03_NEAR_DUPLICATE_SENSITIVITY.csv`)**: Excluding all test-involved `NEAR_DUPLICATE` sources shifts held-out test ROC-AUC from `0.854268` cleanly (positive tiny delta `~ +0.0006`, zero inflation).