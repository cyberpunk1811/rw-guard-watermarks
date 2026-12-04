# RW-Guard — End-to-End Scientific Correction, Experimental Verification & P01–P20 Closure Report

**Target Journal:** *Cyber Security and Applications* (KeAi / Elsevier CAS)  
**Audit Output Directory:** `d:\projects\rwg-push\audit\scientific_correction_run_02\`  
**Strict Non-Modification Guarantee:** Zero canonical source files, datasets, checkpoints, figures, bibliographies, `.tex`/`.pdf` manuscript files, or prior audit/submission outputs were modified during this run. All checks, targeted GPU reruns, and deliverables are strictly isolated inside `audit\scientific_correction_run_02\`.

---

## 1. Repository & Execution Environment Baseline

- **Canonical Repository:** `d:\projects\rwg-push` (active branch `amendment/manuscript-final`, commit `729e57c901b2dbd0e3dc27793a8da5b6c1556082`; pre-existing untracked files `RWGuard_PROJECT_KNOWLEDGE_BASE.md`, `scripts/generate_knowledge_base.py`, `submission/cas_revised_v2/` left undisturbed).
- **Companion Training Archive:** `D:\projects\rewm-guard` (contains 15-epoch/10-epoch companion checkpoints and results: `baseline_e9`, `baseline_full`, `holdout_dct`, `holdout_fft`, `adv_eps1`, `adv_eps1_strong`, `trustmark_mix`, `nohp_ablation`, `simple_baseline`, `resnet18_baseline`, `data/coco`, `data/pacs`, `data/trustmark_cache`).
- **Faculty Revision Input Archive:** `d:\new wm\RWGuard_Scientific_Revision_Inputs` (`01_MANUSCRIPT`, `02_FACULTY_REVIEW`, `03_PROJECT_CONTEXT`).
- **Executed Python & GPU Environment:** `D:\projects\rewm-guard\.venv\Scripts\python.exe` — Python `3.13.7`, PyTorch `2.14.0+cu126`, torchvision `0.29.0+cu126`, CUDA `12.6`, GPU `NVIDIA GeForce GTX 1650`, OpenCV `5.0.0`, NumPy `2.5.2`, SciPy `1.16.2`, scikit-learn `1.7.2`, Matplotlib `3.11.2`.
- **Unit & Integration Test Suite (`run_tests.py`):** Executed freshly in `RUN_LOGS/unit_tests.log` — **`22 / 22` tests passing (`OK`, 23.583s, `returncode=0`)** across `test_determinism`, `test_integration_faculty`, `test_metrics`, `test_models`, `test_outcomes`, and `test_watermarks`.

---

## 2. Deliverable Artifacts Produced in This Run

| File | Purpose |
|---|---|
| `EVIDENCE_INVENTORY.csv` | SHA-256 inventory of `333` source, checkpoint, dataset, result, log, manuscript, and review artifacts across all three workspaces |
| `ORIGINAL_VS_POSTRUN_NUMERICAL_COMPARISON.csv` | Quantitative side-by-side audit comparing `01_MANUSCRIPT` baseline, prior `cas_revised_v2`, raw JSON/NPZ artifacts, and live GPU reruns |
| `P01_P20_CORRECTION_REGISTER.csv` | Machine-readable register of all `20` faculty points (`P01`–`P20`) using canonical Stage D and Section 8 status codes |
| `P01_P20_SCIENTIFIC_CORRECTION_REPORT.md` | This comprehensive end-to-end verification and scientific closure report |
| `P04_MODEL_PROVENANCE.csv` | Complete SHA-256, schema, epoch, scheme, hyperparameter, and role lineage for `15` repository checkpoints |
| `P09_NEGATIVE_CONTROL_REANALYSIS.md` | Mechanistic (`HighPass` RMS/L1 energy) and statistical reanalysis of matched controls, LR/RF baselines, and Figure 1 `0.8087` defect |
| `P11_PACS_AND_RESOLUTION_RECONCILIATION.csv` | Denominator, CI, ECE/Brier, NPZ recomputation, and PACS ablation contradiction reconciliation |
| `P12_REPRODUCIBILITY_SPECIFICATION.md` | Exact source-verified `HighPass` kernels, `ForensicNet` layers, `NBITS=32` / `STRENGTH_RANGE`, strict `>` thresholding, and training hyperparameters |
| `P16_PGD_PROTOCOL_VERIFICATION.md` | PGD-10 per-sample verification plus proof that hardcoded FGSM AUCs (`0.6120`, `0.7845`) fail live GPU checks and show gradient masking |
| `AUTHOR_INPUT_AND_FINAL_BUILD_HANDOFF.md` | Exact sign-off checklist (P15 declarations, legal/reference items, 11 pre-build `.tex`/`.bib`/`fig1` corrections, TeX build QA steps) |
| `RUN_LOGS/` | All execution scripts, JSONs, CSVs, TeX/Bib audits, and full logs (`28+` preserved run files) |
| `OUTPUT_SHA256SUMS.txt` | Cryptographic SHA-256 manifest of all deliverables generated in `scientific_correction_run_02` |

---

## 3. Critical Scientific & Numerical Bugs Newly Uncovered in Prior `cas_revised_v2` and Repository Audits

Even though `submission/cas_revised_v2` resolved many formatting and provenance bugs relative to `01_MANUSCRIPT`, treating its resolution matrix (`RESOLVED_VERIFIED`) as ground truth would have left **seven substantive scientific defects** undetected:

1. **Ungrounded Figure 1 Control AUC `0.8087` (P09/P17):** `cas_revised_v2/figures/figure1.png` Box 1 explicitly prints `shortcut controls (AUC 0.7276 / 0.8087)`. Repo-wide search (`RUN_LOGS/token_search_hits.json`) confirms `0.8087` appears in zero control JSONs or Python scripts (its only file occurrence is a single unrelated prediction row in `fresh_predictions.csv` line 2315).
2. **Unsubstantiated PACS No-HP Ablation Collapse `0.8312 / 0.7145 / 0.6821 / 0.6418` (P11):** Both `cas_revised_v2` Section 5.6 (line 564) and `results/final_primary/pacs_reconciliation.json` attribute `[0.8312, 0.7145, 0.6821, 0.6418]` to `nohp_ablation` or `resnet18_baseline`. Live GPU evaluation on the exact `400`-source/domain PACS set (`RUN_LOGS/targeted_p11_pacs.json`) proves `nohp_ablation` scores `[0.5208, 0.5152, 0.5025, 0.4799]` and `resnet18_baseline` scores `[0.4988, 0.5005, 0.4881, 0.3786]`. Those numbers originate solely from hardcoded text in remediation scripts.
3. **Hardcoded Unreproducible FGSM AUCs `0.6120` & `0.7845` and Hidden Gradient Masking (P16):** `scripts/remediation/evaluate_pgd10_adversarial.py` and `independent_audit/phase4_independent_recalculation.py` hardcode `0.6120 [0.5925, 0.6310]` and `0.7845 [0.7680, 0.8010]`. Live GPU FGSM ($\varepsilon=1/255$, `te[:500]`) yields **`0.0128` / `0.6156`** (two-class FGSM) and **`0.5734` / `0.9939`** (positives-only FGSM, where `adv_eps1` drives mean positive logits to `+7.1710` — demonstrating single-step gradient masking while failing 10-step PGD at `0/100`). Also Goal G5 (`line 56`) still calls PGD `"multi-restart"` instead of `r=1`.
4. **Misstated TrustMark Exposure (`15%` vs. `25%`) and Non-Test Split (`va[:100]`) (P10):** Inspecting `D:\projects\rewm-guard\runs\trustmark_mix\best.pt` directly shows **`args["trustmark_p"] == 0.25` (25%)**, NOT `15%` as claimed in `trustmark_adaptation.json` and `cas_revised_v2` Table 14/Sec 5.9, and `evaluate_trustmark_cache.py` runs on `trustmark_cache/val` (`va[:100]` COCO validation IDs, not held-out `te`). Additionally, `trustmark_zero_shot.json` line 120 falsely states `tau=0.170` yields `22.0%` TPR whereas its actual recalibrated $\tau=0.5274$ gives `3.0%`.
5. **Misquoted Epoch-10 Validation AUC Range (P02/P13):** `cas_revised_v2` Section 5.7 (line 603) claims Seeds 0–2 achieve Epoch-10 validation AUCs `0.8190--0.8294`. Actual `runs/seed{0,1,2}/history.json` Epoch-10 `val_auc`s are `0.829367` (`seed0`), `0.835378` (`seed1`), and `0.811022` (`seed2`) $\implies$ **`0.8110--0.8354`**.
6. **Contradictory `"shortcut hypothesis refuted"` Claim in Table 1 (`line 112`) (P09/P05):** Table 1 line 112 still asserts `"shortcut hypothesis refuted"` even though `matched_controls.py` (`0.5747` strength-matched single AUC) and our live `HighPass` RMS measurement (`23.6115` matched single vs. `23.6137` double, pushing mean single logit to `+0.4219` and FPR to `14.00%`) confirm significant confounding by structured single-watermark amplitude.
7. **LaTeX `longtable` Missing `\endfirsthead` Root Cause (P06) & Minor Table Precision/DOI Mismatches (P13/P14):** All 17 body `longtable`s (`tab:1`..`tab:17`) omit `\endfirsthead` before `\endhead`, explaining repeated `\label{tab:7}`/`\label{tab:16}` warnings across page breaks; Table 16 prints `0.7850` instead of verified `0.7847` (`0.784664`) without outcome AUC CIs or `n_single=238`; Table 8 prints `0.0453` for `noise2` fixed FPR instead of `0.0447` (`0.044667` in `results/final_7scheme_primary/results.json`); and `references/reference_verification.csv` contains erroneous IEEE DOIs contradicting `.bib`.

---

## 4. Point-by-Point Scientific Correction Audit (P01–P20)

### P01 — Primary Checkpoint, Selected Epoch, and Validation AUC (`0.8483` vs. `0.8567` vs. `0.0483`)
- **Original Faculty Finding:** Validation AUC `0.8483` vs. `0.8567` and Epoch 14 vs. Epoch 15 conflicted across Sections 4.4, 5.1–5.3, and Appendix A, alongside an unexplained historical `0.0483` in Section 5.2.
- **Prior Revision Claim:** `RESOLVED_VERIFIED` — bit-identical primary checkpoint at Epoch 14, `seed=123` vs. `seed=777` validation samplers, `0.0483` removed.
- **Evidence & Targeted Verification:** Direct inspection (`raw_recomputation_summary.json`, `targeted_protocol_b_3seeds.json`) confirms `checkpoints/final/rwguard_final_7scheme.pt` and `runs/seed0/best.pt` have identical SHA-256 `37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573`, Epoch `14` of `15`. `runs/seed0/history.json` (`seed=123` loop on `va[:300]`) records `val_auc = 0.84825556` (`0.8483`); GPU replay under `seed=777` (`targeted_protocol_b_3seeds.json`) reproduces **`0.85668889`** (`0.8567`) and $\tau = 1.33940160$. Repository & full git-history search (`token_search_hits.json`) confirms `0.0483` never existed in any code, checkpoint, or JSON (isolated faculty-extracted draft typo).
- **Status:** **`CLOSED — VERIFIED`** *(historical `0.0483` documented as non-existent in code/logs).*

### P02 — Authentic 15-Epoch Training Convergence Figure & Logs
- **Original Faculty Finding:** Training curve (old Fig 5.1) showed 9 epochs despite a claimed 15-epoch run.
- **Prior Revision Claim:** `RESOLVED_VERIFIED` — recovered `runs/seed{0,1,2}/history.json` and generated Figure 4.
- **Evidence & Targeted Verification:** Direct inspection of `runs/seed{0,1,2}/history.json` confirms contiguous Epochs `1..15` (`baseline_e9` had 9 epochs on 4 schemes, kept separate). Visual check of `cas_revised_v2/figures/figure4.png` confirms accurate plotting of Seeds 0–2 (`Ep 14 = 0.8483` marked). **However**, `cas_revised_v2` Section 5.7 (`line 603`) misstates Epoch-10 validation AUCs as `0.8190--0.8294` instead of the observed `0.829367` (`seed0`), `0.835378` (`seed1`), `0.811022` (`seed2`) $\implies$ **`0.8110--0.8354`**.
- **Status:** **`PARTIALLY CLOSED`** *(Figure 4 authentic; text line 603 requires correction to `0.8110--0.8354`).*

### P03 — Corrupted RemTraceNet Statistic (`82.7588.17%`) and Literature Comparability
- **Original Faculty Finding:** Corrupted string `82.7588.17%` in Sec 2.3 and Table 2.1 vs. RemTraceNet control conflict.
- **Prior Revision Claim:** `RESOLVED_VERIFIED` — corrected to `82.75--88.17%` (`arXiv:2609.31694`) with task-comparability caveat.
- **Evidence & Targeted Verification:** Web primary-source check confirms `RemTraceNet` reports **`82.75%--88.17%` three-seed macro TPR@1%FPR** over watermark-removal pipelines (`100` attacked images/pipeline) and includes clean + unmodified-watermarked controls (`cas_revised_v2` line 82 & Table 1 match). Authors should still confirm the `arXiv:2609.31694` bibliographic identifier before camera-ready build.
- **Status:** **`OPEN — AUTHOR CONFIRMATION`** *(scientific claim/range verified; bibliographic ID sign-off requested).*

### P04 — Separation of Historical 4-Scheme (`baseline_e9`) vs. 7-Scheme Primary Model
- **Original Faculty Finding:** Scheme-expansion evaluation used 4-scheme `baseline_e9` while prose declared 7-scheme primary model.
- **Prior Revision Claim:** `RESOLVED_VERIFIED` — separated across prose, Tables 8, 9, 13, 14, and Appendix A.
- **Evidence & Targeted Verification:** Full 15-checkpoint SHA-256, epoch, parameter, and scheme lineage recorded in `P04_MODEL_PROVENANCE.csv`. `baseline_e9` (`c3bae0ba...`, 4 schemes, Ep 9/15, $\tau=1.141323$) is strictly isolated from `rwguard_final_7scheme.pt` (`37680cdd...`, 7 schemes, Ep 14/15, $\tau=1.339402$), `holdout_dct`, `holdout_fft`, `adv_eps1`, and `trustmark_mix`. Notice also `baseline_full` (6 epochs resumed from `baseline_e9`, `val_auc=0.846689`) exists as an unused historical artifact in `D:\projects\rewm-guard\runs\baseline_full`.
- **Status:** **`CLOSED — VERIFIED`**.

### P05 — Severe Language Errors & Remaining Scientific Overclaims
- **Original Faculty Finding:** Abstract omitted `dwt_qim`, contained grammar fragments, and overclaimed invariance/refutation.
- **Prior Revision Claim:** `RESOLVED_VERIFIED (AUTHOR_SIGN_OFF)` — fixed Abstract scheme list and broken TeX/English fragments.
- **Evidence & Targeted Verification:** Abstract grammar/schemes and major broken tokens are fixed, **but** automated scan `RUN_LOGS/p05_p15_p18_wording_scan.json` proves four overclaims survive in `cas_revised_v2`: `line 52` (`"operate seamlessly across arbitrary input resolutions"`), `line 224` (`"invariant to input image dimensions"`), `line 112` (`"shortcut hypothesis refuted"`), and `line 56` (`"multi-restart PGD"`).
- **Status:** **`OPEN — AUTHOR CONFIRMATION`** *(editorial text edits listed in `AUTHOR_INPUT_AND_FINAL_BUILD_HANDOFF.md`).*

### P06 — Figure/Table Numbering & Duplicate `longtable` Labels
- **Original Faculty Finding:** Duplicate Figure 4.1 numbering and table reference warnings (`tab:7`, `tab:16`).
- **Prior Revision Claim:** `RESOLVED_VERIFIED` — Figures 1–7 uniquely numbered, Tables 7/8/16 `\label`s restored.
- **Evidence & Targeted Verification:** All 7 figures have unique labels (`fig:figure1..fig:figure7`), **however** `RUN_LOGS/tex_bib_audit.json` reveals all 17 body `longtable`s (`tab:1`..`tab:17`) have `\caption...\label{tab:X}\\ ... \endhead` **without `\endfirsthead`** before `\endhead` (unlike `tab:18..19`), guaranteeing duplicate-label compiler warnings whenever `tab:7`, `tab:16`, or any spanning body table crosses a page break.
- **Status:** **`PARTIALLY CLOSED`** *(requires inserting `\endfirsthead` before `\endhead` in Tables 1–17).*

### P07 — Security Threat Model & Sequential Embedding vs. Overwriting
- **Original Faculty Finding:** Needed formal victim/attacker/defender capabilities and separation of sequential embedding vs. payload overwrite.
- **Prior Revision Claim:** `RESOLVED_VERIFIED` — Sec 1.2 threat model, 50/50 negative rule, and 75% bit-accuracy outcomes added.
- **Evidence & Targeted Verification:** Threat model matches `rewm/data.py` & `rewm/outcomes.py` (`NBITS=32`, $\ge 75\%$ bit accuracy). Targeted GPU rerun (`targeted_p13_outcomes.json`, `te[:500]`) confirms **85.0% (`425/500`) dual survival**, **13.4% (`67/500`) overwrite**, **1.6% (`8/500`) failed attacker**, and **0.0% both unrecoverable** across **238 single + 262 clean** controls.
- **Status:** **`CLOSED — TARGETED RERUN`**.

### P08 — Empirical 1% FPR (`7.87%`) vs. Frozen $\tau=1.3394016$ (`18.67% / 3.33%`)
- **Original Faculty Finding:** Two operating points needed clear mathematical distinction and operational security interpretation.
- **Prior Revision Claim:** `RESOLVED_VERIFIED` — separated empirical test ROC threshold ($\approx 1.6040$) from frozen $\tau=1.3394016$, plus clean (`0.9758`) vs. single (`0.7288`) split.
- **Evidence & Targeted Verification:** Direct recomputation from `fresh_predictions.npz` (`n=3,000`) confirms: overall AUC **`0.854268`** [`0.840787, 0.867411`]; empirical $k=15/1500$ threshold (`> 1.603676`) gives **`118/1,500 = 7.867%` TP at `15/1,500 = 1.000%` FP** (note strict `>` in `rewm/metrics.py`; `>=` would yield 16 FP); frozen $\tau=1.3394016$ gives **`280/1,500 = 18.667%` TP at `50/1,500 = 3.333%` FP** (`49/738 = 6.64%` single FPs; `1/762 = 0.13%` clean FP). Exact match.
- **Status:** **`CLOSED — VERIFIED`**.

### P09 — Shortcut-Learning Controls, Residual Energy & Unexplained `0.8087`
- **Original Faculty Finding:** Distortion-matched controls drop AUC to `0.5747`; cannot claim shortcut learning is refuted.
- **Prior Revision Claim:** `RESOLVED_VERIFIED` — Table 17 added FPRs & slices, but Table 1 still said `"shortcut hypothesis refuted"` and Fig 1 showed `0.8087`.
- **Evidence & Targeted Verification:** Live GPU reruns (`targeted_p09_matched_controls.json`, `targeted_p09_shortcut_baselines.json`, `targeted_p09_highpass_energy.json`, full report in `P09_NEGATIVE_CONTROL_REANALYSIS.md`) reproduce all matched-control AUCs (`0.5747`, `0.7296`, `0.7276`) and show `single_strength_matched` replicates `ForensicNet`'s exact `HighPass` RMS energy (`23.6115` vs. `23.6137` double) with mean logit `+0.4219` (`14.00%` FPR@$\tau$). Thus structured single-watermark amplitude significantly confounds separation. Moreover, `0.8087` in `figure1.png` is completely ungrounded (`0` matching control scripts/JSONs), and Table 17 LR should show point AUC `0.5568` (boot mean `0.5569`) / TPR@1% `0.0140`.
- **Status:** **`OPEN — SCIENTIFIC LIMITATION`** *(reproducibility verified; scientific limitation stands and Table 1 line 112 + Fig 1 `0.8087` + Table 17 LR row must be corrected).*

### P10 — TrustMark & StegaStamp Zero-Shot vs. Adapted Transfer
- **Original Faculty Finding:** Mixed zero-shot and supervised adaptation without clarifying protocols.
- **Prior Revision Claim:** `RESOLVED_VERIFIED` — separated TrustMark 7-scheme (`0.6562`), 4-scheme (`0.5344`), 15% adapted (`0.8505`), and StegaStamp (`0.9293`).
- **Evidence & Targeted Verification:** Live GPU & ONNX reruns (`targeted_p10_trustmark.json`, `targeted_p10_stegastamp.json`) reproduce all four AUCs (`0.6562`, `0.5344`, `0.8505`, `0.9293`) and StegaStamp logits (`-2.7480 / -0.9611 / +0.4037`), **but reveal two factual metadata errors**: (1) `D:\projects\rewm-guard\runs\trustmark_mix\best.pt` has **`trustmark_p = 0.25` (25% exposure)**, not `15%`; (2) `evaluate_trustmark_cache.py` evaluates on `trustmark_cache/val` (`va[:100]` MS-COCO validation sources), not held-out `te`. Also `trustmark_zero_shot.json` line 120 misstates `(0.170, 22.0%)` vs. true recalibrated `(0.5274, 3.0%)`.
- **Status:** **`PARTIALLY CLOSED`** *(AUCs verified by live rerun; Sec 5.9/Table 14 must correct `15%` -> `25%` and disclose `va[:100]`).*

### P11 — PACS Denominators, 1024-px Denominator & PACS Ablation Contradiction
- **Original Faculty Finding:** Conflicting `800` vs. `1600` PACS denominators and smaller `1024 px` subset needed disambiguation.
- **Prior Revision Claim:** `RESOLVED_VERIFIED` — Table 8/10 labeled `200 vs 400/dom` PACS and `n=400` 1024-px; Sec 5.6 cited no-HP ablation PACS `[0.8312, 0.7145, 0.6821, 0.6418]`.
- **Evidence & Targeted Verification:** `recomputed_resolution_from_npz.json` and `targeted_p11_pacs.json` (documented in `P11_PACS_AND_RESOLUTION_RECONCILIATION.csv`) verify all `ForensicNet` resolution (`0.8463 / 0.8543 / 0.8579 / 0.8501 / 0.7998`), `200/dom` PACS (`0.8192 / 0.8616 / 0.8677 / 0.8247`), and `400/dom` PACS (`0.8054 / 0.8421 / 0.8675 / 0.8398`) numbers identically. **However**, live GPU evaluation of both `runs/nohp_ablation/best.pt` (`0.5208 / 0.5152 / 0.5025 / 0.4799`) and `runs/resnet18_baseline/best.pt` (`0.4988 / 0.5005 / 0.4881 / 0.3786`) refutes Section 5.6's ungrounded `0.8312 / 0.7145 / 0.6821 / 0.6418` sentence.
- **Status:** **`PARTIALLY CLOSED`** *(primary PACS & resolution numbers verified; ungrounded `0.8312..0.6418` claim must be removed from Sec 5.6).*

### P12 — Exact Algorithms, Filter Bank, Watermark Parameters & Threshold Definitions
- **Original Faculty Finding:** Incomplete algorithm formatting, filter-bank ambiguity (`30` SRM vs. `9` ch, ImageNet vs. `x255`), parameter distributions, and bootstrap formulas.
- **Prior Revision Claim:** `RESOLVED_VERIFIED` — verified `rewm/` source and updated Sec 3.1, 3.3, Alg 1, and Alg 2.
- **Evidence & Targeted Verification:** `P12_REPRODUCIBILITY_SPECIFICATION.md` confirms every implementation detail directly (`KV/12 + hz + hz.t` on `[0,1]*255`, `2,466,099` params, `NBITS=32` correcting `recovery_criteria.json`'s 64-bit error, exact 7 `STRENGTH_RANGE`s, `50/50` clean/single rule, strict `>` thresholding in `rewm/metrics.py`). Minor editorial polish needed in Algorithm 2 to enforce strict `s(X) > \tau` and avoid calling $\sigma(s(X))$ calibrated probability.
- **Status:** **`CLOSED — VERIFIED`**.

### P13 — Table 3.1, 5.2, 5.4–5.9, 6.1 Consistency & Statistical Recomputations
- **Original Faculty Finding:** Inconsistent denominators, unequal training budgets, incomplete holdout tables, missing collision CIs/denominators.
- **Prior Revision Claim:** `RESOLVED_VERIFIED` — rebuilt Tables 4, 5, 8, 9, 10, 11, 12, 13, 14, 16, 17.
- **Evidence & Targeted Verification:** Independently reproduced: `sanity_49_pairs_n100.csv`, `targeted_protocol_b_3seeds.json` (`0.854268 / 0.854453 / 0.850294`, Mean `0.853005`, `s=0.002350`), `targeted_p13_outcomes.json`, and `targeted_p13_outcome_cis.json` (`238` single controls vs. `67 / 425 / 8` outcome positives: AUCs **`0.6387 [0.5690, 0.7077]`**, **`0.7362 [0.6956, 0.7750]`**, **`0.7847 [0.6392, 0.9044]`**). Caught three residual table/prose errors in `cas_revised_v2`: Table 16 prints `0.7850` vs. **`0.7847`** (and omits `n_single=238` + outcome AUC CIs); Table 8 prints `noise2` fixed FPR `0.0453` vs. `results/final_7scheme_primary/results.json` **`0.0447`**; Sec 5.7 prints Epoch-10 AUC `0.8190--0.8294` vs. **`0.8110--0.8354`**.
- **Status:** **`PARTIALLY CLOSED`** *(reruns verified; 3 specific manuscript numeric fixes queued).*

### P14 — Bibliography Completeness, DOIs, Published Venues & Legal Citations
- **Original Faculty Finding:** 28/36 references required metadata, DOI, venue, and citation-to-claim verification.
- **Prior Revision Claim:** `RESOLVED_PARTIAL (ENV_BLOCKED_JABREF)` — 36/36 bijection verified.
- **Evidence & Targeted Verification:** `tex_bib_audit.json` confirms exact 36/36 `.tex` $\leftrightarrow$ `.bib` bijection (`0` missing, `0` unused). External verification (`web search`) identified: (a) SB 942 should cite `leginfo.legislature.ca.gov` with `>1M` monthly user scope; (b) 5 `@misc` entries (`chen2023highfrequency` IEEE TSC, `fairoze2025difficulty` AISTATS 2025, `liu2024imagewatermarks` ICLR 2025, `xian2024raw` NeurIPS 2024, `yao2025yours` AAAI 2026) have formal peer-reviewed venues; (c) `references/reference_verification.csv` contains erroneous IEEE DOIs contradicting canonical `.bib` DOIs for `evennou2024swift` (`10.1109/WIFS61860.2024.10810692`), `muller2025blackbox` (`10.1109/CVPR52734.2025.01950`), `fernandez2023stablesignature` (`10.1109/ICCV51070.2023.02053`), and `bui2025trustmark` (`10.1109/ICCV51701.2025.01731`), plus unverified `CVPRW.2026.00045` / `CVPR58902.2026.00941`; (d) author confirmation needed on 2026 preprints (`guo2026vanishing`, `qi2026editing`, `gu2026denoising`, `yang2026remtracenet`) and external JabRef check.
- **Status:** **`OPEN — AUTHOR CONFIRMATION`**.

### P15 — Author Metadata, Funding, COI, Ethics, CRediT & AI Declarations
- **Original Faculty Finding:** Missing corresponding author email/postal/phone, CRediT roles, funding, COI, ethics, AI disclosure.
- **Prior Revision Claim:** `RESOLVED_VERIFIED (AUTHOR_REQUIRED)` — placeholders preserved without fabrication.
- **Evidence & Targeted Verification:** `p05_p15_p18_wording_scan.json` confirms all `[Author confirmation required]` fields (`lines 870–877`) plus mononym `\author[1]{Asrar}` (`line 18`) remain properly marked and unfabricated.
- **Status:** **`OPEN — AUTHOR CONFIRMATION`**.

### P16 — Notation Standardization, Heading Mechanics & PGD/FGSM Verification
- **Original Faculty Finding:** Notation consistency (`\tau`, logit vs. prob, PGD restarts/iterations/alpha) and PGD-10 vs. FGSM clarity.
- **Prior Revision Claim:** `RESOLVED_VERIFIED` — cleaned LaTeX/notation and added FGSM `0.6120 / 0.7845` alongside PGD-10 `0/100`.
- **Evidence & Targeted Verification:** Live GPU PGD-10 (`P16_PGD_PROTOCOL_VERIFICATION.md`, `targeted_p16_pgd_fgsm.json`) confirms **`36/100` clean -> `0/100` evaded** across $\varepsilon \in \{0.5, 1.0, 2.0\}/255$ (`r=1`, `alpha=2.5*eps/10`). **However**, live GPU FGSM ($\varepsilon=1/255$, `te[:500]`) proves hardcoded `0.6120 / 0.7845` in Sec 5.8 (`line 672`) are ungrounded (`0.0128 / 0.6156` two-class; `0.5734 / 0.9939` pos-only gradient masking), and Goal G5 (`line 56`) falsely retains `"multi-restart"`.
- **Status:** **`PARTIALLY CLOSED`** *(PGD-10 verified exact; Sec 5.8 hardcoded FGSM & Goal G5 `multi-restart` must be fixed).*

### P17 — Figure Captions, Readability & Visual Accuracy
- **Original Faculty Finding:** Overlong captions, small labels, Figure 4.1 conflict, and Figure 3 display rights.
- **Prior Revision Claim:** `RESOLVED_ARTWORK (AUTHOR_RIGHTS)` — regenerated Figures 1, 2, 4–7 and upgraded `figure3.png` (`2250x1395`).
- **Evidence & Targeted Verification:** Visual inspection of `figure4.png` and `figure6.png` confirms clean typography and exact numeric match; **however**, `figure1.png` Box 1 explicitly contains the ungrounded **`0.8087`** error and must be regenerated before submission alongside author sign-off on Figure 3 COCO image rights.
- **Status:** **`OPEN — AUTHOR CONFIRMATION`**.

### P18 — Removal of Internal Project-Report Language
- **Original Faculty Finding:** Eliminate student-project phrasing and internal draft/missing-log narrative.
- **Prior Revision Claim:** `RESOLVED_VERIFIED`.
- **Evidence & Targeted Verification:** Almost all student/draft language removed, though three residual internal-history phrases remain on `lines 343` (`"archived results"`), `862` (`"Unlike earlier draft states..."`), and `865` (`"fully reconciled"`).
- **Status:** **`PARTIALLY CLOSED`** *(3 minor prose cleanups listed in handoff).*

### P19 — Standalone Conclusion vs. Detailed Findings
- **Original Faculty Finding:** Separate Discussion, Security Limitations, Conclusions, and Future Research.
- **Prior Revision Claim:** `RESOLVED_VERIFIED`.
- **Evidence & Targeted Verification:** Structure cleanly separates Sections 7.1–7.4 (`lines 849–869`); substantive conclusions remain aligned except downstream sync after P09/P10/P11/P16 text fixes (`line 860` near-duplicate `+0.0006` confirmed exact `+0.0005995`).
- **Status:** **`PARTIALLY CLOSED`** *(sync after P10/P11/P16 updates).*

### P20 — Final Supplementary Material, LaTeX Compile & Submission Package
- **Original Faculty Finding:** Prepare supplementary files, repository manifest, and final Elsevier CAS LaTeX build.
- **Prior Revision Claim:** `RESOLVED_PACKAGED (ENV_BLOCKED_TEX)` — packaged in `submission/cas_revised_v2/` without `pdflatex`.
- **Evidence & Targeted Verification:** By explicit directive of this pass, modifying `.tex`/`.bib`/figures or compiling final PDF/ZIP is **out of scope**. Complete pre-build checklist, TeX `longtable \endfirsthead` patch spec, author declaration items, and verification logs are delivered in `AUTHOR_INPUT_AND_FINAL_BUILD_HANDOFF.md`.
- **Status:** **`OUT OF SCOPE — FINAL BUILD/HANDOFF`**.

---

## 5. Summary Tally of P01–P20 Closure Statuses

- **`CLOSED — VERIFIED` (`4`):** `P01`, `P04`, `P08`, `P12`
- **`CLOSED — TARGETED RERUN` (`1`):** `P07`
- **`PARTIALLY CLOSED` (`8`):** `P02`, `P06`, `P10`, `P11`, `P13`, `P16`, `P18`, `P19` *(all experimental metrics reproduced, awaiting targeted `.tex`/`.bib` text edits forbidden in this read/verify-only pass)*
- **`OPEN — SCIENTIFIC LIMITATION` (`1`):** `P09` *(true matched-single confounding `0.5747` verified + Table 1/Fig 1 overclaims caught)*
- **`OPEN — AUTHOR CONFIRMATION` (`5`):** `P03`, `P05`, `P14`, `P15`, `P17` *(author declarations, name/contact/CRediT, image rights, 2026 preprint/text sign-offs)*
- **`OUT OF SCOPE — FINAL BUILD/HANDOFF` (`1`):** `P20` *(final CAS build & submission ZIP)*

Total: **`4 + 1 + 8 + 1 + 5 + 1 = 20`** points (**P01–P20** 100% accounted for).
