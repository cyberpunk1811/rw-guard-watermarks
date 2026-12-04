import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

OUT_DIR = Path(r"d:\projects\rwg-push\submission\cas_revised_v2\figures")
OUT_DIR.mkdir(parents=True, exist_ok=True)
ROOT = Path(r"d:\projects\rwg-push")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 8.5,
    "figure.dpi": 150,
    "savefig.dpi": 400,
})


def save_both(fig, stem):
    fig.savefig(OUT_DIR / f"{stem}.png", dpi=400, bbox_inches="tight", pad_inches=0.12)
    fig.savefig(OUT_DIR / f"{stem}.pdf", bbox_inches="tight", pad_inches=0.12)
    plt.close(fig)


def draw_box(ax, x, y, w, h, title, body, fc="#F8FAFC", ec="#334155", title_color="#0F172A", lw=1.4, body_fs=7.8):
    box = FancyBboxPatch(
        (x + 0.006, y + 0.006), w - 0.012, h - 0.012,
        boxstyle="round,pad=0.006,rounding_size=0.016",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=2
    )
    ax.add_patch(box)
    if title and body:
        title_y = y + h - 0.028
        ax.text(x + w / 2, title_y, title, ha="center", va="top",
                fontsize=9.1, fontweight="bold", color=title_color, zorder=3)
        body_center_y = (y + (title_y - 0.038)) / 2
        ax.text(x + w / 2, body_center_y, body, ha="center", va="center",
                fontsize=body_fs, color="#1E293B", linespacing=1.28, zorder=3)
    elif title or body:
        txt = title if title else body
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center",
                fontsize=body_fs if not title else 9.0,
                fontweight="bold" if title else "normal",
                color=title_color, zorder=3)


def draw_arrow(ax, x1, y1, x2, y2, color="#475569", lw=1.5, rad=0.0):
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle="-|>,head_length=5.5,head_width=3.5",
        connectionstyle=f"arc3,rad={rad}",
        color=color, linewidth=lw, zorder=4
    )
    ax.add_patch(arr)


