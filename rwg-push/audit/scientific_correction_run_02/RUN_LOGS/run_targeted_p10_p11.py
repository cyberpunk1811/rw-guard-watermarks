import csv, json, sys, time
from pathlib import Path
import numpy as np
import torch
from torch.utils.data import DataLoader

ROOT = Path(r"d:\projects\rwg-push")
R2 = Path(r"D:\projects\rewm-guard")
sys.path.insert(0, str(ROOT))
LOGS = ROOT / "audit" / "scientific_correction_run_02" / "RUN_LOGS"

from rewm.data import list_images, ReWMDataset
from rewm.model import build_model
from rewm.metrics import summarize
from bootstrap_ci import compute_bootstrap_cis
import evaluate_trustmark_cache
import test_stegastamp_detector
import pacs_calibration

device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"[{time.strftime('%H:%M:%S')}] Device: {device}")

PRIMARY_CKPT = str(ROOT / "checkpoints/final/rwguard_final_7scheme.pt")
TRUSTMARK_CKPT = str(R2 / "runs/trustmark_mix/best.pt")
BASELINE_E9_CKPT = str(R2 / "runs/baseline_e9/best.pt")
NOHP_CKPT = str(R2 / "runs/nohp_ablation/best.pt")
RESNET18_CKPT = str(R2 / "runs/resnet18_baseline/best.pt")
TM_CACHE = str(R2 / "data/trustmark_cache")
PACS_DIR = str(R2 / "data/pacs")
TAU = 1.3394016027450562

# 1. P10: TrustMark stratified val (100 sources / 200 derived) across all 3 models
print("\n=== [1/4] P10 TRUSTMARK CACHE EVALUATIONS ===")
tm_out = {}
tm_out["primary_7scheme_tau1.3394"] = evaluate_trustmark_cache.evaluate_trustmark_model(
    PRIMARY_CKPT, TM_CACHE, frozen_thr=TAU, split="val", device=device
)
tm_out["trustmark_mix_tau1.3394"] = evaluate_trustmark_cache.evaluate_trustmark_model(
    TRUSTMARK_CKPT, TM_CACHE, frozen_thr=TAU, split="val", device=device
)
tm_out["baseline_e9_tau1.1413"] = evaluate_trustmark_cache.evaluate_trustmark_model(
    BASELINE_E9_CKPT, TM_CACHE, frozen_thr=1.1413229703903198, split="val", device=device
)
(LOGS / "targeted_p10_trustmark.json").write_text(json.dumps(tm_out, indent=2), encoding="utf-8")

# 2. P10: StegaStamp zero-shot on te[:150] (300 derived samples)
print("\n=== [2/4] P10 STEGASTAMP ZERO-SHOT EVALUATION ===")
sys.argv = [
    "test_stegastamp_detector.py",
    "--ckpt", PRIMARY_CKPT,
    "--data", str(R2 / "data/coco"),
    "--n", "150",
    "--size", "256",
    "--thr", str(TAU),
    "--bs", "16",
    "--out", str(LOGS / "targeted_p10_stegastamp.json"),
]
test_stegastamp_detector.main()

# 3. P11: PACS primary 800-source (200/domain) vs full 1,600-source (400/domain) on frozen primary
print("\n=== [3/4] P11 PACS 200/DOM vs 400/DOM VERIFICATION ===")
ck = torch.load(PRIMARY_CKPT, map_location=device, weights_only=False)
m_pri = build_model(ck["args"]["arch"], ck["args"].get("width", 32)).to(device)
m_pri.load_state_dict(ck["model"])
m_pri.eval()

pacs_out = {"primary_200_per_domain": {}, "primary_400_per_domain": {}, "ablations_400_per_domain": {}}
for dom in ["photo", "art_painting", "cartoon", "sketch"]:
    dpaths = list_images(str(Path(PACS_DIR) / dom))
    print(f"  PACS {dom}: total_available={len(dpaths)}")
    pacs_out["primary_200_per_domain"][dom] = pacs_calibration.evaluate_domain(m_pri, dpaths, device, TAU, n_samples=200)
    pacs_out["primary_400_per_domain"][dom] = pacs_calibration.evaluate_domain(m_pri, dpaths, device, TAU, n_samples=400)

# 4. P11: Also check nohp_ablation and resnet18_baseline on PACS 400/domain (bs=8 to avoid VRAM OOM)
print("\n=== [4/4] P11 PACS ABLATION BASELINES CHECK (400/domain, bs=8) ===")
for bname, bckpt in [("nohp_ablation", NOHP_CKPT), ("resnet18_baseline", RESNET18_CKPT)]:
    ckb = torch.load(bckpt, map_location=device, weights_only=False)
    mb = build_model(ckb["args"]["arch"], ckb["args"].get("width", 32)).to(device)
    mb.load_state_dict(ckb["model"])
    mb.eval()
    pacs_out["ablations_400_per_domain"][bname] = {}
    for dom in ["photo", "art_painting", "cartoon", "sketch"]:
        dpaths = list_images(str(Path(PACS_DIR) / dom))
        ds = ReWMDataset(dpaths[:400], train=False, seed=0, size=224, benign_p=0.5)
        dl = DataLoader(ds, batch_size=8, shuffle=False, num_workers=0)
        sc, ys = [], []
        with torch.no_grad():
            for b in dl:
                sc.extend(mb(b["x"].to(device)).view(-1).cpu().numpy().tolist())
                ys.extend(b["y"].numpy().tolist())
        pacs_out["ablations_400_per_domain"][bname][dom] = summarize(np.array(ys, dtype=int), np.array(sc), None)

(LOGS / "targeted_p11_pacs.json").write_text(json.dumps(pacs_out, indent=2), encoding="utf-8")
print("DONE targeted P10/P11!")
