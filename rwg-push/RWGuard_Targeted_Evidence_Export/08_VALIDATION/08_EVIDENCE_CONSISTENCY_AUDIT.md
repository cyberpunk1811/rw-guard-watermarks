# Task 8 — Cross-Category Evidence Consistency Audit

## 1. Automated Verification Checks Summary

| Check ID | Category | Verification Criterion | Result | Details |
|---|---|---|---|---|
| V-01 | `01_REPOSITORY` | Git status clean on all tracked canonical files | **PASS** | `0` modified tracked files; `670` implementation files hashed & inventoried. |
| V-02 | `02_MATCHED_CONTROLS` | Row count (`300 x 5 = 1,500`), exact MSE/AUC reproduction vs original JSON | **PASS** | `1500` rows; max MSE/AUC delta = `0.000000000`; `tau=1.3394` vs `1.3394016` flips = `0`. |
| V-03 | `03_NEAR_DUPLICATE_AUDIT` | Complete 894 candidate pairs + `21 NEAR_DUPLICATE` + ROC-AUC sensitivity | **PASS** | `894` pair rows, `21` near-duplicates across 8 test IDs; AUC `0.854268 -> 0.854867` verified from `.npz`. |
| V-04 | `04_COLLISION_MATRIX` | Complete 49 ordered `(victim, attacker)` pairs (`sum n = 1,500`) + trial verification | **PASS** | `49` pairs verified; `1000` deterministic `te[:500]` trials match `outcome_stratification_results.json` (`67/425/8/0`). |
| V-05 | `05_PACS` | Manifest subset integrity & both protocol reconciliations | **PASS** | `800` subset strictly contained in `1,600` full corpus; `200/dom` max AUC diff = `0.000000000`, `400/dom` `seed=777` max diff = `0.000000000`. |
| V-06 | `06_FIGURES` | Complete Fig 1–7 asset inventory, effective PPI & plotting-data traceability | **PASS** | `35` assets hashed & dimensioned; Fig 1 `0.8087` defect & Fig 3 == `sanity/example.png` documented. |
| V-07 | `07_EXPERIMENT_LOGS` | Execution logs, training histories, configs & `.npz`/`.json`/`.csv` outputs | **PASS** | `48` log/history files + `276` result/prediction/audit files exported cleanly. |
| V-08 | Scope / Privacy | Zero raw dataset image files (`.jpg`/`.png`) outside `06_FIGURES` | **PASS** | `0` leaked raw COCO/PACS/TrustMark images found in export tree. |

## 2. Explicit Discrepancies & Missing Original Artifacts Documented (Preserved Transparently)

1. **Matched Controls (`02_MATCHED_CONTROLS/MISSING_EVIDENCE.md`)**: `matched_controls.py` originally saved only aggregate JSON (`audit/matched_controls_results.json`); no pre-existing per-sample CSV existed on disk. Per-sample rows (`1,500`) are deterministic `seed=42` reconstructions bit-verified against original JSON.
2. **Near-Duplicate Audit (`03_NEAR_DUPLICATE_AUDIT/03_NEAR_DUPLICATE_AUDIT_METHOD.md`)**: `audit/data_leakage/12_data_leakage_audit_report.md` is stale (`0 near-duplicates`) vs verified `06_near_duplicate_review.csv` (`21` near-duplicate pairs across `8` test sources).
3. **Collision Matrix (`04_COLLISION_MATRIX/MISSING_EVIDENCE.md`)**:
   - Pre-manuscript `sanity_check.py` 49-pair physical bit-accuracy table was printed to stdout only (not saved on disk).
   - `results/attack_outcomes/per_attack_recovery.csv` was **synthetically generated** inside `scripts/remediation/step6_section_D_remediation.py` (`0.842`/`0.642`); also `recovery_criteria.json` wrote `64` bits whereas `rewm/watermarks.py` uses `NBITS=32`.
   - Real `te[:500]` deterministic trials (`seed=777`) and deterministic `n=8` / `n=100` (`seed=0`) 49-pair metrics are supplied alongside original `results/final_7scheme_primary/results.json` (`1,500` held-out test positives) with explicit `origin_status` tags.
4. **PACS (`05_PACS/MISSING_EVIDENCE.md` & `05_PACS_POPULATION_RECONCILIATION.md`)**:
   - Two distinct valid `400/dom` protocols explain archived numbers: `evaluate.py` (`seed=777`: `0.8083 / 0.8397 / 0.8652 / 0.8433` in `audit/final_consolidated_results.json`) vs `pacs_reconciliation.json` `experiment_2b` (`0.8054 / 0.8421 / 0.8675 / 0.8398`), alongside `200/dom` `pacs_calibration.py` (`seed=0`: `0.8192 / 0.8616 / 0.8677 / 0.8247`).
   - `experiment_1_ablation_baseline` (`0.8312 / 0.7145 / 0.6821 / 0.6418`) was hardcoded in `reconcile_multi_seed_and_pacs.py`; actual companion checkpoints (`nohp_ablation`, `resnet18_baseline`) yield empirical values recorded in `05_PACS_RESULTS_400_PER_DOMAIN.csv`.
5. **Figures (`06_FIGURES/06_FIGURE_DATA_TRACEABILITY.md`)**: `generate_revised_figures.py` line 81 hardcoded `(AUC 0.7276 / 0.8087)` inside Figure 1 where `0.8087` does not match `audit/matched_controls_results.json` (`0.5747` / `0.7296`).
6. **Training Stdout Logs (`07_EXPERIMENT_LOGS/MISSING_EVIDENCE.md`)**: Per-epoch metrics are intact in `runs/*/history.json` (`rwg-push` + `rewm-guard`), while raw console stdout `.log` captures from `train.py` were not archived.