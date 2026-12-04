# P09 Negative Control & Shortcut-Learning Reanalysis

## 1. Purpose and Faculty Defect Addressed
Faculty Point **P09** warned that distortion-matched controls weaken the claim that `ForensicNet` learns purely watermark-interference signatures, and instructed the manuscript not to overclaim refutation of the shortcut hypothesis.

In the prior revision (`d:\projects\rwg-push\submission\cas_revised_v2\RWGuard_CAS_Manuscript.tex`), **Section 5.10 / Table 17** correctly added fixed-threshold FPR values (`0.1400`, `0.0633`, `0.0533`) and decomposed the primary test split into single-only (`0.7288` AUC) and clean-only (`0.9758` AUC) slices, **yet two critical contradictions survived**:
1. **Table 1 (line 112)** still declares `"shortcut hypothesis refuted via Logistic Regression (AUC 0.557), Random Forest (AUC 0.550), and distortion-matched controls (PSNR 38.5 dB)."`, directly contradicting Table 17 and Section 7.1 (line 857).
2. **Figure 1 (`cas_revised_v2/figures/figure1.png` Box 1)** displays `(AUC 0.7276 / 0.8087)` under `Label 0: Negative Controls`. Searching the entire repository (`RUN_LOGS/token_search_hits.json`) confirms `0.8087` appears in **zero** control/shortcut scripts or JSON results; its only numeric appearance in raw repository outputs is a single unrelated prediction row (`fresh_predictions.csv` line 2315: `000000376264.jpg`, score `0.808735`).

---

## 2. Targeted GPU & Code Verification

All P09 experiments were re-executed on GPU (`NVIDIA GeForce GTX 1650`) against the frozen seven-scheme checkpoint `checkpoints/final/rwguard_final_7scheme.pt` (`SHA-256: 37680cdd...`, $\tau = 1.3394016$) via `RUN_LOGS/run_targeted_p09_p12_p16.py` and `RUN_LOGS/run_targeted_extras.py`.

### 2.1 Handcrafted Residual & Spectral Baselines (`te[:500]`, `seed=888`, `n=1,000` samples)
From `RUN_LOGS/targeted_p09_shortcut_baselines.json` (trained on `tr[:1000]`, tuned on `va[:300]`, paired against frozen `ForensicNet` on `te[:500]`):

| Model / Architecture | Features / Input | ROC-AUC [95% CI] | TPR@1%FPR | Fixed TPR / FPR ($\tau_{\mathrm{val}}$) | Paired $\Delta$AUC vs. ForensicNet [95% CI] |
|---|---|---:|---:|---:|---|
| **ForensicNet (Frozen, `te[:500]`)** | 9-ch `HighPass` + ResNet | **0.8477** [0.8241, 0.8702] | **0.0620** [0.010, 0.182] | **0.1980 / 0.0260** | Reference ($\tau = 1.3394016$) |
| **Logistic Regression** | 10 summary stats (`3x3` HP + Lap + FFT HF ratio + `5x5` local var) | **0.5568** (boot mean `0.5569`) [0.5424, 0.5719] | **0.0140** [0.010, 0.020] | **0.0180 / 0.0160** | $-0.2909$ [$-0.3142$, $-0.2673$] |
| **Random Forest** (`100` trees, `depth=8`, `split=5`) | Same 10 global scalar summary stats | **0.5500** [0.5250, 0.5747] | **0.0200** [0.008, 0.040] | **0.0060 / 0.0000** | $-0.2982$ [$-0.3314$, $-0.2654$] |

*(Minor rounding note: `nonlinear_baselines.json` and `cas_revised_v2` Table 17 printed `0.5569` (the bootstrap mean) and TPR@1% `0.0100`, whereas direct evaluation from `shortcut_baseline.py` gives point AUC `0.556756` (`0.5568`) and `tpr_at_1pct_fpr = 0.0140` (`0.014`), matching `bootstrap_mean = 0.5569`.)*

### 2.2 Distortion-Matched Controls & Per-Sample Residual Energy (`te[:300]`, `seed=42`, `n=300` sources)
From `RUN_LOGS/targeted_p09_matched_controls.json` and `RUN_LOGS/targeted_p09_highpass_energy.json`:

| Condition (`n=300` each) | Pixel MSE (Mean $\pm$ SD) | PSNR (dB) | Raw `HighPass` L1 Mean $\pm$ SD | Raw `HighPass` RMS Mean $\pm$ SD | `BN(HighPass)` RMS Mean | Mean Logit $\pm$ SD | Flagged Rate @ $\tau=1.3394$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| **1. Double Watermark (`rewm_double`)** | $9.123 \pm 5.034$ | 38.53 | $11.824 \pm 5.207$ | $23.614 \pm 7.349$ | 0.9111 | $+0.6731 \pm 0.8846$ | **21.67%** (TPR) |
| **2. Single Strength-Matched** | $9.141 \pm 5.053$ | 38.52 | $11.776 \pm 5.229$ | $23.611 \pm 7.360$ | 0.9110 | $+0.4219 \pm 0.9859$ | **14.00%** (FPR) |
| **3. Single + Gaussian Noise Matched** | $9.133 \pm 4.942$ | 38.52 | $12.778 \pm 5.040$ | $24.010 \pm 7.265$ | 0.9428 | $-0.2854 \pm 1.3281$ | **6.33%** (FPR) |
| **4. Single Standard (`embed_random`)** | $4.617 \pm 3.425$ | 41.49 | $11.512 \pm 5.261$ | $23.467 \pm 7.386$ | 0.9038 | $-0.2030 \pm 1.2025$ | **5.33%** (FPR) |
| **5. Clean Carrier (`clean`)** | 0.000 | $\infty$ | $11.097 \pm 5.346$ | $23.302 \pm 7.414$ | 0.8952 | $-3.1407 \pm 1.7126$ | **0.33%** (FPR) |

