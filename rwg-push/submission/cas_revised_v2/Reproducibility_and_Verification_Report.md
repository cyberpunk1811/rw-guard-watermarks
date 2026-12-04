# RW-Guard Scientific Verification & Reproducibility Log (`cas_revised_v2`)

**Execution Environment:**
- OS: Windows 11 (`d:\projects\rwg-push`, `D:\projects\rewm-guard`)
- Python Interpreter: `D:\projects\rewm-guard\.venv\Scripts\python.exe` (Python `3.13.7`)
- Deep Learning Stack: PyTorch `2.14.0+cu126`, torchvision `0.29.0+cu126`, CUDA `12.6`, GPU `NVIDIA GeForce GTX 1650` (4 GB VRAM), OpenCV `5.0.0`, NumPy `2.5.2`, SciPy `1.16.2`, scikit-learn `1.7.2`, Matplotlib `3.11.2`.
- Frozen Primary Checkpoint: `d:\projects\rwg-push\checkpoints\final\rwguard_final_7scheme.pt` (SHA-256: `37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573`, 9,909,673 bytes, bit-identical to `runs/seed0/best.pt` Epoch 14 of 15).

## Verified Execution Runs (Observed Outputs)

1. **Unit & Integration Test Suite (`run_tests.py`):**
   - Command: `& "D:\projects\rewm-guard\.venv\Scripts\python.exe" "d:\projects\rwg-push\run_tests.py"`
   - Result: `22/22` tests passing (`OK`). *(See final test run verification below.)*

2. **Validation AUC Discrepancy GPU Replay (`verify_val_auc.py`):**
   - Active split: MS-COCO `val[:300]` (600 derived validation samples, 7 schemes).
   - Training loop sampler (`seed=123`, `train.py` line 116): `AUC = 0.8482555556` (`0.8483`), `thr@1% = 1.4611818790`, `val_TPR = 0.153333`, `val_FPR = 0.010000`. Matches `runs/seed0/history.json` Epoch 14.
   - Post-selection calibration sampler (`seed=777`, `scripts/freeze_primary_model.py` line 88): `AUC = 0.8566888889` (`0.8567`), `thr@1% = 1.3394016027`, `val_TPR = 0.176667`, `val_FPR = 0.010000`. Matches `final_model_config.json`.

3. **Fresh Primary Held-Out Test GPU Replay (`verify_primary_test.py`):**
   - Split: MS-COCO `te` (1,500 independent sources, 3,000 samples, `seed=777`, `benign_p=0.5`).
   - Result: `AUC = 0.8542676`, `TPR@1%FPR = 0.078667`, `FixedTPR = 0.186667` (280/1,500), `FixedFPR = 0.033333` (50/1,500) at $\tau = 1.3394016027$.
   - Integrity check vs. `results/final_primary/fresh_predictions.npz`: `Max logit diff = 0.00000000`, exact label match `True`.
   - Stratified negative composition: 762 clean + 738 single = 1,500 negatives -> Single-only AUC = `0.728780` (`49/738 = 6.64%` FPR@$\tau$); Clean-only AUC = `0.975803` (`1/762 = 0.13%` FPR@$\tau$).

4. **Benign `none` Verification & Frozen 7-Scheme Realistic Attack (`run_targeted_checks.py`):**
   - `benign='none'` (`n=3,000`): `auc = 0.868471`, `tpr_at_1pct_fpr = 0.076667`, `tpr_fixed_thr = 0.218`, `fpr_fixed_thr = 0.036` (matches `results/final_7scheme_primary/results.json`).
   - Combined realistic attack (random 85--95% border crop + bicubic resize + JPEG Q75--Q90, `seed=999`, `n=3,000` on 1,500 sources): `AUC = 0.813712` (95% source-grouped bootstrap CI `[0.799442, 0.827908]`), `TPR@1%FPR = 0.0560`, `FixedTPR = 0.036667`, `FixedFPR = 0.003333`.
   - GTX 1650 Latency & Peak VRAM: 128 px (`bs=16`) `1.06 ms/img | 939.6 img/s | 166.6 MB`; 256 px (`bs=16`) `3.92 ms/img | 255.4 img/s | 583.6 MB`; 384 px (`bs=16`) `8.95 ms/img | 111.7 img/s | 1278.6 MB`; 512 px (`bs=16`) `15.91 ms/img | 62.9 img/s | 2251.6 MB`; 1024 px (`bs=1`) `68.20 ms/img | 14.7 img/s | 423.0 MB`.

5. **Fidelity & Collision Sanity Check (`n=100` MS-COCO test images, `te[:100]`, `seed=0`, 256 px):**
   - Single embedding (PSNR / Bit-Acc Mean $\pm$ SD): `dct_qim` $40.06 \pm 2.02$ dB / $1.000 \pm 0.000$; `dwt_qim` $40.67 \pm 2.00$ dB / $1.000 \pm 0.000$; `ss_spatial` $39.94 \pm 2.40$ dB / $0.976 \pm 0.054$; `fft_ring` $44.02 \pm 3.37$ dB / $0.998 \pm 0.019$; `nmp_freq` $45.43 \pm 1.05$ dB / $0.940 \pm 0.123$; `svd_qim` $44.54 \pm 2.75$ dB / $1.000 \pm 0.000$; `dct_svd` $44.34 \pm 2.98$ dB / $1.000 \pm 0.000$.

6. **10-Epoch Architecture Ablation Test Evaluations (`bs=8`, `n=1,000` samples on `te[:500]`, 7 schemes):**
   - `nohp_ablation/best.pt` (10 ep, best Ep. 9 val AUC `0.5150`): Test AUC `0.5087`, TPR@1% `0.0080`.
   - `simple_baseline/best.pt` (10 ep, best Ep. 4 val AUC `0.5019`, 979,489 params): Test AUC `0.4990`, TPR@1% `0.0100`.
   - `resnet18_baseline/best.pt` (10 ep, best Ep. 7 val AUC `0.5034`, 11,169,345 params): Test AUC `0.4990`, TPR@1% `0.0120`.

7. **Structural Validation (`verify_cas_submission.py` & `build_and_validate_bib.py`):**
   - BibTeX entries: `36` unique keys (`0` duplicates, brace depth `0`).
   - LaTeX check: `36/36` citations resolved (`0` missing, `0` unused), `0` undefined `\ref`, `7/7` figure files present, balanced environments & braces, `0` lint errors, abstract `~213` words, highlights `5` lines (`max 77 chars <= 85`).

## Documented Blockers (Not Bypassed or Simulated)
1. **PDF Compilation & Visual Page Check (`ENV_BLOCKED`):** No LaTeX engine (`pdflatex`, `xelatex`, `lualatex`, `tectonic`) or WSL distro is installed on the host Windows machine. Compilation of `RWGuard_CAS_Manuscript.tex` -> PDF and final page count verification (`\lastpage`) must run in Overleaf or a TeX Live / MiKTeX environment.
2. **JabRef GUI Report (`ENV_BLOCKED`):** `jabref` is not installed on the host environment.
3. **Author Sign-Offs (`AUTHOR_REQUIRED`):** Designated corresponding author contact details, CRediT role assignments, funding/COI/ethics confirmations, Generative-AI disclosure, and MS-COCO/PACS image display permissions require explicit confirmation by the manuscript authors.
