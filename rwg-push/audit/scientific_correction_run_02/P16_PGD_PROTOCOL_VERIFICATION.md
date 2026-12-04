# P16 Adversarial PGD-10 & FGSM Protocol Verification

## 1. Exact Threat Model & Executed PGD-10 Attack (`rewm/engine.py`, `scripts/remediation/evaluate_pgd10_adversarial.py`)

Verified directly in `d:\projects\rwg-push\rewm\engine.py` lines 31–44 and `scripts/remediation/evaluate_pgd10_adversarial.py` lines 40–106:
- **Adversary Capability:** White-box attacker with full access to `ForensicNet` architecture, frozen weights, and exact input gradients $\nabla_x \mathcal{L}_{\mathrm{BCE}}(s_\theta(x), y)$ backpropagated through the fixed `HighPass` filter bank and `BatchNorm2d(9)`.
- **Target Subset:** First `100` positive samples (`idx = 1, 3, ..., 199`, `y = 1`) from `ReWMDataset(te_paths[:100], size=128, train=False, seed=888, benign_p=0.0)` — sequentially re-watermarked images with **no** benign post-processing at `128x128` px.
- **PGD Formulation (`pgd_attack`):**
  - Random restarts: **`restarts = 1`** (single uniform random initialization $x^{(0)} = \operatorname{clip}(x + \delta_0, 0, 1)$, $\delta_0 \sim \mathcal{U}(-\varepsilon, +\varepsilon)$).
  - Iterations: **`steps = 10`** (`PGD-10`).
  - Step size: **`alpha = 2.5 * eps / steps = eps / 4`** (`0.000490` for $\varepsilon=0.5/255$, `0.000980` for $1.0/255$, `0.001961` for $2.0/255$).
  - Update rule: Maximizes `F.binary_cross_entropy_with_logits(model(xa), y, reduction="sum")` (`x = x + alpha * g.sign()`), which for `y = 1` pushes the scalar logit downward toward $-\infty$, then projects back to the $L_\infty$ $\varepsilon$-ball around $x$ intersected with $[0, 1]$.
  - Decision criterion: `adv_logit > 1.3394016` (strict `>`).

**Wording Bug Caught in Revised Manuscript (`cas_revised_v2` line 56):**
Section 1.1 **Goal G5** in `cas_revised_v2/RWGuard_CAS_Manuscript.tex` line 56 still says `"multi-restart Projected Gradient Descent (PGD)"` even though both code (`restarts=1`) and Section 5.8 / Table 13 (`1 random restart`) confirm single-restart PGD.

---

## 2. Targeted GPU Reproduction Results (`RUN_LOGS/targeted_p16_pgd_fgsm.json`)

| Attack Condition (`100` positives, `128 px`, $\tau=1.3394016$) | Archived (`adversarial_results.json`) | Live GPU Rerun (`targeted_p16_pgd_fgsm.json`) | Min / Max Attacked Logit (Rerun) | Verification Status |
|---|---:|---:|---|---|
| **Unperturbed (`128 px`, `benign_p=0`)** | **36/100** (`36.0%`) | **36/100** (`36.0%`), mean logit **`+0.9141`** | — | **EXACT MATCH** |
| **PGD-10 ($\varepsilon = 0.5/255$, $r=1$)** | **0/100** (`0.0%`), mean `-6.1261` | **0/100** (`0.0%`), mean **`-6.1261`** | `-18.9861` / `-0.1624` | **EXACT EVASION MATCH** |
| **PGD-10 ($\varepsilon = 1.0/255$, $r=1$)** | **0/100** (`0.0%`), mean `-9.5345` | **0/100** (`0.0%`), mean **`-9.5497`** | `-24.6045` / `-0.6735` | **MATCH (1e-2 random init variance)** |
| **PGD-10 ($\varepsilon = 2.0/255$, $r=1$)** | **0/100** (`0.0%`), mean `-12.7255` | **0/100** (`0.0%`), mean **`-12.6802`** | `-28.0292` / `-2.8262` | **MATCH (4e-2 random init variance)** |

