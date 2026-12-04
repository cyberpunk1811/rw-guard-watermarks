# RW-Guard — forensic detection of re-watermarking attacks

Binary detector: **re-watermarked** (victim mark + attacker mark) vs **clean / singly-watermarked**.
Extends the base idea in the problem statement by attacking the limitations listed in its literature review.

| Limitation in the literature review | What this project does about it | Where |
|---|---|---|
| Classifiers only work at 256/512 px | Fully-convolutional net, no early down-sampling, GAP+GMP head. Train on 128 px crops, test at 128/256/384 px | `rewm/model.py`, eval section 3 |
| Poor cross-domain generalisation (photo -> anime/sketch) | Train on photos only, test on PACS art / cartoon / sketch | `download_data.py`, eval section 5 |
| Detector may only work for the watermark it was trained on | 4 different watermark families, random keys/messages/strengths; **leave-one-scheme-out** training (`--holdout`) | `rewm/watermarks.py`, eval section 4 |
| Cannot tell benign edits from malicious ones | JPEG / noise / blur / brightness applied to *all* classes; robustness table | `rewm/data.py`, eval section 2 |
| Forensic classifiers can be evaded by adaptive adversaries | White-box PGD evaluation + PGD adversarial training (`--adv-eps`) | `rewm/engine.py`, eval section 6 |
| Scalability / database overhead | No fingerprint database, no key, no API: a ~1M-parameter classifier | `rewm/model.py` |

## Software to install
1. **Python 3.10 - 3.12** (python.org; tick "Add to PATH" on Windows)
2. **VS Code** (or any editor)
3. **PyTorch** - copy the exact command from https://pytorch.org/get-started/locally/ (choose CPU if you have no NVIDIA GPU)
4. `pip install -r requirements.txt`
5. ~3 GB free disk (COCO zip is ~1 GB)

## Step-by-step (this gets you to ~50 %)
```powershell
# 0. project folder + virtual environment (Windows PowerShell; on Mac/Linux use: source .venv/bin/activate)
cd companion_workspace
python -m venv .venv
.venv\Scripts\activate
# install PyTorch with the command from pytorch.org, then:
pip install -r requirements.txt

# 1. datasets (COCO val2017 for training/testing, PACS for the cross-domain test)
python download_data.py

# 2. verify the watermark simulators (PSNR, decode accuracy, what re-watermarking does)
python sanity_check.py --data data/coco          # look at sanity/example.png

# 3. baseline training
python train.py --data data/coco --out runs/baseline                                  # GPU
python train.py --data data/coco --out runs/baseline --width 16 --n-train 1000 --epochs 10 --repeat 4   # CPU-friendly

# 4. full evaluation -> results/baseline/results.md, roc.png
python evaluate.py --ckpt runs/baseline/best.pt --data data/coco --pacs data/pacs --out results/baseline
```
**Milestone 50 %** = steps 0-4 done and you have `results/baseline/results.md`.

If Windows throws a DataLoader / multiprocessing error, add `--workers 0`.

## The other 50 % (already coded, just run)
```powershell
python train.py --data data/coco --out runs/holdout_fft --holdout fft_ring     # unseen-scheme test
python evaluate.py --ckpt runs/holdout_fft/best.pt --out results/holdout_fft
python train.py --data data/coco --out runs/adv --adv-eps 1.0                   # adversarial hardening
python evaluate.py --ckpt runs/adv/best.pt --out results/adv
python train.py --data data/coco --out runs/resnet --arch resnet18              # backbone ablation
```
Then: add neural watermarkers (StegaStamp / Video Seal) as extra schemes in `rewm/watermarks.py`, write the paper.

## Reading the results
* **AUC** - threshold-free. **TPR@1%FPR** - threshold picked on that condition's own negatives (optimistic).
* **TPR / FPR @fixed thr** - one threshold chosen on validation and reused everywhere. This is the honest deployment number;
  if FPR explodes on cartoon/sketch, that is your cross-domain problem, quantified.
* TPR@0.1%FPR needs >= 1000 negatives to mean anything (use all 5000 COCO images).

## Honest caveats (put these in the paper's limitations)
* The four schemes are **simulated** stand-ins, not StegaStamp/Stable Signature/Tree-Ring. Claims should say "classical and
  frequency-domain watermarks"; neural schemes are future work / Phase 2.
* `sanity_check.py` shows same-scheme re-watermarking really overwrites the victim (bit accuracy -> ~0.5) for
  dct_qim/dwt_qim/fft_ring, but cross-scheme and additive `ss_spatial` re-watermarking leaves both marks readable
  ("coexistence"). Both are ownership-ambiguity cases, and the detector targets the double embedding itself.
* PGD adversarial training will help but not make the detector unbreakable; report the eps sweep as-is.
