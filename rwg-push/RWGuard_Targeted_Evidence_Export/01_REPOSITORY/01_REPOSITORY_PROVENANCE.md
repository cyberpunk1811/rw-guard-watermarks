# Task 1 — RW-Guard Implementation Repository Provenance

## 1. Authoritative Summary Table

| Field | Recorded value |
|---|---|
| Authoritative implementation path | `d:\projects\rwg-push` |
| Companion working copy (non-Git, datasets + ablation runs) | `D:\projects\rewm-guard` |
| Git remote URL (`origin`) | `https://github.com/Advaith2380/rw-guard-watermarks.git` |
| Active branch | `amendment/manuscript-final` |
| Current commit SHA | `729e57c901b2dbd0e3dc27793a8da5b6c1556082` |
| Commit date & message | `729e57c901b2dbd0e3dc27793a8da5b6c1556082 | 2026-11-07 18:44:50 +0530 | Advaith2380 <advaithvr13@gmail.com> | feat(final): complete final execution order for manuscript, numerical reconciliation, and definitive submission package` |
| Working tree status (`git status --porcelain=v1`) | Clean for all tracked files (`0` modified/deleted tracked paths); untracked items listed below |
| Repository tags / submodules | Tags: `None` ; Submodules: `None` |
| Python / PyTorch / CUDA versions | Python `3.13.7` (`D:\projects\rewm-guard\.venv\Scripts\python.exe`), PyTorch `2.14.0+cu126`, CUDA `12.6`, NumPy `2.5.2`, SciPy `1.16.2`, GPU: `NVIDIA GeForce GTX 1650` |
| Final seven-scheme checkpoint path & hash | `checkpoints/final/rwguard_final_7scheme.pt` (`9909673` bytes, SHA-256: `37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573`) |
| Primary files exported (`01_REPOSITORY_FILE_INVENTORY.csv`) | `670` files copied cleanly into `source_repository/` |
| Non-image exclusions (`.pt`, `.zip`, `.docx`, `.pdf`, `.npz`, `.png/.jpg`, prior audit scratch, `.git`) | Documented in Section 5 below (images/npz exported under `06_FIGURES` & `07_EXPERIMENT_LOGS`) |
| Raw third-party image datasets (`data/coco`, `data/pacs`, `data/trustmark_cache`) | Excluded cleanly per prompt rules (`0` raw dataset images exported) |

## 2. Raw Git Inspection Output

```text
# git remote -v
origin	https://github.com/Advaith2380/rw-guard-watermarks.git (fetch)
origin	https://github.com/Advaith2380/rw-guard-watermarks.git (push)

# git status --porcelain=v1
?? RWGuard_PROJECT_KNOWLEDGE_BASE.md
?? RWGuard_Targeted_Evidence_Export/
?? audit/scientific_correction_run_02/
?? scripts/generate_knowledge_base.py
?? submission/cas_revised_v2/

# git log -n 15 --oneline
729e57c feat(final): complete final execution order for manuscript, numerical reconciliation, and definitive submission package
8f40aaa feat(amendment): complete final faculty manuscript amendments, bibliography reconciliation, and submission package v3
c8abfa9 Complete exhaustive data-leakage audit, bibliography recovery, and updated submission archive
bc49c1e Finalize faculty-reviewed manuscript, reproducibility documentation, and submission package
238b319 Complete Stage 2 & Final Review 1 Implementation: SRNet baseline, StegaStamp verification, Seed Ensemble, PACS Calibration, 18/18 Unit Tests, and Final Revised Manuscript
17a54fc Remove accidentally committed __pycache__ and ignore it going forward
74d9c9e Add StegaStamp integration (real pretrained ONNX model) and push missing TrustMark files
de6cf4d Update README: detector, training/eval pipeline, headline results
082200c Add detector model, training/evaluation pipeline, and realistic-attack test
8230378 Expand README: explain all 7 watermark methods
b4b6f76 Watermark simulators and sanity check
```

## 3. Distinction Between `d:\projects\rwg-push` and `D:\projects\rewm-guard`

