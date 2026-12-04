import csv
import json
import math
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F
from torch.utils.data import DataLoader

REPO = Path(r"d:\projects\rwg-push")
REWM_GUARD = Path(r"D:\projects\rewm-guard")
LOGS = REPO / "audit" / "scientific_correction_run_02" / "RUN_LOGS"
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))

from rewm.data import ReWMDataset, list_images, split_paths
from rewm.metrics import rates_at, roc_auc, threshold_at_fpr, tpr_at_fpr
from rewm.model import build_model
from rewm.watermarks import SCHEMES
from matched_controls import find_matched_strength
from rewm.data import load_image
from rewm.watermarks import embed_random

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
seen_names = list(SCHEMES.keys())
seen_kw = dict(victim_schemes=seen_names, attacker_schemes=seen_names)

all_imgs = list_images(str(REWM_GUARD / "data" / "coco"))
tr_paths, va_paths, te_paths = split_paths(all_imgs, seed=0, fractions=(0.6, 0.1, 0.3))

PRIM_CKPT = REPO / "checkpoints" / "final" / "rwguard_final_7scheme.pt"
ADV_CKPT = REWM_GUARD / "runs" / "adv_eps1" / "best.pt"
TAU = 1.3394016027450562

def hanley_mcneil_ci(auc, n1, n0):
    q1 = auc / (2.0 - auc)
    q2 = (2.0 * auc * auc) / (1.0 + auc)
    se = math.sqrt((auc * (1.0 - auc) + (n1 - 1) * (q1 - auc * auc) + (n0 - 1) * (q2 - auc * auc)) / (n1 * n0))
    return [max(0.0, auc - 1.96 * se), min(1.0, auc + 1.96 * se)], se

def boot_auc_ci(pos_scores, neg_scores, n_boot=2000, seed=42):
    rng = np.random.default_rng(seed)
    pos = np.asarray(pos_scores, dtype=float)
    neg = np.asarray(neg_scores, dtype=float)
    vals = []
    for _ in range(n_boot):
        bp = rng.choice(pos, size=len(pos), replace=True)
        bn = rng.choice(neg, size=len(neg), replace=True)
        vals.append(roc_auc(np.concatenate([np.ones(len(bp)), np.zeros(len(bn))]), np.concatenate([bp, bn])))
    return [float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))]

print("=== [1-2/5] (cached in targeted_all_runs_metadata.json & targeted_p09_highpass_energy.json) ===")

print("=== [1-3/5 & FGSM pos-only] (cached in JSON outputs) ===")

# Protocol B: Full 1,500 test sources (3,000 samples) across Seed 0, Seed 1, Seed 2
ds_va = ReWMDataset(va_paths[:300], size=256, train=False, seed=777, benign_p=0.5, **seen_kw)
dl_va = DataLoader(ds_va, batch_size=16, shuffle=False, num_workers=0)
ds_te_full = ReWMDataset(te_paths, size=256, train=False, seed=777, benign_p=0.5, **seen_kw)
dl_te_full = DataLoader(ds_te_full, batch_size=16, shuffle=False, num_workers=0)

def eval_dl(mdl, dl):
    sc, ys = [], []
    with torch.no_grad():
        for b in dl:
            sc.extend(mdl(b["x"].to(device)).cpu().numpy().tolist())
            ys.extend(b["y"].numpy().tolist())
    return np.array(ys, dtype=int), np.array(sc, dtype=float)

proto_b = {}
aucs_b = []
for sname in ["seed0", "seed1", "seed2"]:
    ck_s = torch.load(REPO / "runs" / sname / "best.pt", map_location=device, weights_only=False)
    ms = build_model(ck_s["args"]["arch"], ck_s["args"].get("width", 32)).to(device)
    ms.load_state_dict(ck_s["model"])
    ms.eval()
    vy, vs = eval_dl(ms, dl_va)
    thr_s = float(threshold_at_fpr(vs[vy == 0], 0.01))
    ty, ts = eval_dl(ms, dl_te_full)
    auc_s = float(roc_auc(ty, ts))
    tpr1_s = float(tpr_at_fpr(ty, ts, 0.01))
    ftpr_s, ffpr_s = rates_at(ty, ts, thr_s)
    aucs_b.append(auc_s)
    proto_b[sname] = {
        "best_epoch": int(ck_s["epoch"]),
        "ckpt_val_auc_seed123": float(ck_s["val_auc"]),
        "val_auc_seed777": float(roc_auc(vy, vs)),
        "val_tau_seed777": thr_s,
        "test_auc_n3000": auc_s,
        "test_tpr_at_1pct_fpr": tpr1_s,
        "test_fixed_tpr": float(ftpr_s),
        "test_fixed_fpr": float(ffpr_s),
    }
proto_b["summary"] = {
    "mean_auc": float(np.mean(aucs_b)),
    "sample_sd_ddof1": float(np.std(aucs_b, ddof=1)),
    "pop_sd_ddof0": float(np.std(aucs_b, ddof=0)),
    "range": float(max(aucs_b) - min(aucs_b)),
}
(LOGS / "targeted_protocol_b_3seeds.json").write_text(json.dumps(proto_b, indent=2), encoding="utf-8")

print("=== [5/5] RUN UNIT TESTS (run_tests.py) & INSPECT LATEX LONGTABLE HEADERS ===")
proc = subprocess.run(
    [r"D:\projects\rewm-guard\.venv\Scripts\python.exe", str(REPO / "run_tests.py")],
    capture_output=True, text=True, cwd=str(REPO)
)
(LOGS / "unit_tests.log").write_text(
    f"returncode={proc.returncode}\n--- STDOUT ---\n{proc.stdout}\n--- STDERR ---\n{proc.stderr}",
    encoding="utf-8"
)
print(f"Unit tests returncode={proc.returncode}")
print("DONE all targeted extras!")
