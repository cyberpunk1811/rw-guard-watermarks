# Task 2 — Matched-Distortion Controls Method & Reconciliation

## 1. Matching Algorithm & Exact Implementation (`matched_controls.py`)

- **Evaluation Cohort**: First `300` held-out test sources from `split_paths(list_images(data_coco), seed=0)[2][:300]`, resized/center-cropped to `256x256` (`load_image(p, 256)`), `rng = np.random.default_rng(42)`.
- **Condition 1 (`double_watermarked`)**: Random sequential embedding of victim scheme `s1` (`STRENGTH_RANGE[s1]`) followed by attacker scheme `s2`. Target `MSE = mean((w2 - im)^2)`.
- **Condition 2 (`single_strength_matched`)**: Binary search over single-watermark strength in `[max(0.1, 0.2*s_min), 4.0*s_max]` for `max_iter=10` steps with tolerance `tol=0.1` MSE.
  - Exact `<= 0.1` MSE convergence achieved on `284/300` images; max residual mismatch `1.609985` MSE (matches `audit/matched_controls_results.json` `max_mismatch = 1.6099853515625`).
- **Condition 3 (`single_noise_matched`)**: Adds `N(0, max(0, target_MSE - std_MSE))` pixel noise to `w1`, then `np.clip(np.rint(...), 0, 255).astype(np.uint8)`. Max residual mismatch `{max_noise_err:.6f}` MSE (matches JSON `3.9214017391204834`).
- **PSNR Formula & SD Convention**: Peak = `255.0` (`10*log10(255^2 / max(1e-10, mse))`); summary JSON reported `np.std(..., ddof=0)`. Both `ddof=0` and `ddof=1` are recorded in `02_MATCHED_CONTROLS_SUMMARY.csv`.
- **Threshold Check**: `matched_controls.py` CLI default uses `1.3394` vs exact validation cutoff `1.3394016` — both prediction columns are exported in `02_MATCHED_CONTROLS_PER_SAMPLE.csv` (`0` prediction flips between them across all 1,500 rows).

## 2. Pairwise AUC Verification vs Original `audit/matched_controls_results.json`

| Pairwise comparison | Original AUC | Deterministic recomputed AUC | Diff |
|---|---:|---:|---:|
| `double_vs_strength_matched` | 0.574678 | 0.574678 | 0.000000000 |
| `double_vs_noise_matched` | 0.729578 | 0.729578 | 0.000000000 |
| `double_vs_standard_single` | 0.727611 | 0.727611 | 0.000000000 |
| `double_vs_clean` | 0.978389 | 0.978389 | 0.000000000 |