- `d:\projects\rwg-push` is the authoritative Git repository hosting all faculty-remediation scripts, `checkpoints/final/rwguard_final_7scheme.pt`, `audit/`, `results/`, `configs/`, `scripts/run_data_leakage_audit.py`, `matched_controls.py`, `pacs_calibration.py`, and `evaluate_outcomes.py`.
- `D:\projects\rewm-guard` is **not** a Git repository (`git rev-parse` returns `not a git repository`). It houses the `.venv` Python 3.13.7 environment, raw image datasets (`data/coco` 5,000 images, `data/pacs` 1,600 images, `data/trustmark_cache` 600 clean cache files), and companion experimental runs (`baseline_e9`, `baseline_full`, `holdout_dct`, `holdout_fft`, `adv_eps1_strong`, `nohp_ablation`, `resnet18_baseline`, `simple_baseline`, `trustmark_mix`, `eval/baseline_e9_full`).

| `rewm/` module | `rwg-push` size | `rwg-push` SHA-256[:12] | `rewm-guard` size | `rewm-guard` SHA-256[:12] | Status |
|---|---:|---|---:|---|---|
| `rewm/__init__.py` | 64 | `cff9258b4141` | 63 | `64cf744f1bc9` | MODIFIED_IN_RWG_PUSH |
| `rewm/data.py` | 6710 | `954030952c58` | 5630 | `e413b7825015` | MODIFIED_IN_RWG_PUSH |
| `rewm/engine.py` | 2284 | `e0f6860630ea` | 1136 | `aa315cef56d4` | MODIFIED_IN_RWG_PUSH |
| `rewm/metrics.py` | 2001 | `afdeb65ad81f` | 2001 | `afdeb65ad81f` | IDENTICAL |
| `rewm/model.py` | 5906 | `0f8179e5673d` | 5244 | `8c2896c7377c` | MODIFIED_IN_RWG_PUSH |
| `rewm/outcomes.py` | 3300 | `72aa3bb26f91` | 0 | `MISSING` | ONLY_IN_RWG_PUSH |
| `rewm/srnet.py` | 5196 | `31d8baa0e98a` | 0 | `MISSING` | ONLY_IN_RWG_PUSH |
| `rewm/watermarks.py` | 17940 | `160ad347d797` | 17535 | `03986c5a146b` | MODIFIED_IN_RWG_PUSH |

## 4. Checkpoint Provenance Notes

- `checkpoints/final/rwguard_final_7scheme.pt` SHA-256: `37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573`.
- Historical 4-scheme reference checkpoint in `rwg-push`: `runs/baseline_e9/best.pt` (`9,909,609` bytes) — distinct from 7-scheme primary.
- Multi-seed checkpoints in `rwg-push`: `runs/seed0/best.pt`, `runs/seed1/best.pt`, `runs/seed2/best.pt` (all `9,909,673` bytes).
- Adversarial fine-tuning checkpoint in `rwg-push`: `runs/adv_eps1/best.pt` (`9,909,673` bytes).

## 5. Excluded Paths & Reasons

Total exclusion entries logged during snapshot walk: `74` (top-level dirs + binary/image/archive files).

- Third-party raw image datasets excluded: `D:\projects\rewm-guard\data\coco`, `D:\projects\rewm-guard\data\pacs`, `D:\projects\rewm-guard\data\trustmark_cache`.
- Binary model weights excluded from `source_repository/` (`checkpoints/`, `runs/**/*.pt`) to avoid duplicating ~300 MB of binary tensors; exact paths, byte sizes, and SHA-256 hashes are recorded here and in `audit/checkpoint_provenance.json`.
- Giant compiled ZIPs, DOCX manuscripts/reports, and PDFs excluded from `source_repository/` (`.zip`, `.docx`, `.pdf`); plotting/manuscript figures live in `06_FIGURES/`, and binary `.npz` arrays live in `07_EXPERIMENT_LOGS/`.
- Prior agent verification directory `audit/scientific_correction_run_02/` and 894 JPEG contact sheets in `audit/data_leakage/contact_sheets/` excluded from `source_repository/` to avoid circular/bloated export.
