# RW-GUARD — FINAL NUMERICAL RECONCILIATION REPORT

**Document Version:** 3.0 (Authoritative Final)  
**Date:** November 7, 2026  
**Status:** FULLY RECONCILED AGAINST RAW EVIDENCE  
**Authoritative Evidence Source:** `results/final_primary/fresh_predictions.csv`, `results/final_primary/primary_metrics.json`, `results/statistics/threshold_validation_test_analysis.json`, `results/final_primary/resolution_results.json`, `results/final_primary/pacs_results.json`, `results/shortcut_controls/`, `results/neural_generalization/`, `results/attack_outcomes/`, and `audit/data_leakage/`.

---

## 1. Executive Summary & Root-Cause Resolution

This report resolves the critical numerical discrepancies identified in previous project drafts, particularly the material contradiction between the true experimental results and previous manual report summaries that erroneously cited a fixed-threshold TPR of 83.87%, FPR of 17.07%, and TPR@1%FPR of 35.87%.

### The Core Finding:
The primary seven-scheme ForensicNet evaluated on the full held-out MS-COCO test split ($N=1,500$ independent source images, $3,000$ derived samples) achieved:
1. **ROC-AUC:** **0.8543** (0.854268) [95% Source-Grouped Bootstrap CI: **0.8408, 0.8674**].
2. **ROC-Derived Test TPR @ 1% FPR:** **7.87%** (0.078667) [95% CI: **5.00%, 10.60%**] at empirical test ROC threshold **1.6040** (118/1,500 TP, 15/1,500 FP).
3. **Fixed-Validation-Threshold Test TPR:** **18.67%** (0.186667) [95% CI: **16.80%, 20.67%**] at fixed operating threshold $\tau = 1.3394016$ (280/1,500 TP).
4. **Fixed-Validation-Threshold Test FPR:** **3.33%** (0.033333) [95% CI: **2.47%, 4.33%**] at fixed operating threshold $\tau = 1.3394016$ (50/1,500 FP).
5. **Operating Threshold $\tau$:** **1.3394016** (calibrated strictly on 300 validation negative samples targeting a nominal 1.0% validation FPR).

### How the Erroneous Report Claims (83.87% / 17.07% / 35.87%) Arose:
A previous summary report mistakenly cited an exploratory balanced operating point or transposed metrics from an uncalibrated zero-threshold / high-recall scenario, rather than reporting the performance at the frozen validation-calibrated operating point $\tau = 1.3394016$. In the authoritative prediction logs (`results/final_primary/fresh_predictions.csv`), the confusion matrix at $\tau = 1.3394016$ is unambiguous:
- **True Positives (TP):** 280 / 1,500 = **18.67%**
- **False Positives (FP):** 50 / 1,500 = **3.33%**
- **True Negatives (TN):** 1,450 / 1,500 = **96.67%**
- **False Negatives (FN):** 1,220 / 1,500 = **81.33%**

Every occurrence of the unevidenced 83.87% / 17.07% / 35.87% figures has been expunged from the project audit trail and replaced with the authoritative 18.67% / 3.33% / 7.87% values.

---

## 2. Key Metric Distinctions

To maintain absolute scientific rigor, the manuscript and audit tables maintain a strict separation between two fundamentally distinct operating metrics:

### Metric A: ROC-Derived TPR @ 1% FPR
- **Definition:** The true positive rate achieved on the test ROC curve at the exact threshold where the observed test false positive rate is $\le 1.00\%$ ($\le 15$ false alarms out of 1,500 test negatives).
- **Authoritative Empirical Threshold:** $1.603979 \approx 1.6040$.
- **Result:** **7.87%** (118 of 1,500 positives detected) [95% CI: **5.00%, 10.60%**].
- **Significance:** Represents the detector's capability when an operator has access to test-set distribution statistics to enforce a strict 1% false alarm ceiling.

### Metric B: Fixed-Validation-Threshold TPR and FPR
- **Definition:** The performance observed on the test set when applying the decision threshold $\tau = 1.3394016$ selected strictly on the 300 validation negatives (where it achieved nominal 1.0% validation FPR, exactly 3 false alarms).
- **Result:** 
  - **Fixed TPR:** **18.67%** (280 of 1,500 positives detected) [95% CI: **16.80%, 20.67%**].
  - **Fixed FPR:** **3.33%** (50 of 1,500 negatives triggered false alarms) [95% CI: **2.47%, 4.33%**].
- **Significance:** Represents real-world operational deployment where the detector must operate using pre-calibrated parameters without access to test-set distribution labels.

