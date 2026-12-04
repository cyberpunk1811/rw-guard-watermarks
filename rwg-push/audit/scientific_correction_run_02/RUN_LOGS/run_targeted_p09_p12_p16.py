import csv, json, sys, time
from pathlib import Path
import numpy as np
import torch
from torch.utils.data import DataLoader

ROOT = Path(r"d:\projects\rwg-push")
sys.path.insert(0, str(ROOT))
LOGS = ROOT / "audit" / "scientific_correction_run_02" / "RUN_LOGS"

from rewm.data import list_images, split_paths, load_image, ReWMDataset
from rewm.engine import pgd_attack, predict
from rewm.metrics import summarize, roc_auc, tpr_at_fpr
from rewm.model import build_model
from rewm.watermarks import SCHEMES, NBITS, embed_random, psnr
from bootstrap_ci import compute_bootstrap_cis
import matched_controls
import shortcut_baseline
import evaluate_outcomes

device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"[{time.strftime('%H:%M:%S')}] Device: {device}")

DATA_DIR = r"D:\projects\rewm-guard\data\coco"
PRIMARY_CKPT = str(ROOT / "checkpoints/final/rwguard_final_7scheme.pt")
ADV_CKPT = str(ROOT / "runs/adv_eps1/best.pt")
TAU = 1.3394016027450562

# 1. P09: Matched controls & LR/RF shortcut baseline
print("\n=== [1/5] P09 MATCHED CONTROLS (te[:300], seed=42) ===")
mc_report = matched_controls.evaluate_matched_controls(PRIMARY_CKPT, DATA_DIR, n_test=300, seed=42, thr_fixed=TAU, device=device)
(LOGS / "targeted_p09_matched_controls.json").write_text(json.dumps(mc_report, indent=2), encoding="utf-8")

print("\n=== [2/5] P09 SHORTCUT BASELINES (te[:500], seed=888) ===")
sc_report = shortcut_baseline.run_shortcut_experiments(PRIMARY_CKPT, DATA_DIR, n_train=1000, n_val=300, n_test=500, device=device)
(LOGS / "targeted_p09_shortcut_baselines.json").write_text(json.dumps(sc_report, indent=2), encoding="utf-8")

# 2. P13/P16: Outcome stratification with explicit negative count and CIs for outcome AUCs
print("\n=== [3/5] P13/P16 OUTCOMES & 49-PAIR MATRIX ===")
out_report = evaluate_outcomes.run_outcome_stratified_evaluation(PRIMARY_CKPT, DATA_DIR, n_test=500, n_val=300, thr_fixed=TAU, bs=32, device=device)
# Also compute exact single-control negative count & bootstrap CIs for category AUCs
paths = list_images(DATA_DIR)
_, _, te_paths = split_paths(paths, seed=0)
ck = torch.load(PRIMARY_CKPT, map_location=device, weights_only=False)
seen = ck["train_schemes"]
seen_kw = dict(victim_schemes=seen, attacker_schemes=seen, single_schemes=seen)
model = build_model(ck["args"]["arch"], ck["args"].get("width", 32)).to(device)
model.load_state_dict(ck["model"])
model.eval()

# 49 pairs on n=100 COCO test images (te[:100], seed=0, 256px)
imgs100 = [load_image(f, 256, None) for f in te_paths[:100]]
rng49 = np.random.default_rng(0)
rows49 = []
for v in SCHEMES:
    for a in SCHEMES:
        va_l, aa_l, ps_l = [], [], []
        for im in imgs100:
            o1, i1 = embed_random(im, v, rng49, return_info=True)
            o2, i2 = embed_random(o1, a, rng49, return_info=True)
            va_l.append(float(np.mean((SCHEMES[v].extract(o2, i1["key"], NBITS, i1["strength"]) > 0) == i1["bits"])))
            aa_l.append(float(np.mean((SCHEMES[a].extract(o2, i2["key"], NBITS, i2["strength"]) > 0) == i2["bits"])))
            ps_l.append(psnr(im, o2))
        rows49.append({
            "victim": v, "attacker": a, "n_images": 100,
            "victim_bitacc_mean": round(float(np.mean(va_l)), 4),
            "victim_bitacc_sd_ddof1": round(float(np.std(va_l, ddof=1)), 4),
            "attacker_bitacc_mean": round(float(np.mean(aa_l)), 4),
            "attacker_bitacc_sd_ddof1": round(float(np.std(aa_l, ddof=1)), 4),
            "psnr_mean": round(float(np.mean(ps_l)), 3),
            "psnr_sd_ddof1": round(float(np.std(ps_l, ddof=1)), 3),
        })
