# RW-Guard Migration Exclusions & External Archives

## 1. Summary Counts by Migration Status

| Status | File Count | Handling |
|---|---:|---|
| `INCLUDED` | 1960 | Direct Git commit in staging repository |
| `INCLUDED_VIA_GIT_LFS` | 398 | Tracked in staging repository via `.gitattributes` Git LFS |
| `INCLUDED_IN_EXTERNAL_ARCHIVE` | 35095 | Archived externally with SHA-256 verification (`.venv`, nested `.git` bundles, redundant evidence `.zip`) |
| `EXCLUDED_RESTRICTED_CONTENT` | 8401 | Restricted third-party raw images / archives (`coco`, `pacs`, `trustmark_cache`, `val2017.zip`) |
| `EXCLUDED_FIGURE3_PERMISSION_REGISTER` | 0 | Verified absent (`0` files matched `Figure3_permission_register*` across source & ZIP archives) |
| `OTHER_EXCLUSION_PENDING_APPROVAL` | 76 | Internal author-confirmation worksheet (`AUTHOR_INPUT_AND_FINAL_BUILD_HANDOFF.md`) + `__pycache__`/`.pytest_cache` |

## 2. Restricted Third-Party Datasets (`EXCLUDED_RESTRICTED_CONTENT`)

- `rewm-guard/data/coco/` (`5,000` JPG files, `776.96 MB`): Raw MS-COCO `val2017` photographs (Flickr Terms of Use). Must be downloaded from upstream via `python rwg-push/download_data.py`.
- `rewm-guard/data/val2017.zip` (`1` file, `777.80 MB`): Upstream MS-COCO `val2017` ZIP archive.
- `rewm-guard/data/pacs/` (`1,600` PNG files, `93.45 MB`): PACS cross-domain images (`art_painting`, `cartoon`, `photo`, `sketch`). Re-acquire via `python rwg-push/download_data.py` (`flwrlabs/pacs`).
- `rewm-guard/data/trustmark_cache/` (`1,800` PNG files, `203.17 MB`): Clean + watermarked image crops derived directly from MS-COCO images. Regenerate locally via `python rwg-push/build_trustmark_cache.py`.
- All `8,401` per-file SHA-256 digests are preserved in `MIGRATION_INVENTORY.csv` and `SHA256_MANIFEST.txt`.

## 3. External Recovery Archives (`INCLUDED_IN_EXTERNAL_ARCHIVE`)

- `rewm-guard-venv-archive.zip` (`4,906,362,087` bytes, SHA-256: `d76c3138abec370c4288c9689b72bd7bab9d484bb487de134cb84c740c28445d`): Full archive of `rewm-guard/.venv` (`34,678` files, `4.67 GB` uncompressed, containing CUDA DLLs > 100 MB up to `torch_cuda.dll` `1.01 GB`). Reproducible in-repo via `rewm-guard/venv_pip_freeze.txt`.
- `RWGuard_Targeted_Evidence_Export.zip`: `228,643,473` bytes — external backup of zip whose `1,162` member files are directly included under `rwg-push/RWGuard_Targeted_Evidence_Export/`.
- Nested `.git` internals (`416` files): Preserved via verified Git bundles `migration_history/rwg-push.bundle` (`77.97 MB`) and `migration_history/rw-guard-watermarks.bundle` (`3.72 MB`).

## 4. Figure 3 Rights Register & Worksheet Verification

- Searched full `D:\projects` tree and all `.zip` archives for `Figure3_permission_register.md`, `Figure3_permission_register(1).md`, and variants: **0 files present**; actual Figure 3 image assets remain retained.
- Excluded `rwg-push/audit/scientific_correction_run_02/AUTHOR_INPUT_AND_FINAL_BUILD_HANDOFF.md` (`1` file, `10,741` bytes) as internal author-confirmation worksheet per policy.