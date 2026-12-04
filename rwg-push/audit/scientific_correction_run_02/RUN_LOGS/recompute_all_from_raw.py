import csv, hashlib, json, os, sys
from collections import Counter
from pathlib import Path
import numpy as np
import torch

sys.path.insert(0, r"d:\projects\rwg-push")
from rewm.metrics import roc_auc, tpr_at_fpr, threshold_at_fpr, rates_at, summarize
from rewm.model import build_model
from bootstrap_ci import compute_bootstrap_cis

R1 = Path(r"d:\projects\rwg-push")
R2 = Path(r"D:\projects\rewm-guard")
OUT = R1 / "audit" / "scientific_correction_run_02"
LOGS = OUT / "RUN_LOGS"

def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

results = {}

# 1. Inspect ALL Checkpoints directly
ckpts = [
    ("primary_final_7scheme", R1 / "checkpoints/final/rwguard_final_7scheme.pt"),
    ("seed0_best", R1 / "runs/seed0/best.pt"),
    ("seed1_best", R1 / "runs/seed1/best.pt"),
    ("seed2_best", R1 / "runs/seed2/best.pt"),
    ("adv_eps1_r1", R1 / "runs/adv_eps1/best.pt"),
    ("adv_eps1_r2", R2 / "runs/adv_eps1/best.pt"),
    ("adv_eps1_strong", R2 / "runs/adv_eps1_strong/best.pt"),
    ("baseline_e9_r2", R2 / "runs/baseline_e9/best.pt"),
    ("baseline_r1", R1 / "runs/baseline_e9/best.pt"),
    ("holdout_dct", R2 / "runs/holdout_dct/best.pt"),
    ("holdout_fft", R2 / "runs/holdout_fft/best.pt"),
    ("trustmark_mix", R2 / "runs/trustmark_mix/best.pt"),
    ("nohp_ablation", R2 / "runs/nohp_ablation/best.pt"),
    ("resnet18_baseline", R2 / "runs/resnet18_baseline/best.pt"),
    ("simple_baseline", R2 / "runs/simple_baseline/best.pt"),
    ("smoke_srnet", R1 / "runs/smoke_srnet/best.pt"),
]
ckpt_audit = []
for name, p in ckpts:
    if not p.exists():
        ckpt_audit.append({"name": name, "path": str(p), "exists": False})
        continue
    ck = torch.load(p, map_location="cpu", weights_only=False)
    args = ck.get("args", {})
    m = build_model(args.get("arch", "forensic"), args.get("width", 32))
    tot_p = sum(par.numel() for par in m.parameters())
    tr_p = sum(par.numel() for par in m.parameters() if par.requires_grad)
    ckpt_audit.append({
        "name": name,
        "path": str(p),
        "exists": True,
        "sha256": sha256(p),
        "epoch": ck.get("epoch"),
        "val_auc": ck.get("val_auc"),
        "train_schemes": ck.get("train_schemes"),
        "arch": args.get("arch"),
        "width": args.get("width"),
        "epochs_cfg": args.get("epochs"),
        "seed_cfg": args.get("seed"),
        "adv_eps": args.get("adv_eps"),
        "adv_steps": args.get("adv_steps"),
        "trustmark_p": args.get("trustmark_p"),
        "holdout": args.get("holdout"),
        "n_train": args.get("n_train"),
        "n_val": args.get("n_val"),
        "total_params": tot_p,
        "trainable_params": tr_p,
    })
results["checkpoints"] = ckpt_audit

