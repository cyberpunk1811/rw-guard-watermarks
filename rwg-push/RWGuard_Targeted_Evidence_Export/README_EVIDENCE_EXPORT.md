# RW-Guard Targeted Experimental Evidence Export

- **Authoritative Repository**: `d:\projects\primary_workspace` (branch `amendment/manuscript-final`, HEAD `729e57c901b2dbd0e3dc27793a8da5b6c1556082`)
- **Primary Checkpoint**: `checkpoints/final/rwguard_final_7scheme.pt` (SHA-256: `37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573`)
- **Purpose**: Read-only recovery, deterministic verification, and structured export of RW-Guard experimental artifacts across 7 evidence categories plus cross-category consistency validation.

## Export Contents

- `01_REPOSITORY/` — Source snapshot (`670` files), SHA-256 inventory (`01_REPOSITORY_FILE_INVENTORY.csv`), Git/environment/checkpoint provenance (`01_REPOSITORY_PROVENANCE.md`), and external `generate_revised_figures.py` snapshot.
- `02_MATCHED_CONTROLS/` — Original scripts, configs, JSONs, deterministic `1,500`-row per-sample verification (`02_MATCHED_CONTROLS_PER_SAMPLE.csv`), `02_MATCHED_CONTROLS_SUMMARY.csv`, method docs, and `MISSING_EVIDENCE.md`.
- `03_NEAR_DUPLICATE_AUDIT/` — Original scripts, hash/SSIM parameters, all `894` candidate pairs (`03_NEAR_DUPLICATE_PAIR_RECORDS.csv`), `03_DUPLICATE_AUDIT_SUMMARY.csv`, `.npz`-verified ROC-AUC sensitivity (`03_NEAR_DUPLICATE_SENSITIVITY.csv`), and reconciliation of stale report contradiction.
- `04_COLLISION_MATRIX/` — Complete `49`-pair matrix (`04_COLLISION_MATRIX_49_PAIRS.csv`), `1,000`-row genuine `te[:500]` trial verification (`04_COLLISION_MATRIX_TRIAL_LEVEL.csv`), rationale, and `MISSING_EVIDENCE.md` flagging synthetic `per_attack_recovery.csv`.
- `05_PACS/` — Exact `200/dom` (`800` sources) and `400/dom` (`1,600` sources) manifests, original + rerun results across `seed=0` / `seed=777` / companion ablations, reconciliation markdown, and `MISSING_EVIDENCE.md`.
- `06_FIGURES/` — Assets, scripts, and extracted plotting JSON/CSV slices for Figures 1–7 + ROC, `06_FIGURE_ASSET_INVENTORY.csv`, and `06_FIGURE_DATA_TRACEABILITY.md`.
- `07_EXPERIMENT_LOGS/` — All archived logs, `history.json` epoch histories, run configs, prediction `.npz`/`.csv` files, and `audit/` / `results/` outputs (`07_EXPERIMENT_LOG_REGISTER.csv`, `07_SUPPLEMENTARY_FILE_INVENTORY.csv`, `MISSING_EVIDENCE.md`).
- `08_VALIDATION/` — `08_EVIDENCE_CONSISTENCY_AUDIT.md` automated verification summary.
- `OUTPUT_SHA256SUMS.txt` — Cryptographic SHA-256 manifest for every exported file.

## Provenance Tag Convention

- `ORIGINAL_*`: Copied directly from archived files without modification.
- `RECOMPUTED_*`: Deterministic recomputation executed against frozen original weights/code/datasets to recover per-sample/per-trial telemetry where original runs saved only aggregates (exact match verified programmatically).
- `SYNTHETIC_PLACEHOLDER_*` / `HARDCODED_*`: Historical repository artifacts audited and explicitly flagged as synthetic or unverified.