def make_figure1():
    fig, ax = plt.subplots(figsize=(13.5, 6.2))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(0.5, 0.965, "RW-Guard: Key-Free Sequential Re-Watermarking Forensic Pipeline",
            ha="center", va="top", fontsize=12.5, fontweight="bold", color="#0F172A")

    # Column 1: Data Generation
    draw_box(ax, 0.015, 0.72, 0.27, 0.17,
             "1. Disjoint Source Split",
             "MS-COCO val2017 (N = 5,000)\nTrain: 3,000 | Val: 500 | Test: 1,500\nSplit by unique image_id (zero overlap)",
             fc="#EFF6FF", ec="#2563EB", title_color="#1E3A8A", body_fs=7.6)

    draw_box(ax, 0.015, 0.44, 0.27, 0.23,
             "Label 0: Negative Controls",
             "Default benchmark: 50% clean / 50% single\n(7 classical families in W)\nPlus single-only & distortion-matched\nshortcut controls (AUC 0.7276 / 0.8087)",
             fc="#ECFDF5", ec="#059669", title_color="#065F46", body_fs=7.5)

    draw_box(ax, 0.015, 0.16, 0.27, 0.23,
             "Label 1: Re-Watermarked",
             "Victim embed: Iv = Embed(I, Wv, kv)\nAttacker embed: X = Embed(Iv, Wa, ka)\n49 (Wv, Wa) pairs; independent keys\nRandom strengths & 32-bit payloads",
             fc="#FFF7ED", ec="#EA580C", title_color="#9A3412", body_fs=7.5)

    draw_box(ax, 0.015, 0.02, 0.27, 0.10,
             "",
             "Benign edits (p = 0.5): JPEG 75/85/95,\nGaussian noise, blur, brightness/contrast",
             fc="#F1F5F9", ec="#64748B", body_fs=7.5)

    # Column 2: ForensicNet Architecture
    arch_bg = FancyBboxPatch((0.32, 0.10), 0.36, 0.80,
                             boxstyle="round,pad=0.008,rounding_size=0.018",
                             facecolor="#F8FAFC", edgecolor="#1E293B", linewidth=1.6, zorder=1)
    ax.add_patch(arch_bg)
    ax.text(0.50, 0.885, "2. Key-Free ForensicNet (2,466,099 Params)",
            ha="center", va="top", fontsize=9.8, fontweight="bold", color="#0F172A", zorder=3)

    draw_box(ax, 0.335, 0.68, 0.33, 0.15,
             "Fixed HighPass + BN (0 HP Params)",
             "Input X in [0,1] -> x255 -> 5x5 KV, horz, vert\n2nd-order filters per RGB channel -> 9 ch -> BN(9)",
             fc="#EEF2FF", ec="#4F46E5", title_color="#312E81", body_fs=7.5)

    draw_box(ax, 0.335, 0.505, 0.33, 0.145,
             "Full-Resolution ConvStem",
             "Conv3x3(9->32) + BN + ReLU -> Conv3x3(32->32)\nPreserves HF artifacts (128x128 train crops)",
             fc="#FFFFFF", ec="#475569", body_fs=7.5)

    draw_box(ax, 0.335, 0.33, 0.33, 0.145,
             "Four Residual Downsampling Stages",
             "ResBlocks (stride 2): 32 -> 64 -> 128 -> 256 -> 256\nAdamW + OneCycleLR (15 epochs, bs = 32)",
             fc="#FFFFFF", ec="#475569", body_fs=7.5)

    draw_box(ax, 0.335, 0.125, 0.33, 0.175,
             "Resolution-Agnostic Pooling & Logit",
             "Concat[GAP, GMP] -> 512-d -> Dropout(0.2)\nLinear(512, 1) -> scalar logit s(X)\nAccepts 128, 256, 384, 512, 1024 px directly",
             fc="#FAF5FF", ec="#7C3AED", title_color="#4C1D95", body_fs=7.5)

    # Column 3: Calibration & Evaluation
    draw_box(ax, 0.715, 0.65, 0.27, 0.25,
             "3. Frozen Checkpoint & Calibration",
             "Frozen Seed 0 Epoch 14 checkpoint\n(rwguard_final_7scheme.pt)\nVal AUC = 0.8483 (seed=123 loop)\nVal AUC = 0.8567 (seed=777 cal.)\nFixed threshold tau = 1.3394016",
             fc="#FEFCE8", ec="#CA8A04", title_color="#854D0E", body_fs=7.5)

    draw_box(ax, 0.715, 0.35, 0.27, 0.26,
             "4. Multi-Regime Evaluation",
             "COCO 256px Test: AUC 0.8543 (n=3,000)\nFixed tau: 18.67% TPR @ 3.33% FPR\nMulti-res (128-1024px) & 11 benign edits\nCross-domain PACS (Photo/Art/Cartoon/Sketch)\nHoldouts (DCT, FFT) & Neural (Stega/TrustMark)",
             fc="#F0FDF4", ec="#16A34A", title_color="#14532D", body_fs=7.3)

    draw_box(ax, 0.715, 0.125, 0.27, 0.19,
             "5. Limitations & Boundaries",
             "Low TPR@1%FPR (7.87%) on mixed controls\nWhite-box PGD-10 (0% at eps>=0.5/255)\nUnseen FFT victim+attacker (0.589 AUC)\nNo key/database needed at inference",
             fc="#FEF2F2", ec="#DC2626", title_color="#7F1D1D", body_fs=7.3)

    # Arrows
    draw_arrow(ax, 0.15, 0.72, 0.15, 0.67, "#2563EB")
    draw_arrow(ax, 0.015, 0.80, 0.005, 0.27, "#2563EB", rad=0.16)
    draw_arrow(ax, 0.285, 0.55, 0.335, 0.75, "#059669")
    draw_arrow(ax, 0.285, 0.27, 0.335, 0.72, "#EA580C")
    draw_arrow(ax, 0.50, 0.68, 0.50, 0.65)
    draw_arrow(ax, 0.50, 0.505, 0.50, 0.475)
    draw_arrow(ax, 0.50, 0.33, 0.50, 0.30)
    draw_arrow(ax, 0.665, 0.21, 0.715, 0.76, "#4F46E5", rad=-0.10)
    draw_arrow(ax, 0.85, 0.65, 0.85, 0.61, "#CA8A04")
    draw_arrow(ax, 0.85, 0.35, 0.85, 0.315, "#64748B")

    save_both(fig, "figure1")