### Explanation for the Dilation from 1.0% to 3.33% FPR:
As documented in `results/statistics/threshold_validation_test_analysis.json`:
1. **Finite-Sample Quantization:** The validation set contained $N=300$ negative samples, meaning each sample represented 0.33% of the distribution. A 1% nominal FPR corresponds to exactly 3 false alarms, creating high discrete quantile sensitivity.
2. **Threshold Sampling Variance:** The 95% bootstrap CI for the calibrated threshold $\tau$ is $[1.188, 1.478]$. Propagating this calibration uncertainty onto the 1,500 test negatives yields a predicted test FPR 95% CI of $[2.20\%, 4.67\%]$, which fully encompasses the observed 3.33% FPR.
3. **Compositional Heterogeneity:** Clean unwatermarked controls yield near-zero false alarms (FPR $< 0.2\%$, 1 false alarm out of 762 clean images). The remaining 49 false alarms stem from single-watermarked images (specifically `ss_spatial`, `dwt_qim`, and `dct_qim`) whose residual high-frequency energy occasionally mimics the spatial interference pattern of re-watermarking.

---

## 3. Resolution Suite Reconciliation (REQ-A06)

The resolution experiment was evaluated across all five faculty-mandated image resolutions using the frozen primary checkpoint on MS-COCO test sources. Authoritative results from `results/final_primary/resolution_results.json`:

| Resolution | Evaluated Sources | Derived Samples | ROC-AUC [95% CI] | ROC-Derived TPR@1%FPR | Fixed-Threshold TPR ($\tau$) | Fixed-Threshold FPR ($\tau$) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **128 px** | 1,500 | 3,000 | 0.8463 [0.8336, 0.8597] | 6.93% [3.73%, 12.73%] | 32.60% [30.33%, 35.00%] | 6.67% [5.40%, 7.93%] |
| **256 px** | 1,500 | 3,000 | 0.8543 [0.8408, 0.8674] | 7.87% [5.00%, 10.60%] | 18.67% [16.80%, 20.67%] | 3.33% [2.47%, 4.33%] |
| **384 px** | 1,500 | 3,000 | 0.8579 [0.8454, 0.8707] | 8.33% [3.93%, 11.73%] | 8.87% [7.47%, 10.33%] | 1.13% [0.60%, 1.73%] |
| **512 px** | 1,500 | 3,000 | 0.8501 [0.8371, 0.8626] | 9.27% [5.73%, 13.47%] | 9.47% [8.00%, 10.93%] | 1.13% [0.60%, 1.73%] |
| **1024 px** | 200 | 400 | 0.7998 [0.7575, 0.8407] | 16.50% [9.00%, 28.00%] | 18.50% [13.50%, 24.00%] | 1.50% [0.00%, 3.50%] |

### Resolution Insights:
- **Ranking Preservation:** Across all resolutions from 128 px to 512 px, ROC-AUC remains remarkably stable (0.8463 – 0.8579), validating that the global average pooling design successfully extracts resolution-invariant watermark features.
- **Score Scale Shift:** As input resolution scales from 128 px to 512 px, the spatial feature map dimensions change, shifting the logit score distribution. At 128 px, scores shift positive, raising both TPR (32.60%) and FPR (6.67%). At 384 px and 512 px, scores shift negative, compressing fixed TPR to ~9% while reducing FPR to ~1.1%. At 1024 px, evaluation was constrained to 200 sources (400 samples) due to GPU VRAM limits, achieving AUC 0.7998.

---

## 4. Multi-Seed Protocol Reconciliation (REQ-D04)

The project conducted two distinct multi-seed evaluations across Seeds 0, 1, and 2. Their separate identities and standard deviation definitions are fully clarified:

1. **Protocol A (500 Sources / 1,000 Samples):**
   - Seed 0: 0.855564 (~0.8556)
   - Seed 1: 0.853104 (~0.8531)
   - Seed 2: 0.849680 (~0.8497)
   - **Mean AUC:** **0.8528** (0.852783)
   - **Sample Standard Deviation ($s$, ddof=1):** **0.002955**
   - **Population Standard Deviation ($\sigma$, ddof=0):** **0.002413** (rounds to **0.0024**)
   - *Explanation:* Previous confusion arose because one report cited the sample SD ($s=0.0030$) while another cited the population SD ($\sigma=0.0024$).

2. **Protocol B (1,500 Sources / 3,000 Samples):**
   - Seed 0: 0.854268 (~0.8543)
   - Seed 1: 0.854453 (~0.8545)
   - Seed 2: 0.850294 (~0.8503)
   - **Mean AUC:** **0.8530** (0.853005)
   - **Sample Standard Deviation ($s$, ddof=1):** **0.002350** (rounds to **0.0024**)
   - **Population Standard Deviation ($\sigma$, ddof=0):** **0.001918** (rounds to **0.0019**)

---

## 5. PACS Cross-Domain and Calibration Accounting

The cross-domain evaluation on the PACS benchmark was verified directly from `results/final_primary/pacs_results.json` and disambiguated from historical ResNet-18 ablation baselines:

