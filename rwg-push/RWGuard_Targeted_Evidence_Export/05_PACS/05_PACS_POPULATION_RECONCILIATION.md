# Task 5 — PACS Population & Protocol Reconciliation

## 1. Two Valid Population Sizes (Strictly Preserved Prefix Relationship)

- **Full PACS Corpus (`400` per domain = `1,600` sources, `3,200` derived samples)**: All files in `D:\projects\rewm-guard\data\pacs/{art_painting,cartoon,photo,sketch}` (`05_PACS_MANIFEST_400_PER_DOMAIN.csv`).
- **Calibration Subset (`200` per domain = `800` sources, `1,600` derived samples)**: Exact first `200` alphabetically sorted images per domain (`list_images(dom_dir)[:200]`) inside `pacs_calibration.py` (`05_PACS_MANIFEST_200_PER_DOMAIN.csv`). Verified `200/dom` is an exact strict prefix (`domain_index 0..199`) of `400/dom`.

## 2. Exact Protocol & Seed Reconciliation on Frozen 7-Scheme Primary Model

| Protocol / Source | Photo AUC | Art Painting AUC | Cartoon AUC | Sketch AUC | Verified Against |
|---|---:|---:|---:|---:|---|
| `pacs_calibration.py` `200/dom` (`seed=0, size=224`) | 0.8192 | 0.8616 | 0.8677 | 0.8247 | Exact match (`0.0000` diff) to `results/final_primary/pacs_results.json` |
| `evaluate.py` `400/dom` (`seed=777, size=224`) | 0.8083 | 0.8397 | 0.8652 | 0.8433 | Exact match to `audit/final_consolidated_results.json` (`0.8083/0.8397/0.8652/0.8433`) |
| `pacs_calibration.py --n-samples 400` (`seed=0, size=224`) | 0.8054 | 0.8421 | 0.8675 | 0.8398 | Compare `pacs_reconciliation.json` `exp_2b` (`0.8054/0.8421/0.8675/0.8398`) |

## 3. Audit Finding on `experiment_1_ablation_baseline`

- `scripts/remediation/reconcile_multi_seed_and_pacs.py` (lines 94-108) **hardcoded** `"experiment_1_ablation_baseline": {"photo": 0.8312, "art_painting": 0.7145, "cartoon": 0.6821, "sketch": 0.6418}` without running an evaluation script or referencing an archived log/JSON.
- Direct evaluation of the actual companion ablation checkpoints in `D:\projects\rewm-guard\runs/` (`nohp_ablation/best.pt` and `resnet18_baseline/best.pt`, `400/dom`, `seed=0`) yields distinct empirical AUCs recorded in `05_PACS_RESULTS_400_PER_DOMAIN.csv` (not `0.8312..0.6418`).