def make_figure2():
    fig, ax = plt.subplots(figsize=(12.2, 5.2))
    ax.set_xlim(-0.02, 1.02)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(0.50, 0.965, "MS-COCO val2017 Source-Disjoint Partitioning (N = 5,000 Independent Sources)",
            ha="center", va="top", fontsize=11.5, fontweight="bold", color="#0F172A")

    draw_box(ax, 0.23, 0.75, 0.54, 0.15,
             "MS-COCO val2017 Corpus (5,000 Unique image_ids)",
             "0 exact duplicates across splits; 21 near-dup pairs out of 6.75M (8 test sources, delta AUC +0.0006)",
             fc="#EFF6FF", ec="#2563EB", title_color="#1E3A8A", body_fs=8.0)

    draw_box(ax, -0.01, 0.31, 0.32, 0.35,
             "Training Split (60%)",
             "3,000 independent source images\nDynamic on-the-fly generation\n128x128 random crop + horizontal flip\nLabel 0: 50% clean / 50% single wm\nLabel 1: 2-wm + benign edits (p=0.5)",
             fc="#F0FDF4", ec="#16A34A", title_color="#14532D", body_fs=7.9)

    draw_box(ax, 0.34, 0.31, 0.32, 0.35,
             "Validation Split (10%)",
             "500 source images (300 active subset)\n600 derived validation samples\nEpoch selection (seed=123: AUC 0.8483)\ntau calibration (seed=777: AUC 0.8567)\ntau = 1.3394016 @ 1% Val FPR",
             fc="#FEFCE8", ec="#CA8A04", title_color="#854D0E", body_fs=7.9)

    draw_box(ax, 0.69, 0.31, 0.32, 0.35,
             "Held-Out Test Split (30%)",
             "1,500 independent source images\n3,000 samples (256px primary)\nNegatives: 762 clean + 738 single (seed=777)\nPositives: 1,500 re-watermarked\nPlus single-only & PACS external tests",
             fc="#FFF7ED", ec="#EA580C", title_color="#9A3412", body_fs=7.9)

    draw_box(ax, 0.08, 0.03, 0.84, 0.20,
             "Strict Source-Level Isolation & Held-Out External Suites",
             "S_train ∩ S_val = ∅,   S_train ∩ S_test = ∅,   S_val ∩ S_test = ∅\nZero test sources used for training or tau calibration  |  Cross-domain PACS: 200 sources/domain (400 samples/domain)",
             fc="#F8FAFC", ec="#475569", title_color="#0F172A", body_fs=8.0)

    draw_arrow(ax, 0.35, 0.75, 0.15, 0.66, "#16A34A")
    draw_arrow(ax, 0.50, 0.75, 0.50, 0.66, "#CA8A04")
    draw_arrow(ax, 0.65, 0.75, 0.85, 0.66, "#EA580C")
    draw_arrow(ax, 0.50, 0.31, 0.50, 0.23, "#475569")

    save_both(fig, "figure2")


def make_figure4():
    # Authentic 15-epoch convergence curves from runs/seed0,1,2/history.json
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3))
    colors = ["#1D4ED8", "#059669", "#D97706"]
    labels = ["Seed 0 (primary)", "Seed 1", "Seed 2"]

    for idx, (sdir, col, lab) in enumerate(zip(["seed0", "seed1", "seed2"], colors, labels)):
        hist = json.loads((ROOT / "runs" / sdir / "history.json").read_text())
        ep = [h["epoch"] for h in hist]
        loss = [h["train_loss"] for h in hist]
        vauc = [h["val_auc"] for h in hist]
        ax1.plot(ep, loss, marker="o", ms=3.5, lw=1.8, color=col, label=lab)
        ax2.plot(ep, vauc, marker="s", ms=3.5, lw=1.8, color=col, label=lab)
        if idx == 0:
            best_row = max(hist, key=lambda h: h["val_auc"])
            ax2.scatter([best_row["epoch"]], [best_row["val_auc"]], s=75, color="#DC2626", zorder=5,
                        label=f"Selected ckpt (Ep {best_row['epoch']}: {best_row['val_auc']:.4f})")
            ax2.annotate(f"Ep {best_row['epoch']}\nAUC {best_row['val_auc']:.4f}\n(seed=123)",
                         xy=(best_row["epoch"], best_row["val_auc"]),
                         xytext=(10.2, 0.785),
                         arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.1),
                         fontsize=8.0, color="#991B1B",
                         bbox=dict(boxstyle="round,pad=0.25", fc="#FEF2F2", ec="#DC2626", lw=0.8))

    ax1.set_title("(a) Training BCE Loss (15 Epochs)")
    ax1.set_xlabel("Epoch")
    ax1.set_ylabel("Training BCE Loss")
    ax1.set_xticks(range(1, 16, 2))
    ax1.grid(True, ls="--", alpha=0.35)
    ax1.legend(frameon=True, loc="upper right")

    ax2.set_title("(b) Validation ROC-AUC (va[:300], seed=123)")
    ax2.set_xlabel("Epoch")
    ax2.set_ylabel("Validation ROC-AUC")
    ax2.set_xticks(range(1, 16, 2))
    ax2.set_ylim(0.52, 0.88)
    ax2.grid(True, ls="--", alpha=0.35)
    ax2.legend(frameon=True, loc="lower right", fontsize=8.0)

    fig.suptitle("Reproducible 15-Epoch Training Convergence Across Independent Random Seeds (7-Scheme Primary)",
                 fontsize=11.0, fontweight="bold", y=1.02)
    fig.tight_layout()
    save_both(fig, "figure4")