# 2. Inspect ALL history.json files
hist_audit = {}
for name, p in [
    ("seed0", R1 / "runs/seed0/history.json"),
    ("seed1", R1 / "runs/seed1/history.json"),
    ("seed2", R1 / "runs/seed2/history.json"),
    ("holdout_dct", R2 / "runs/holdout_dct/history.json"),
    ("holdout_fft", R2 / "runs/holdout_fft/history.json"),
    ("trustmark_mix", R2 / "runs/trustmark_mix/history.json"),
    ("adv_eps1", R1 / "runs/adv_eps1/history.json"),
    ("adv_eps1_strong", R2 / "runs/adv_eps1_strong/history.json"),
    ("nohp_ablation", R2 / "runs/nohp_ablation/history.json"),
    ("resnet18_baseline", R2 / "runs/resnet18_baseline/history.json"),
    ("simple_baseline", R2 / "runs/simple_baseline/history.json"),
    ("smoke_srnet", R1 / "runs/smoke_srnet/history.json"),
    ("baseline_e9", R1 / "runs/baseline_e9/history.json"),
]:
    if not p.exists():
        hist_audit[name] = {"exists": False}
        continue
    h = json.loads(p.read_text(encoding="utf-8"))
    epochs = [row.get("epoch") for row in h]
    best = max(h, key=lambda r: r.get("val_auc", -1))
    ep10 = [r for r in h if r.get("epoch") == 10]
    hist_audit[name] = {
        "exists": True,
        "path": str(p),
        "n_rows": len(h),
        "epochs_sequence": epochs,
        "contiguous_1_to_n": epochs == list(range(1, len(h) + 1)),
        "best_epoch": best.get("epoch"),
        "best_val_auc": best.get("val_auc"),
        "epoch10_val_auc": ep10[0].get("val_auc") if ep10 else None,
        "ep1_loss": h[0].get("train_loss") if h else None,
        "last_loss": h[-1].get("train_loss") if h else None,
        "all_rows": h,
    }
results["histories"] = hist_audit

# 3. Recompute metrics from fresh_predictions.npz and fresh_predictions.csv
npz_path = R1 / "results/final_primary/fresh_predictions.npz"
d_npz = np.load(npz_path, allow_pickle=True)
scores = d_npz["scores"].astype(np.float64)
labels = d_npz["labels"].astype(int)
kinds = np.array([str(k) for k in d_npz["kinds"]])
tau = 1.3394016027450562
neg_scores = scores[labels == 0]
pos_scores = scores[labels == 1]

# Exact threshold_at_fpr
thr_1pct = threshold_at_fpr(neg_scores, 0.01)
s_sorted_neg = np.sort(neg_scores)
k_allowed = int(np.floor(0.01 * len(s_sorted_neg)))  # 15

# Compare > vs >= at tau and thr_1pct
tp_gt_tau = int((pos_scores > tau).sum())
fp_gt_tau = int((neg_scores > tau).sum())
tp_ge_tau = int((pos_scores >= tau).sum())
fp_ge_tau = int((neg_scores >= tau).sum())

tp_gt_1pct = int((pos_scores > thr_1pct).sum())
fp_gt_1pct = int((neg_scores > thr_1pct).sum())
tp_ge_1pct = int((pos_scores >= thr_1pct).sum())
fp_ge_1pct = int((neg_scores >= thr_1pct).sum())

# Negative slice composition (clean vs single)
clean_mask = (labels == 0) & (kinds == "clean")
single_mask = (labels == 0) & np.array([k.startswith("single:") for k in kinds])
y_single_slice = np.concatenate([np.zeros(single_mask.sum()), np.ones((labels == 1).sum())])
s_single_slice = np.concatenate([scores[single_mask], pos_scores])
y_clean_slice = np.concatenate([np.zeros(clean_mask.sum()), np.ones((labels == 1).sum())])
s_clean_slice = np.concatenate([scores[clean_mask], pos_scores])