with (LOGS / "sanity_49_pairs_n100.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows49[0].keys()))
    w.writeheader()
    w.writerows(rows49)
(LOGS / "targeted_p13_outcomes.json").write_text(json.dumps(out_report, indent=2), encoding="utf-8")

# 3. P16: PGD-10 & live FGSM check on primary + adv_eps1
print("\n=== [4/5] P16 WHITE-BOX PGD-10 & FGSM VERIFICATION ===")
ds_adv = ReWMDataset(te_paths[:100], size=128, train=False, seed=888, benign_p=0.0, **seen_kw)
pos_items = [ds_adv[i] for i in range(1, len(ds_adv), 2)]
x_pos = torch.stack([p["x"] for p in pos_items]).to(device)
y_pos = torch.ones(len(pos_items), device=device)
with torch.no_grad():
    clean_logits = model(x_pos).cpu().numpy()

pgd_summary = {
    "n_positives": len(pos_items),
    "size_px": 128,
    "tau": TAU,
    "clean_gt_tau_count": int((clean_logits > TAU).sum()),
    "clean_gt_tau_rate": float((clean_logits > TAU).mean()),
    "clean_mean_logit": float(clean_logits.mean()),
    "epsilons": {},
}
per_sample_pgd = {"idx": list(range(len(pos_items))), "clean_logit": clean_logits.tolist()}
for eps_val in [0.5, 1.0, 2.0]:
    adv_logits = []
    for i in range(0, len(x_pos), 16):
        xa = pgd_attack(model, x_pos[i:i+16], y_pos[i:i+16], eps=eps_val/255.0, steps=10, step_frac=2.5, restarts=1)
        with torch.no_grad():
            adv_logits.append(model(xa).cpu().numpy())
    arr = np.concatenate(adv_logits)
    per_sample_pgd[f"eps_{eps_val}"] = arr.tolist()
    pgd_summary["epsilons"][f"{eps_val}/255"] = {
        "steps": 10, "restarts": 1, "step_frac": 2.5, "alpha": 2.5 * (eps_val / 255.0) / 10.0,
        "gt_tau_count": int((arr > TAU).sum()), "gt_tau_rate": float((arr > TAU).mean()),
        "mean_logit": float(arr.mean()), "min_logit": float(arr.min()), "max_logit": float(arr.max()),
    }

# Save per-sample PGD logits
with (LOGS / "pgd10_per_sample_logits.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["pos_idx", "clean_logit", "pgd10_eps0.5", "pgd10_eps1.0", "pgd10_eps2.0"])
    for i in range(len(pos_items)):
        w.writerow([i, per_sample_pgd["clean_logit"][i], per_sample_pgd["eps_0.5"][i], per_sample_pgd["eps_1.0"][i], per_sample_pgd["eps_2.0"][i]])

# Also live FGSM (eps=1/255, steps=1, step_frac=1.0, restarts=1, random init or zero init) on te[:500] (1,000 samples)
print("\n=== [5/5] LIVE FGSM CHECK ON te[:500] (1,000 samples, 256px) ===")
ck_adv = torch.load(ADV_CKPT, map_location=device, weights_only=False)
m_adv = build_model(ck_adv["args"]["arch"], ck_adv["args"].get("width", 32)).to(device)
m_adv.load_state_dict(ck_adv["model"])
m_adv.eval()

ds_fgsm = ReWMDataset(te_paths[:500], size=256, train=False, seed=777, benign_p=0.5, **seen_kw)
dl_fgsm = DataLoader(ds_fgsm, batch_size=16, shuffle=False, num_workers=0)

def eval_fgsm(mdl, label_name):
    s_clean, s_pgd1, s_fgsm_det, ys = [], [], [], []
    eps = 1.0 / 255.0
    for b in dl_fgsm:
        x, y = b["x"].to(device), b["y"].to(device)
        ys.extend(y.cpu().numpy().tolist())
        with torch.no_grad():
            s_clean.extend(mdl(x).cpu().numpy().tolist())
        # Deterministic pure FGSM (no random init): x + eps * sign(grad BCE)
        xr = x.clone().detach().requires_grad_(True)
        loss = torch.nn.functional.binary_cross_entropy_with_logits(mdl(xr), y, reduction="sum")
        (g,) = torch.autograd.grad(loss, xr)
        xf = (xr.detach() + eps * g.sign()).clamp(0, 1)
        with torch.no_grad():
            s_fgsm_det.extend(mdl(xf).cpu().numpy().tolist())
        # 1-step pgd_attack (with random init in [-eps, eps])
        xp = pgd_attack(mdl, x, y, eps=eps, steps=1, step_frac=1.0, restarts=1)
        with torch.no_grad():
            s_pgd1.extend(mdl(xp).cpu().numpy().tolist())
    ya = np.array(ys, dtype=int)
    return {
        "model": label_name,
        "n_samples": len(ya),
        "clean_auc": roc_auc(ya, s_clean),
        "fgsm_det_eps1_auc": roc_auc(ya, s_fgsm_det),
        "pgd1_randinit_eps1_auc": roc_auc(ya, s_pgd1),
    }

fgsm_live = {
    "primary_7scheme": eval_fgsm(model, "rwguard_final_7scheme.pt"),
    "adv_eps1": eval_fgsm(m_adv, "runs/adv_eps1/best.pt"),
}
pgd_summary["fgsm_live_check_te500"] = fgsm_live
(LOGS / "targeted_p16_pgd_fgsm.json").write_text(json.dumps(pgd_summary, indent=2), encoding="utf-8")
print("DONE targeted P09/P13/P16!")
print("FGSM live check:", json.dumps(fgsm_live, indent=2))