def make_figure5():
    res_data = json.loads((ROOT / "results/final_primary/resolution_results.json").read_text())["resolutions"]
    res_keys = ["128px", "256px", "384px", "512px", "1024px"]
    x = np.arange(len(res_keys))
    aucs = [res_data[k]["roc_auc"] for k in res_keys]
    ci_lo = [res_data[k]["bootstrap_ci_95"]["roc_auc"]["ci_95"][0] for k in res_keys]
    ci_hi = [res_data[k]["bootstrap_ci_95"]["roc_auc"]["ci_95"][1] for k in res_keys]
    tpr_fix = [res_data[k]["tpr_fixed_thr"] for k in res_keys]
    fpr_fix = [res_data[k]["fpr_fixed_thr"] for k in res_keys]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.3))
    ax1.fill_between(x, ci_lo, ci_hi, color="#93C5FD", alpha=0.35, label="95% Source Bootstrap CI")
    ax1.plot(x, aucs, marker="o", lw=2.2, color="#1D4ED8", label="ROC-AUC")
    for xi, val, rk in zip(x, aucs, res_keys):
        n_lbl = "n=1,500 src" if rk != "1024px" else "n=200 src"
        dy = 0.014 if rk != "1024px" else 0.044
        ax1.text(xi, val + dy, f"{val:.4f}\n({n_lbl})", ha="center", va="bottom", fontsize=7.8, color="#1E3A8A")
    ax1.set_xticks(x)
    ax1.set_xticklabels(res_keys)
    ax1.set_ylim(0.73, 0.915)
    ax1.set_ylabel("ROC-AUC")
    ax1.set_xlabel("Evaluation Image Resolution")
    ax1.set_title("(a) Resolution-Agnostic Discrimination (ROC-AUC)")
    ax1.grid(True, ls="--", alpha=0.35)
    ax1.legend(loc="lower left", frameon=True)

    w = 0.36
    b1 = ax2.bar(x - w/2, [v*100 for v in tpr_fix], width=w, color="#059669", label="TPR @ fixed tau=1.3394 (%)")
    b2 = ax2.bar(x + w/2, [v*100 for v in fpr_fix], width=w, color="#EA580C", label="FPR @ fixed tau=1.3394 (%)")
    for bar in b1:
        h = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2, h + 0.6, f"{h:.1f}%", ha="center", va="bottom", fontsize=7.8)
    for bar in b2:
        h = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2, h + 0.6, f"{h:.1f}%", ha="center", va="bottom", fontsize=7.8)
    ax2.set_xticks(x)
    ax2.set_xticklabels(res_keys)
    ax2.set_ylim(0, 39)
    ax2.set_ylabel("Rate at Fixed Threshold tau (%)")
    ax2.set_xlabel("Evaluation Image Resolution")
    ax2.set_title("(b) Fixed-Threshold Calibration Shift Across Scales")
    ax2.grid(True, axis="y", ls="--", alpha=0.35)
    ax2.legend(loc="upper right", frameon=True)

    fig.suptitle("Multi-Resolution Generalization of Frozen Primary ForensicNet (MS-COCO Held-Out Test)",
                 fontsize=11.0, fontweight="bold", y=1.02)
    fig.tight_layout()
    save_both(fig, "figure5")


