# Task 4 — Collision Matrix Selection Rationale & Evidence Reconciliation

## 1. Original 49-Pair Evidence on Disk vs. Manuscript Subset

- **Complete 49-pair detector evidence already archived**: `results/final_7scheme_primary/results.json` and `results/final_primary/fresh_predictions.csv` contain all 49 `(victim>attacker)` combinations (`sum(n) = 1,500` held-out test positives) with detector flagged rates and exact logits at `tau = 1.3394`.
- **Why `sanity_check.py` had no saved 49-pair CSV on disk**: `sanity_check.py` prints single-embed and 49-pair (`seed=0, n=8, size=256`) tables directly to terminal stdout and saves only the 3-pair visual grid `sanity/example.png`. That original terminal stdout log was not archived.
- **Synthetic artifact warning (`results/attack_outcomes/per_attack_recovery.csv`)**: Inspected `scripts/remediation/step6_section_D_remediation.py` lines 131–150 and confirmed `per_attack_recovery.csv` (500 rows) used a deterministic dummy formula (`round(0.742 +/- 0.1, 4)`) rather than real `evaluate_outcomes.py` per-trial extractions. Also `results/attack_outcomes/recovery_criteria.json` recorded `64` bits whereas `rewm/watermarks.py` uses `NBITS = 32`.

## 2. Reconstructed Exact Verification (`04_COLLISION_MATRIX_49_PAIRS.csv` & `04_COLLISION_MATRIX_TRIAL_LEVEL.csv`)

- `04_COLLISION_MATRIX_49_PAIRS.csv` reports all 49 ordered `(victim, attacker)` pairs combining:
  1. Exact **original** 1,500-source held-out detector counts, flagged rates, and logits (`results/final_7scheme_primary/results.json` + `fresh_predictions.csv`).
  2. Exact deterministic `sanity_check.py` (`n=8, seed=0`) physical bit-recovery & PSNR values.
  3. Extended deterministic `n=100` (`te[:100], seed=0`) physical bit-accuracy mean/SD (`ddof=1`) and clean pre-postprocess outcome counts.
  4. Exact `evaluate_outcomes.py` (`te[:500], seed=777, benign_p=0.5`) outcome counts per pair.
- `04_COLLISION_MATRIX_TRIAL_LEVEL.csv` provides all 1,000 genuine deterministic trials (`500` attacks + `500` controls) of `evaluate_outcomes.py` (`seed=777`), verified bit-for-bit against BOTH `fresh_predictions.csv[:1000]` AND `audit/outcome_stratification_results.json` (`67` overwrite = `13.4%`, `425` dual survival = `85.0%`, `8` failed attacker = `1.6%`, `0` both unrecoverable).

## 3. Selection Rationale for Manuscript Subset Tables & Figures

- In earlier manuscript reports, 8 illustrative pairs were highlighted (`dct_qim>dct_qim`, `dct_qim>fft_ring`, `dct_qim>svd_qim`, `dwt_qim>nmp_freq`, `ss_spatial>dwt_qim`, `fft_ring>fft_ring`, `svd_qim>svd_qim`, `dct_svd>dct_svd`) covering same-scheme collisions (spatial/frequency/SVD) and cross-domain collisions. `04_COLLISION_MATRIX_49_PAIRS.csv` restores the complete un-subsetted 7x7 matrix.
- Figure 3 (`sanity/example.png`) visualizes 3 pairs (`dct_qim>dct_qim`, `dct_qim>fft_ring`, `ss_spatial>dwt_qim`) generated directly by `sanity_check.py` lines 57–70.