Pairwise `ForensicNet` discrimination vs. `1_rewm_double` ($n=600$, `RUN_LOGS/targeted_p09_matched_controls.json`):
- **Double vs. Single Strength-Matched:** ROC-AUC **0.5747** [0.5544, 0.5955], TPR@1%FPR **0.0500**, Fixed TPR **0.2167**, Fixed FPR **0.1400**. Mean absolute MSE mismatch = `0.0715` (max `1.6100` due to 10-step bisection cap).
- **Double vs. Single + Noise Matched:** ROC-AUC **0.7296** [0.7032, 0.7567], TPR@1%FPR **0.0500**, Fixed TPR **0.2167**, Fixed FPR **0.0633**. Mean absolute MSE mismatch = `0.1262` (max `3.9214`).
- **Double vs. Single Standard:** ROC-AUC **0.7276** [0.7043, 0.7515], TPR@1%FPR **0.0533**, Fixed TPR **0.2167**, Fixed FPR **0.0533**.
- **Double vs. Clean:** ROC-AUC **0.9784** [0.9667, 0.9881], TPR@1%FPR **0.7233**, Fixed TPR **0.2167**, Fixed FPR **0.0033**.

### 2.3 Primary Benchmark Stratification (`fresh_predictions.npz`, `te`, `n=3,000` samples)
From `RUN_LOGS/raw_recomputation_summary.json`:
- **Composite primary benchmark (`1,500` pos vs. `762` clean + `738` single):** ROC-AUC **0.8543** [0.8408, 0.8674], TPR@1%FPR **7.87%** (`118/1,500` at $\tau_{\mathrm{emp}}=1.6037$), Fixed TPR **18.67%** (`280/1,500`), Fixed FPR **3.33%** (`50/1,500` at $\tau=1.3394016$).
- **Primary Double vs. Clean-Only Slice (`762` negatives):** ROC-AUC **0.9758**, Fixed FPR **0.13%** (`1/762` false alarms).
- **Primary Double vs. Single-Only Slice (`738` negatives):** ROC-AUC **0.7288**, Fixed FPR **6.64%** (`49/738` false alarms — accounting for 98.0% of all primary false positives).

---

## 3. Mechanistic & Statistical Interpretation

1. **Why Logistic Regression and Random Forest fail (`0.5568` / `0.5500`) without proving absence of shortcut learning:**
   `shortcut_baseline.py` extracts **10 image-wide spatial averages/variances** using a `3x3` center-surround kernel and Laplacian — collapsing local transform-domain watermark structure (DCT/DWT/SVD/annular FFT patterns) into global scalar summaries. Their failure proves only that *spatially pooled 10-feature summary statistics* cannot separate double from mixed negatives; it does **not** refute convolutional energy or single-watermark amplitude shortcuts inside `ForensicNet`.
2. **What the `HighPass` residual measurement + Matched Controls prove:**
   - **Not pure white-noise energy:** Adding spatially uncorrelated Gaussian noise (`single_noise_matched`) injects *higher* raw `HighPass` L1/RMS residual energy (`12.78 / 24.01`) than double watermarking (`11.82 / 23.61`), yet `ForensicNet` still distinguishes it cleanly (`0.7296` AUC, negative mean logit `-0.2854`, `6.33%` FPR).
   - **Substantial structured single-watermark confounding:** Matching a single classical watermark's strength to double-watermark MSE (`9.14` vs. `9.12`) also matches `ForensicNet`'s exact `HighPass` and `BatchNorm` RMS response (`23.6115 / 0.9110` vs. `23.6137 / 0.9111`) and pushes the single-watermark mean logit into strongly positive territory (**`+0.4219`**, vs. `-0.2030` standard single), inflating false positives at $\tau=1.3394$ from `5.33%` to **`14.00%`** and collapsing AUC from `0.7276` to **`0.5747`**.
3. **Mandatory Scientific Conclusion:**
   About `0.15` AUC points (`0.7276 -> 0.5747`) of `ForensicNet`'s single-vs-double separation — and nearly `0.25` AUC points of its composite benchmark score (`0.8543` driven strongly by `0.9758` clean-vs-double separation vs. `0.7288` single-vs-double) — reflect sensitivity to watermark presence and structured in-band embedding amplitude rather than a strength-invariant sequential-interference detector. **All claims stating `"shortcut hypothesis refuted"` (Table 1 line 112) and the ungrounded Figure 1 label `0.8087` must be removed.**
