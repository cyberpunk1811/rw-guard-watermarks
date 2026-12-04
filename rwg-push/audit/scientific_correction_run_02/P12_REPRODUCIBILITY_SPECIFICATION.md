# P12 Reproducibility & Implementation Specification

Every specification below was directly verified against the active implementation source files in `d:\projects\rwg-push\rewm\`, `d:\projects\rwg-push\train.py`, `d:\projects\rwg-push\evaluate.py`, and `d:\projects\rwg-push\matched_controls.py` / `shortcut_baseline.py` / `bootstrap_ci.py` / `pacs_calibration.py`.

---

## 1. Exact Input Preprocessing & Normalization (`rewm/data.py`, `rewm/model.py`)

- **Color space & range (`rewm/data.py`):** OpenCV `cv2.imread` -> `BGR2RGB` (`uint8` in `[0, 255]`). During PyTorch tensor conversion: `torch.from_numpy(img.transpose(2, 0, 1)).float() / 255.0`, producing float tensor $X \in [0, 1]^{B \times 3 \times H \times W}$.
- **No ImageNet mean/std normalization:** Unlike earlier erroneous audit files (`audit/data_leakage/08_preprocessing_provenance.csv`), `ForensicNet` does **not** subtract ImageNet mean or divide by ImageNet std.
- **HighPass scaling (`rewm/model.py` lines 44–45):** Inside `HighPass.forward(x)`, $x \in [0, 1]$ is rescaled by $255.0$ (`x = x * 255.0`) before 2D convolution.

---

## 2. Exact `HighPass` Filter Bank & `ForensicNet` Architecture (`rewm/model.py`)

- **Filter Bank (`HighPass`, lines 32–47):** Fixed, non-trainable (`register_buffer('w', ...)`, `0` learnable parameters), applied **independently per RGB channel** via `padding=2`, producing `9` feature channels (`3` filters $\times$ `3` RGB channels):
  1. **5x5 KV residual kernel (`kv / 12.0`):**
     $$\frac{1}{12}\begin{bmatrix}-1 & 2 & -2 & 2 & -1 \\ 2 & -6 & 8 & -6 & 2 \\ -2 & 8 & -12 & 8 & -2 \\ 2 & -6 & 8 & -6 & 2 \\ -1 & 2 & -2 & 2 & -1\end{bmatrix}$$
  2. **Horizontal 2nd-order difference (`hz` embedded at row index 2, cols 1:4 of a `5x5` zero kernel):** `[0, 1, -2, 1, 0]` on middle row.
  3. **Vertical 2nd-order difference (`hz.t()` embedded at col index 2, rows 1:4):** transpose of `hz`.
  *(Note: there is **no** diagonal filter and there are **not** 30 SRM filters; earlier audit documents claiming 30 SRM filters or diagonal kernels were factually false.)*
- **Normalization & Stem (`ForensicNet`, line 56, `width=32`):**
  - `BatchNorm2d(9)` on the 9-channel HighPass output
  - `_conv_bn(9, 32, stride=1)`: `Conv2d(9, 32, 3, 1, 1, bias=False)` -> `BatchNorm2d(32)` -> `ReLU`
  - `_conv_bn(32, 32, stride=1)`: `Conv2d(32, 32, 3, 1, 1, bias=False)` -> `BatchNorm2d(32)` -> `ReLU`
- **Four Residual Stages (`ResBlock`, lines 19–29, 62–63):**
  Each `ResBlock(cin, cout, stride=2)` uses `Conv3x3(cin->cout, s=2, p=1, no bias) + BN + ReLU` -> `Conv3x3(cout->cout, s=1, p=1, no bias) + BN`, added to `Conv1x1(cin->cout, s=2, no bias) + BN` projection, followed by `ReLU`:
  - Stage 1: `32 -> 64`, stride `2` (spatial $/2$)
  - Stage 2: `64 -> 128`, stride `2` (spatial $/4$)
  - Stage 3: `128 -> 256`, stride `2` (spatial $/8$)
  - Stage 4: `256 -> 256`, stride `2` (spatial $/16$; e.g. $256\times 256 \to 16\times 16$, $128\times 128 \to 8\times 8$, non-multiples of 16 yield `ceil(H/16) x ceil(W/16)` because PyTorch `padding=1, stride=2` on $3\times 3$ conv outputs $\lfloor (H+1)/2 \rfloor$).
- **Resolution-Agnostic Pooling & Classification Head (lines 64–70):**
  - Concatenate `GlobalAvgPool` (`mean(dim=(2,3))`, 256-d) and `GlobalMaxPool` (`amax(dim=(2,3))`, 256-d) $\to$ **512-dimensional vector**.
  - `Dropout(p=0.2)` $\to$ `Linear(512, 1)` $\to$ scalar raw **logit** $s(X) \in \mathbb{R}$.
  - **Total parameters verified via `sum(p.numel())`:** **`2,466,099`** (all trainable; `HighPass.w` is a registered buffer).
  - *Ablation architectures (`rewm/model.py`, `rewm/srnet.py`):* `forensic_nohp` (`2,464,359`), `SimpleClassifier` (`979,489`, GAP-only `256 -> 1`), `TVResNet18` (`11,169,345`, `(x-0.5)*2.0` input, stride-1 `3x3` conv1, no maxpool), `SRNet` (`9,625,377`, `(x-0.5)*2.0` by default).

---

## 3. Watermark Schemes & Exact Parameters (`rewm/watermarks.py`)

- **Payload length (`NBITS`):** **`32` random binary bits** (`rng.integers(0, 2, NBITS)`), with key sampled uniformly as 32-bit integer `int(rng.integers(0, 2**31 - 1))`. *(Warning: `results/attack_outcomes/recovery_criteria.json` erroneously prints `"message_length_bits": 64`; actual code uses `NBITS=32`.)*
- **Luminance embedding:** `_LUMA = [0.299, 0.587, 0.114]` (`_y_delta` converts to luma, adds $\Delta Y$ equally across R, G, B channels, clips to `[0, 255]`, `rint` $\to$ `uint8`).
- **Seven Classical Schemes & `STRENGTH_RANGE` (sampled Uniform per embed call):**
  1. `dct_qim`: `(18.0, 32.0)` — `8x8` block DCT QIM on coefficients `(3,4), (4,3), (2,5)` with repetition.
  2. `dwt_qim`: `(14.0, 26.0)` — 1-level Haar DWT (`HH` / `HL` / `LH` average quantization).
  3. `ss_spatial`: `(2.0, 4.0)` — 2D block normalized pseudo-random pattern added in spatial luma.
  4. `fft_ring`: `(10.0, 22.0)` — Hermitian-symmetric upper-half FFT radial annular band modulation ($r \in [0.18, 0.38]$).
  5. `nmp_freq`: `(24.0, 42.0)` — Neural-mimicking multi-band (`8x8` DCT middle-band spread-spectrum).
  6. `svd_qim`: `(22.0, 36.0)` — `8x8` block SVD, largest singular value $\sigma_0$ QIM-quantized.
  7. `dct_svd`: `(22.0, 36.0)` — `8x8` block DCT followed by `4x4` / block SVD singular value QIM-quantization.

---

## 4. Dataset Split, Negative Composition & Sampling (`rewm/data.py`)

- **MS-COCO `val2017` Deterministic Partition (`split_paths(paths, seed=0, fractions=(0.6, 0.1, 0.3))`):**
  Sorted filename list shuffled with `np.random.default_rng(0)` $\to$ `3,000` train (`tr`), `500` validation (`va`), `1,500` held-out test (`te`).
  - Active validation calibration/checkpoint-selection slice: first `300` validation sources (`va[:300]`, `600` derived samples).
- **Exact Sample Construction (`ReWMDataset`, lines 98–149):**
  - Even index `idx % 2 == 0` $\implies y = 0$ (negative): **50% clean unwatermarked** (`rng.random() < 0.5`) and **50% singly watermarked** (`embed_random` with uniformly chosen victim scheme). *Resulting primary test (`n=3,000`, `seed=777`) negative composition: `762` clean (`50.8%`) + `738` single (`49.2%`).*
  - Odd index `idx % 2 == 1` $\implies y = 1$ (positive): victim scheme $\to$ attacker scheme sequential `embed_random` across all $7 \times 7 = 49$ ordered scheme pairs.
  - Benign transforms (`benign_p = 0.5` by default): `none`, `jpeg95`, `jpeg85`, `jpeg75`, `noise1`, `noise2`, `blur0.5`, `bright`, `jpeg85+noise1`, `blur0.5+jpeg85`, `bright+jpeg85`.
  - **Resizing & cropping (`load_image`):** Short-side bicubic scaling (`round(h * size / min(h,w))`) followed by random crop (`crop=128` during training, optional h-flip) or deterministic center crop (`size`, e.g., `256` at eval).
- **Important Sampler Seed Distinction:**
  - `train.py` uses `ds_va = ReWMDataset(va_paths[:300], ..., seed=123)` during training epochs $\to$ Checkpoint Ep 14 achieves **`val_auc = 0.848256`**.
  - `scripts/freeze_primary_model.py` (and `evaluate.py`) evaluates `ds_va = ReWMDataset(va_paths[:300], ..., seed=777)` $\to$ Same checkpoint achieves **`val_auc = 0.856689`**, yielding frozen $\tau = 1.3394016$.

---

## 5. Exact Thresholding, Inequality & Statistical Definitions (`rewm/metrics.py`, `rewm/outcomes.py`, `bootstrap_ci.py`)

- **Calibration & Inference Inequality:** Both `tpr_at_fpr` and `rates_at` use **strict inequality `score > thr`** (`(s > thr).mean()`), **not `>=`**. *(Manuscript Algorithm 2 must specify `s(X) > tau` on the logit scale; sigmoid output $p = \sigma(s)$ should be described as an uncalibrated score unless domain-calibrated.)*
- **Empirical `threshold_at_fpr(neg_scores, fpr=0.01)`:** Sorts `neg_scores` ascending, allows $k = \lfloor 0.01 \cdot N_{\mathrm{neg}} \rfloor$ negatives strictly above the threshold, returns `neg[N_neg - k - 1]` (so for $N_{\mathrm{neg}}=1500, k=15$, returns `neg[1484] = 1.6036758422851562`; using `>` flags `15/1500 = 1.000%` FP and `118/1500 = 7.867%` TP; `>=` would flag `16/1500 = 1.067%` FP).
- **ROC-AUC Formula (`rewm/metrics.py` lines 4–11):** Exact Mann-Whitney U statistic with average tie handling (`np.unique(..., return_counts=True)`).
- **Collision Recovery Criteria (`rewm/outcomes.py` lines 16–39):** `DEFAULT_BITACC_THRESHOLD = 0.75` over `32` bits: `bit_acc = mean((scores > 0).astype(int) == target_bits)` (note non-strict `>= 0.75` for outcome classification).
- **Source-Grouped Bootstrap (`bootstrap_ci.py` lines 23–87):** Pairs positive/negative samples sharing `source_id` (`i // 2`), draws `n_bootstraps = 2000` source clusters with replacement (`rng = np.random.default_rng(42)`), computes equal-tailed **95% percentile CIs** `[2.5th, 97.5th percentile]`.
- **Training Hyperparameters (`train.py` lines 88–138):** `AdamW(lr=1e-3, weight_decay=1e-4)`, `OneCycleLR(max_lr=1e-3, total_steps=epochs * len(dl_tr))`, `BCEWithLogitsLoss`, `epochs=15` (`10` for architecture ablations, `1` for `smoke_srnet`), `bs=32`, `repeat=4` (`3,000 * 2 * 4 = 24,000` training samples/epoch).
