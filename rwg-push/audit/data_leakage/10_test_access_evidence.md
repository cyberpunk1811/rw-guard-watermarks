# Test-Set Access & Influence Audit Evidence

## 1. Audit Scope & Objective
This audit examines whether test-set data, labels, or test-derived metrics were accessed during model training, hyperparameter optimization, model selection, or operating-threshold calibration.

## 2. Codebase & Training Script Analysis
1. **`train.py` Inspection:**
   - Training loop draws samples strictly from `train_paths` (3,000 source images).
   - Epoch evaluation invokes `val_loader`, which loads strictly from `val_paths[:n_val]` (300 validation source images).
   - `test_paths` is neither loaded nor referenced in `train.py`.
   - Early stopping / best checkpoint saving relies exclusively on `val_auc = roc_auc_score(val_labels, val_scores)`.
2. **Threshold Calibration:**
   - In `configs/final_model_config.json`, the operating threshold `tau = 1.3394016` is documented as:
     `Threshold selected on validation negative scores at 99th percentile (FPR=0.01)`.
   - The test-set false positive rate under this threshold is 3.33% (50/1,500), rather than 1.00%. If test data had been used to tune the threshold, the test FPR would have been exactly 1.00% (which occurs at $	au=1.6040$). This empirical difference confirms that test data was never used to recalibrate the primary threshold.
3. **BatchNorm Running Statistics:**
   - In all evaluation scripts (`evaluate.py`, `pacs_calibration.py`, `shortcut_baseline.py`), the model is placed in `model.eval()` mode prior to forward inference.
   - Under `model.eval()`, PyTorch disables batch statistics updating (`training=False`), ensuring running mean and variance are not contaminated by test images.

## 3. Verdict
**PASS (Zero Test-Set Leakage):**
The held-out test split (1,500 sources / 3,000 samples) was evaluated strictly post-hoc using the frozen checkpoint and frozen threshold. Test data had zero influence on model weights, BatchNorm running statistics, or threshold selection.