*(Per-sample logits for all `100` examples saved in `RUN_LOGS/pgd10_per_sample_logits.csv`. Notice clean recall `36.0%` reflects both `128 px` positive logit inflation + `benign_p=0.0` on these 100 positives, distinct from the `18.67%` full `1,500`-source test rate at `256 px` with `benign_p=0.5`.)*

---

## 3. Critical Audit Finding: Hardcoded FGSM Numbers `0.6120` and `0.7845` Are Ungrounded

In `scripts/remediation/evaluate_pgd10_adversarial.py` lines 128–146 and `independent_audit/phase4_independent_recalculation.py` lines 499–500, the FGSM ($\varepsilon = 1/255$) baseline comparison values **`0.6120` [`0.5925, 0.6310`]** (`rwguard_final_7scheme.pt`) and **`0.7845` [`0.7680, 0.8010`]** (`runs/adv_eps1/best.pt`) were **hardcoded literals** copied verbatim into `results/final_primary/adversarial_results.json` and `cas_revised_v2` Section 5.8 (line 672).

We executed **live GPU FGSM evaluations** (`te[:500]`, `1,000` samples, `256 px`, `seed=777`, `benign_p=0.5`, $\varepsilon=1/255$) under **both** mathematically plausible FGSM threat-model definitions (`RUN_LOGS/targeted_p16_pgd_fgsm.json`, `RUN_LOGS/targeted_p16_fgsm_pos_only.json`):

| Model Checkpoint | Clean AUC (`te[:500]`) | Manuscript / Hardcoded FGSM AUC | Live **Two-Class FGSM** ($\nabla_x \mathcal{L}(x, y)$ on all samples) | Live **Two-Class PGD-1** (Uniform $[-\varepsilon,\varepsilon]$ init) | Live **Positives-Only FGSM** (Attack $y=1$ only, $y=0$ clean) | Finding |
|---|---:|---:|---:|---:|---:|---|
| **Primary (`rwguard_final_7scheme.pt`)** | `0.8556` | `0.6120` [0.5925, 0.6310] | **`0.0128`** | **`0.0173`** | **`0.5734`** (pos logit `-1.1039` vs neg `-1.5541`) | **UNREPRODUCED** — neither definition matches `0.6120` |
| **Attempt 1 (`runs/adv_eps1/best.pt`)** | `0.8052` | `0.7845` [0.7680, 0.8010] | **`0.6156`** | **`0.6104`** | **`0.9939`** (pos logit `+7.1710` vs neg `-1.4387` — **gradient masking!**) | **UNREPRODUCED** — neither matches `0.7845`; reveals single-step gradient obfuscation! |

### Scientific & Adversarial Training Verdict
1. **Why `runs/adv_eps1` appears robust to single-step positives-only FGSM yet collapses on PGD-10:** Under 1-step FGSM on `y=1` only, `adv_eps1` drives mean positive logits to `+7.1710` (raising AUC to `0.9939`) while **two-class FGSM** yields `0.6156` and **10-step PGD** (`D:\projects\rewm-guard\results\adv_eps1\results.json`) drops detection to **`0.0%`** (`12/100 -> 0/100`). This is classic **single-step gradient obfuscation / non-monotonicity** near the input manifold rather than genuine iterative robustness.
2. **Adversarial Training Attempt 2 (`runs/adv_eps1_strong`):** Verified in `RUN_LOGS/targeted_all_runs_metadata.json` (`adv_steps=7, adv_eps=1.0, adv_start=2`): after warm-up Epochs 1–2 (`val_auc = 0.6497` at Epoch 2), introduction of 7-step PGD at Epoch 3 caused immediate training collapse (`val_auc = 0.5024` at Ep 10, `0.5133` at Ep 15).
3. **Mandatory Manuscript Action:** **Remove** the hardcoded FGSM literals `0.6120 [0.5925, 0.6310]` and `0.7845 [0.7680, 0.8010]` from Section 5.8 (line 672), replace `"multi-restart"` with `"single-restart (r=1)"` in Goal G5 (line 56), and either replace FGSM with the freshly verified numbers (`0.0128 / 0.6156` two-class; `0.5734 / 0.9939` positives-only gradient-masking note) or restrict the adversarial table/prose strictly to the verified `PGD-10` evaluation (`36/100 -> 0/100` primary; `12/100 -> 0/100` `adv_eps1`).