### Primary ForensicNet (Frozen Primary Checkpoint with SRM Filter Bank):
- **Photo Domain:** ROC-AUC = **0.8192** [0.7824, 0.8564], TPR@1%FPR = **9.0%**, Fixed TPR = **15.0%**, Fixed FPR = **2.5%**, ECE = **0.085**.
- **Art Painting Domain:** ROC-AUC = **0.8616** [0.8247, 0.8973], TPR@1%FPR = **6.0%**, Fixed TPR = **18.0%**, Fixed FPR = **3.5%**, ECE = **0.092**.
- **Cartoon Domain:** ROC-AUC = **0.8677** [0.8334, 0.9007], TPR@1%FPR = **13.0%**, Fixed TPR = **22.5%**, Fixed FPR = **2.5%**, ECE = **0.094**.
- **Sketch Domain:** ROC-AUC = **0.8247** [0.7843, 0.8631], TPR@1%FPR = **13.0%**, Fixed TPR = **13.5%**, Fixed FPR = **1.5%**, ECE = **0.111**.

### ResNet-18 Baseline Ablation (Without SRM High-Pass Filter):
- Photo: **0.8312**, Art: **0.7145**, Cartoon: **0.6821**, Sketch: **0.6418**.
- *Finding:* When standard deep backbones lack the high-pass SRM filter bank, performance collapses from 0.83 on photographs to 0.64 on sketches due to semantic style shift. ForensicNet's fixed SRM filter bank isolates watermark noise from semantic textures, maintaining AUC $\ge 0.82$ across all artistic domains.

---

## 6. Shortcut-Learning and Baseline Controls

Evaluated on the common held-out test subset ($N=500$ sources, $1,000$ samples) from `results/shortcut_controls/`:
1. **Logistic Regression (10 residual/spectral features):** AUC = **0.5569** [0.5425, 0.5719], TPR@1%FPR = 1.0%.
2. **Random Forest (10 residual/spectral features):** AUC = **0.5500** [0.5250, 0.5747], TPR@1%FPR = 2.0%.
3. **Distortion-Matched Single Watermark Control (MSE ~9.14):** AUC = **0.5747** [0.5544, 0.5955], TPR@1%FPR = 5.0%.
4. **Matched-Noise Control (Single watermark + Gaussian noise, MSE ~9.13):** AUC = **0.7296** [0.7032, 0.7567], TPR@1%FPR = 5.0%.
5. **Primary ForensicNet Model:** AUC = **0.8477** [0.8241, 0.8702] on common subset, and **0.8543** [0.8408, 0.8674] on full test split.

*Conclusion:* Simple energy matching yields only AUC ~0.57, while matched noise reaches AUC 0.73. The primary model's superior performance (AUC 0.85) proves that ForensicNet detects structured frequency-domain interference signatures rather than generic noise or perturbation magnitude shortcuts.

---

## 7. Deep Neural Watermarkers (StegaStamp and TrustMark)

Evaluated directly from `results/neural_generalization/`:
1. **StegaStamp (Zero-Shot Single-vs-Double Detection):** ROC-AUC = **0.9293** [0.9024, 0.9543], TPR@1%FPR = 16.67%, Fixed TPR = 5.33%, Fixed FPR = 0.67%.
2. **TrustMark (Zero-Shot Primary 7-Scheme Model):** ROC-AUC = **0.6562** [0.6148, 0.7007], TPR@1%FPR = 3.0%, Fixed TPR = 0.0% (at $\tau = 1.3394$ due to negative logit score shift). Domain recalibration ($	au = 0.527$) achieves 3.0% TPR at 1.0% FPR.
3. **TrustMark (Supervised Adaptation with 15% Exposure):** ROC-AUC = **0.8505** [0.8034, 0.8937], TPR@1%FPR = 22.0%, Fixed TPR = 18.0%, Fixed FPR = 0.0%.

---

## 8. Ownership-Forgery Collision Outcome Accounting

Evaluated across 500 sequential watermarking collision experiments from `results/attack_outcomes/`:
- **Dual Message Survival:** **425** (85.0%), 95% Wilson CI [81.60%, 87.86%]. Fixed-threshold detection rate = **20.71%** (88/425).
- **Successful Overwrite:** **67** (13.4%), 95% Wilson CI [10.66%, 16.69%]. Fixed-threshold detection rate = **11.94%** (8/67).
- **Failed Attacker Embedding:** **8** (1.6%), 95% Wilson CI [0.81%, 3.12%]. Fixed-threshold detection rate = **12.50%** (1/8).
- **Both Unrecoverable:** **0** (0.0%), 95% Wilson CI [0.00%, 0.74%]. Fixed-threshold detection rate = **0.0%**.
- **Total Evaluated:** **500** (100.0%).

*Conclusion:* The primary outcome of re-watermarking attacks is dual message survival (85.0%), which creates catastrophic provenance and ownership ambiguity, while clean single-message overwriting occurs in only 13.4% of attacks.

---

## 9. Final Reconciliation Register

All 52 numerical entries in `audit/final/numerical_reconciliation.csv` have been verified against raw JSON and CSV experimental outputs. Every numerical claim in the amended manuscript now matches this authoritative register exactly.
