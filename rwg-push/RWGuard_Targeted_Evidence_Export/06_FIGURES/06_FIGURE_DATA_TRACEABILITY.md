# Task 6 — Figure Asset Provenance & Data Traceability

## 1. Per-Figure Traceability Table (Figures 1–7)

| Figure | Purpose | Primary Revised Asset (`cas_revised_v2`) | Generation Script | Underlying Data Source | Verification Note |
|---|---|---|---|---|---|
| Figure 1 | ForensicNet architectural & pipeline schematic | `figure1.{pdf,png}` | `generate_revised_figures.py` (`make_figure1`) | `checkpoints/final/rwguard_final_7scheme.pt` (2,466,099 params) + schematic | **DEFECT FLAGGED**: Line 81 hardcodes `(AUC 0.7276 / 0.8087)` vs verified `0.5747` / `0.7296` in `audit/matched_controls_results.json`. |
| Figure 2 | Disjoint MS-COCO split & leakage-isolation protocol | `figure2.{pdf,png}` | `generate_revised_figures.py` (`make_figure2`) | `audit/data_leakage/07_split_integrity_report.json` | Schematic diagram (`3,000/500/1,500`, PACS `200/dom`). |
| Figure 3 | Qualitative sequential collision & 12x residual grid | `figure3.png` | `sanity_check.py` (lines 57–70) | COCO image `000000000139.jpg` (`256px`), `seed=0` | Byte-for-byte identical copy of `sanity/example.png`. |
| Figure 4 | 15-epoch convergence across seeds 0, 1, 2 | `figure4.{pdf,png}` | `generate_revised_figures.py` (`make_figure4`) | `runs/seed{0,1,2}/history.json` | Exact match to archived JSON curves (`seed0` Ep 13 `val_auc=0.8404`). |
| Figure 5 | Resolution generalization (`128px`–`1024px`) & tau shift | `figure5.{pdf,png}` | `generate_revised_figures.py` (`make_figure5`) | `results/final_primary/resolution_results.json` | Exact match; clearly annotates `n=1,500` (`128–512px`) vs `n=200` (`1024px`). |
| Figure 6 | PACS cross-domain AUC & fixed-threshold calibration | `figure6.{pdf,png}` | `generate_revised_figures.py` (`make_figure6`) | `results/final_primary/pacs_results.json` | Exact match (`200` sources / `400` samples per domain). |
| Figure 7 | White-box PGD-10 evasion vs undefended primary model | `figure7.{pdf,png}` | `generate_revised_figures.py` (`make_figure7`) | `results/final_primary/adversarial_results.json` | Exact match (`clean 36.0%`, `0.5/1.0/2.0` -> `0.0%` + mean logits). |