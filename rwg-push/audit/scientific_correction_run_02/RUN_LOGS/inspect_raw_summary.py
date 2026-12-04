import csv, json, sys
from collections import Counter
from pathlib import Path
import numpy as np

sys.path.insert(0, r"d:\projects\rwg-push")
from rewm.metrics import summarize
from bootstrap_ci import compute_bootstrap_cis

LOGS = Path(r"d:\projects\rwg-push\audit\scientific_correction_run_02\RUN_LOGS")
d = json.loads((LOGS / "raw_recomputation_summary.json").read_text(encoding="utf-8"))

print("=== CHECKPOINTS ===")
for c in d["checkpoints"]:
    if c.get("exists"):
        print(
            f"  {c['name']:22s} | ep={c['epoch']} | cfg_ep={c['epochs_cfg']} | seed={c['seed_cfg']} | "
            f"val_auc={c['val_auc']} | params={c['total_params']} | tm_p={c['trustmark_p']} | "
            f"adv={c['adv_eps']}/{c['adv_steps']} | schemes={len(c['train_schemes'] or [])} {c['train_schemes']} | sha={c['sha256'][:16]}"
        )
    else:
        print("  MISSING:", c["name"], c["path"])

print("\n=== HISTORIES ===")
for k, h in d["histories"].items():
    if h.get("exists"):
        print(
            f"  {k:18s} | rows={h['n_rows']:2d} | contig={h['contiguous_1_to_n']} | "
            f"best_ep={h['best_epoch']:2d} | best_val={h['best_val_auc']:.6f} | ep10={h['epoch10_val_auc']}"
        )
    else:
        print("  MISSING HIST:", k)

print("\n=== SEED0-2 EPOCH 10 VAL AUCS ===")
for s in ["seed0", "seed1", "seed2"]:
    rows = d["histories"][s]["all_rows"]
    ep10 = [r for r in rows if r["epoch"] == 10][0]
    ep14 = [r for r in rows if r["epoch"] == 14][0]
    ep15 = [r for r in rows if r["epoch"] == 15][0]
    print(f"  {s}: ep10={ep10['val_auc']:.6f}, ep14={ep14['val_auc']:.6f}, ep15={ep15['val_auc']:.6f}")

print("\n=== FRESH PREDICTIONS NPZ vs TEST_PREDS NPZ ===")
fp = d["fresh_predictions_npz"]
print("  fresh_predictions AUC:", fp["roc_auc"], "| 95% CI:", fp["bootstrap_ci_2000"]["auc"]["ci_95"])
print("  fresh_predictions gt tau:", fp["frozen_gt"], "| ge tau:", fp["frozen_ge"])
print("  fresh_predictions gt 1pct:", fp["roc_1pct_gt"], "| thr:", fp["roc_1pct_threshold_exact"])
print("  clean_only_slice:", fp["clean_only_slice"])
print("  single_only_slice:", fp["single_only_slice"])
print("  final_7scheme_primary/test_preds.npz:", d["final_7scheme_test_preds"])

print("\n=== RESOLUTION_PREDICTIONS.NPZ RECOMPUTED ===")
rd = np.load(r"d:\projects\rwg-push\results\final_primary\resolution_predictions.npz", allow_pickle=True)
thr = float(rd["threshold"])
print("  stored thr:", thr)
res_out = {}
for res in ["128px", "256px", "384px", "512px", "1024px"]:
    s, y = rd[res].astype(np.float64), rd["labels_" + res].astype(int)
    m = summarize(y, s, thr)
    sids = np.array([i // 2 for i in range(len(y))])
    ci = compute_bootstrap_cis(y, s, thr=thr, source_ids=sids, n_bootstraps=2000, seed=42)["metrics"]
    ci_auc = [round(float(x), 6) for x in ci["auc"]["ci_95"]]
    print(
        f"  {res:6s} | n={m['n']:4d} (pos={(y==1).sum()}, neg={(y==0).sum()}) | "
        f"auc={m['auc']:.6f} CI={ci_auc} | tpr1={m['tpr_at_1pct_fpr']:.6f} | "
        f"tpr_f={m['tpr_fixed_thr']:.6f} | fpr_f={m['fpr_fixed_thr']:.6f}"
    )
    res_out[res] = {"metrics": m, "ci_95": ci}
(LOGS / "recomputed_resolution_from_npz.json").write_text(json.dumps(res_out, indent=2), encoding="utf-8")

print("\n=== 01_dataset_inventory.csv BREAKDOWN ===")
with open(r"d:\projects\rwg-push\audit\data_leakage\01_dataset_inventory.csv", "r", encoding="utf-8") as f:
    r = csv.DictReader(f)
    rows = list(r)
print("  cols:", r.fieldnames)
print("  counts:", Counter((x[r.fieldnames[0]], x[r.fieldnames[1]]) for x in rows))