def make_figure6():
    pacs = json.loads((ROOT / "results/final_primary/pacs_results.json").read_text())["pacs_calibration"]["domains"]
    keys = ["photo", "art_painting", "cartoon", "sketch"]
    names = ["Photo", "Art Painting", "Cartoon", "Sketch"]
    aucs = [pacs[k]["roc_auc"] for k in keys]
    auc_err_lo = [pacs[k]["roc_auc"] - pacs[k]["confidence_intervals_photo_thr"]["auc"]["ci_95"][0] for k in keys]
    auc_err_hi = [pacs[k]["confidence_intervals_photo_thr"]["auc"]["ci_95"][1] - pacs[k]["roc_auc"] for k in keys]
    tprs = [pacs[k]["photo_fixed_tpr"] for k in keys]
    fprs = [pacs[k]["photo_fixed_fpr"] for k in keys]

    x = np.arange(len(keys))
    w = 0.26
    fig, ax = plt.subplots(figsize=(9.2, 4.6))
    b1 = ax.bar(x - w, aucs, width=w, yerr=[auc_err_lo, auc_err_hi], capsize=3,
                color="#2563EB", label="ROC-AUC (95% CI)")
    b2 = ax.bar(x, tprs, width=w, color="#059669", label="TPR @ fixed tau=1.3394")
    b3 = ax.bar(x + w, fprs, width=w, color="#EA580C", label="FPR @ fixed tau=1.3394")

    for i, bar in enumerate(b1):
        top = aucs[i] + auc_err_hi[i]
        ax.text(bar.get_x() + bar.get_width()/2, top + 0.015, f"{aucs[i]:.4f}",
                ha="center", va="bottom", fontsize=8.3, fontweight="bold", color="#1E3A8A")
    for bar in b2:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, h + 0.012, f"{h:.3f}",
                ha="center", va="bottom", fontsize=8.0, color="#065F46")
    for bar in b3:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, h + 0.012, f"{h:.3f}",
                ha="center", va="bottom", fontsize=8.0, color="#9A3412")

    ax.set_xticks(x)
    ax.set_xticklabels([f"{n}\n(n=200 src / 400)" for n in names])
    ax.set_ylim(0, 1.06)
    ax.set_ylabel("Score / Detection Rate")
    ax.grid(True, axis="y", ls="--", alpha=0.35)
    # Place legend completely above plot area so Sketch 0.8247 is never overlapped
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.13), ncol=3, frameon=True)
    fig.suptitle("Cross-Domain Generalization on PACS (Zero Fine-Tuning on Non-Photo Domains)",
                 fontsize=11.0, fontweight="bold", y=1.07)
    fig.tight_layout()
    save_both(fig, "figure6")


def make_figure7():
    adv = json.loads((ROOT / "results/final_primary/adversarial_results.json").read_text())["pgd10_evaluation"]
    labels = ["Clean\n(Unperturbed)", "PGD-10\neps = 0.5/255", "PGD-10\neps = 1.0/255", "PGD-10\neps = 2.0/255"]
    rates = [
        adv["clean_positives_detected"] * 100.0,
        adv["results"]["PGD-10 eps=0.5/255 (r=1)"]["detection_rate"] * 100.0,
        adv["results"]["PGD-10 eps=1.0/255 (r=1)"]["detection_rate"] * 100.0,
        adv["results"]["PGD-10 eps=2.0/255 (r=1)"]["detection_rate"] * 100.0,
    ]
    mean_logits = [
        None,
        adv["results"]["PGD-10 eps=0.5/255 (r=1)"]["mean_attacked_logit"],
        adv["results"]["PGD-10 eps=1.0/255 (r=1)"]["mean_attacked_logit"],
        adv["results"]["PGD-10 eps=2.0/255 (r=1)"]["mean_attacked_logit"],
    ]

    x = np.arange(len(labels))
    fig, ax = plt.subplots(figsize=(7.6, 4.3))
    cols = ["#16A34A", "#DC2626", "#DC2626", "#DC2626"]
    bars = ax.bar(x, rates, width=0.52, color=cols)
    for idx, bar in enumerate(bars):
        h = bar.get_height()
        if idx == 0:
            txt = f"{h:.1f}%\n(36 / 100)"
        else:
            txt = f"0.0% (0 / 100)\nmean logit: {mean_logits[idx]:.2f}"
        ax.text(bar.get_x() + bar.get_width()/2, h + 1.5, txt,
                ha="center", va="bottom", fontsize=8.3, color="#0F172A")

    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 48)
    ax.set_ylabel("Positive Detection Rate @ tau = 1.3394 (%)")
    ax.set_title("White-Box L_inf PGD-10 Evasion Against Undefended Primary ForensicNet (n=100, 128 px)")
    ax.grid(True, axis="y", ls="--", alpha=0.35)
    fig.tight_layout()
    save_both(fig, "figure7")


if __name__ == "__main__":
    make_figure1()
    make_figure2()
    make_figure4()
    make_figure5()
    make_figure6()
    make_figure7()
    print("Generated all revised PDF + 400 DPI PNG figures cleanly in", OUT_DIR)