# Recompute CIs directly from raw NPZ
sids = np.array([i // 2 for i in range(len(labels))])
ci_primary = compute_bootstrap_cis(labels, scores, thr=tau, source_ids=sids, n_bootstraps=2000, seed=42)

results["fresh_predictions_npz"] = {
    "path": str(npz_path),
    "keys": list(d_npz.keys()),
    "n_total": int(len(labels)),
    "n_pos": int((labels == 1).sum()),
    "n_neg": int((labels == 0).sum()),
    "n_clean_neg": int(clean_mask.sum()),
    "n_single_neg": int(single_mask.sum()),
    "roc_auc": roc_auc(labels, scores),
    "roc_1pct_k_allowed": k_allowed,
    "roc_1pct_threshold_exact": thr_1pct,
    "roc_1pct_gt": {"tp": tp_gt_1pct, "fp": fp_gt_1pct, "tpr": tp_gt_1pct / len(pos_scores), "fpr": fp_gt_1pct / len(neg_scores)},
    "roc_1pct_ge": {"tp": tp_ge_1pct, "fp": fp_ge_1pct, "tpr": tp_ge_1pct / len(pos_scores), "fpr": fp_ge_1pct / len(neg_scores)},
    "frozen_tau": tau,
    "frozen_gt": {"tp": tp_gt_tau, "fp": fp_gt_tau, "tpr": tp_gt_tau / len(pos_scores), "fpr": fp_gt_tau / len(neg_scores)},
    "frozen_ge": {"tp": tp_ge_tau, "fp": fp_ge_tau, "tpr": tp_ge_tau / len(pos_scores), "fpr": fp_ge_tau / len(neg_scores)},
    "clean_only_slice": {
        "n_pos": int(len(pos_scores)), "n_neg": int(clean_mask.sum()),
        "auc": roc_auc(y_clean_slice, s_clean_slice),
        "fp_gt_tau": int((scores[clean_mask] > tau).sum()),
        "fpr_gt_tau": float((scores[clean_mask] > tau).mean()),
    },
    "single_only_slice": {
        "n_pos": int(len(pos_scores)), "n_neg": int(single_mask.sum()),
        "auc": roc_auc(y_single_slice, s_single_slice),
        "fp_gt_tau": int((scores[single_mask] > tau).sum()),
        "fpr_gt_tau": float((scores[single_mask] > tau).mean()),
    },
    "bootstrap_ci_2000": ci_primary["metrics"],
}

# 4. Recompute from resolution_predictions.npz
res_npz_path = R1 / "results/final_primary/resolution_predictions.npz"
if res_npz_path.exists():
    rd = np.load(res_npz_path, allow_pickle=True)
    res_rec = {"keys": list(rd.keys()), "resolutions": {}}
    print("resolution_predictions.npz keys:", list(rd.keys()))
    for k in rd.keys():
        print("  key", k, rd[k].shape, rd[k].dtype)
    results["resolution_predictions_npz"] = res_rec

# 5. Recompute from test_preds.npz in results/final_7scheme_primary
tp7_path = R1 / "results/final_7scheme_primary/test_preds.npz"
if tp7_path.exists():
    d7 = np.load(tp7_path, allow_pickle=True)
    s7, y7 = d7["scores"].astype(np.float64), d7["labels"].astype(int)
    results["final_7scheme_test_preds"] = {
        "keys": list(d7.keys()),
        "n": int(len(y7)),
        "threshold_stored": float(d7["threshold"]) if "threshold" in d7 else None,
        "summary": summarize(y7, s7, float(d7["threshold"]) if "threshold" in d7 else tau),
    }

# 6. Inventory dataset_inventory.csv (7,200 reconciliation)
inv_path = R1 / "audit/data_leakage/01_dataset_inventory.csv"
with inv_path.open("r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    inv_rows = list(reader)
results["dataset_inventory_7200"] = {
    "total_rows": len(inv_rows),
    "columns": list(inv_rows[0].keys()) if inv_rows else [],
    "by_dataset_and_split": dict(Counter((r.get("dataset"), r.get("split")) for r in inv_rows)),
}
# Convert tuple keys to str for JSON
results["dataset_inventory_7200"]["by_dataset_and_split"] = {
    f"{k[0]} | {k[1]}": v for k, v in results["dataset_inventory_7200"]["by_dataset_and_split"].items()
}

(LOGS / "raw_recomputation_summary.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
print("Saved raw_recomputation_summary.json successfully.")
print("fresh_predictions AUC:", results["fresh_predictions_npz"]["roc_auc"])
print("fresh_predictions gt tau:", results["fresh_predictions_npz"]["frozen_gt"])
print("fresh_predictions gt 1pct:", results["fresh_predictions_npz"]["roc_1pct_gt"])
print("inventory 7200 breakdown:", results["dataset_inventory_7200"]["by_dataset_and_split"])
