# Data Leakage & Split Integrity Audit Package

This directory contains the complete, reproducible audit artifacts verifying source-level independence, zero exact duplicate leakage, zero near-duplicate contamination, deterministic splitting, preprocessing provenance, BatchNorm isolation, and model-selection integrity for the RW-Guard project.

## Inventory of Artifacts
1. `01_dataset_inventory.csv`: Complete metadata inventory of 7,200 source images across MS-COCO, PACS, and TrustMark.
2. `02_source_hashes.csv`: Cryptographic SHA-256 hashes of all source images.
3. `03_perceptual_hashes.csv`: 64-bit DCT pHash and difference dHash values for all images.
4. `04_exact_duplicate_pairs.csv`: Exact duplicate pair search results (0 collisions found).
5. `05_near_duplicate_candidates.csv`: Candidates from 6.75M cross-split pairwise comparisons (Hamming dist <= 10).
6. `06_near_duplicate_review.csv`: SSIM secondary similarity verification and classification of candidate pairs.
7. `06_near_duplicate_summary.json`: Statistical summary of perceptual hash comparisons and threshold sensitivity.
8. `07_split_integrity_report.json`: Mathematical split verification, overlap checks, and reconciliation of split counts.
9. `08_preprocessing_provenance.csv`: Audit of 8 data loading, transformation, and normalization pipeline stages.
10. `09_model_selection_provenance.json`: Checkpoint selection log across 15 epochs and threshold calibration record.
11. `10_test_access_evidence.md`: Reconstructed evidence confirming zero test-set access during training and selection.
12. `11_checkpoint_provenance.json`: Primary checkpoint cryptographic and architectural traceability.
13. `12_data_leakage_audit_report.md`: Master comprehensive audit narrative and verdict register.
14. `13_audit_reproduction.log`: Console execution trace of `scripts/run_data_leakage_audit.py`.
15. `14_audit_file_hashes.csv`: SHA-256 hashes of all audit artifacts.
16. `contact_sheets/`: Visual side-by-side comparison images for candidate pairs.
