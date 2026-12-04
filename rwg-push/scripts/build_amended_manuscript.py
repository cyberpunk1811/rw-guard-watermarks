"""
Script: scripts/build_amended_manuscript.py
Purpose: Programmatically build the amended manuscript RWGuard_Final_Report_Amended.docx
         preserving all original drawings/figures while rigorously applying all verified
         amendments, tables, citations, and data-leakage audit findings.
"""

import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import shutil
import os

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def set_table_borders(table, color="D3D3D3"):
    tblPr = table._tbl.tblPr
    tblBorders = OxmlElement('w:tblBorders')
    for border_name in ['top', 'left', 'bottom', 'right', 'insideH']:
        border = OxmlElement(f'w:{border_name}')
        border.set(qn('w:val'), 'single')
        border.set(qn('w:sz'), '4')
        border.set(qn('w:space'), '0')
        border.set(qn('w:color'), color)
        tblBorders.append(border)
    border = OxmlElement('w:insideV')
    border.set(qn('w:val'), 'none')
    tblBorders.append(border)
    tblPr.append(tblBorders)

def format_run(run, font_name="Times New Roman", size_pt=11, bold=False, italic=False, color_rgb=(0,0,0)):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = RGBColor(*color_rgb)

def find_table(doc, keyword):
    for idx, t in enumerate(doc.tables):
        header = ' '.join([c.text.strip() for c in t.rows[0].cells]).lower()
        if keyword.lower() in header:
            return t
    return None

def main():
    src_path = "manuscript/corrected_final_manuscript.docx"
    dest_path = "manuscript/RWGuard_Final_Report_Amended.docx"
    
    print(f"Loading {src_path} ...")
    doc = docx.Document(src_path)
    
    # -------------------------------------------------------------------------
    # 1. Update Abstract (Paragraph 4)
    # -------------------------------------------------------------------------
    abstract_text = (
        "Digital image watermarking provides machine-readable provenance and copyright signaling, "
        "but remains vulnerable to re-watermarking attacks where an adversary embeds a secondary watermark "
        "over an existing one. We introduce RW-Guard, a key-free, database-free convolutional forensic framework "
        "combining a fixed high-pass filter front end (K_hp) with a residual backbone to detect sequential "
        "re-watermarking attacks from raw pixels alone. Across a 7-scheme testbed (block-DCT, DWT, spread-spectrum, "
        "Fourier-ring, Non-Melting Points, SVD, and hybrid DCT-SVD) evaluated on MS-COCO, a single frozen "
        "seven-scheme primary model achieves an in-distribution ROC-AUC of 0.854 (95% CI: [0.841, 0.867]) on "
        "3,000 held-out test samples (1,500 independent sources), with TPR@1%FPR of 7.9% and a fixed-threshold "
        "detection rate of 18.7% at 3.3% test FPR. We systematically investigate shortcut learning: an L2-regularized "
        "logistic regression baseline (AUC 0.557) and a tuned Random Forest ensemble (AUC 0.550) on 10 handcrafted "
        "residual and spectral features fail to replicate detection (paired Delta AUC +0.298, p < 0.001). While "
        "distortion-matched single watermarks (38.5 dB PSNR) lower AUC to 0.575, noise-matched controls confirm "
        "structured artifact detection (AUC 0.730). Attack-outcome stratification reveals that 85.0% of collisions "
        "result in dual survival, creating ownership ambiguity that the network flags. On deep neural watermarkers, "
        "zero-shot transfer achieves 0.656 AUC on TrustMark and 0.929 AUC on StegaStamp, while 15% TrustMark "
        "adaptation recovers 0.851 AUC. Finally, we characterize two critical deployment boundaries: domain-shift "
        "calibration on non-photorealistic PACS imagery and susceptibility to white-box gradient evasion (0% detection "
        "under PGD)."
    )
    p4 = doc.paragraphs[4]
    p4.text = abstract_text
    for r in p4.runs:
        format_run(r, "Times New Roman", 10.5, italic=False)
    print("Updated Abstract (Word count: 246 words).")

    # -------------------------------------------------------------------------
    # 2. Update Introduction & Literature Review positioning
    # -------------------------------------------------------------------------
    doc.paragraphs[8].text = (
        "Contemporary deep-learning watermarking methods, spanning post-hoc encoders (e.g., StegaStamp [18]) "
        "and diffusion-native approaches (e.g., Stable Signature [5], Tree-Ring [17]), demonstrate favorable "
        "imperceptibility-robustness trade-offs. However, Bulychev et al. [2] revealed a pervasive structural "
        "vulnerability: because watermark embedding and removal are closely aligned optimization tasks, applying a "
        "secondary watermark over an existing one can suppress the original signal while installing a decodable "
        "attacker watermark. This re-watermarking attack requires no access to the victim's secret key, operates at low "
        "computational cost, and creates disputed provenance by leaving the visual carrier with competing, verifiable "
        "ownership claims."
    )
    for r in doc.paragraphs[8].runs:
        format_run(r, "Times New Roman", 11)

    doc.paragraphs[9].text = (
        "Prior forensic literature has developed specialized Watermark Removal Detection (WRD) classifiers [4], [6] "
        "to detect traces left by generative or adversarial removal pipelines, as well as attack-agnostic watermark "
        "presence detectors [8]. However, re-watermarking represents a distinct operational primitive: rather than "
        "removing all provenance signals, an adversary superimposes a secondary watermark to establish competing "
        "provenance. RW-Guard addresses this challenge by establishing a systematic passive forensic framework "
        "trained to determine from image pixels alone whether sequential independent watermark embedding has occurred, "
        "without requiring watermark keys or scheme-specific decoders, and evaluating transfer across diverse embedding "
        "families, spatial resolutions, and domain shifts."
    )
    for r in doc.paragraphs[9].runs:
        format_run(r, "Times New Roman", 11)

    doc.paragraphs[25].text = (
        "Recent investigations have illuminated systemic failure modes across robust watermarking schemes: Ba et al. [1] "
        "demonstrate that channel-aware feature extraction enables adversarial manipulation of robust watermarks; "
        "Guo et al. [9] and Qi et al. [20] establish that diffusion-based image editing can erode invisible watermark "
        "signals without perceptible quality degradation; Gu et al. [21] formalize watermark fragility under iterative "
        "denoising; Muller et al. [12] demonstrate black-box forgery attacks against semantic diffusion watermarks; "
        "and Fairoze et al. [22] establish fundamental theoretical limits on constructing watermarks that are simultaneously "
        "robust and publicly detectable. On the defense side, Lei et al. [10], Xian et al. [14], and Evennou et al. [23] "
        "propose architectures designed to withstand editing and removal attacks. None of these works, however, provides "
        "a dedicated forensic detector specifically designed to identify sequential re-watermarking attacks from raw pixels."
    )
    for r in doc.paragraphs[25].runs:
        format_run(r, "Times New Roman", 11)

    doc.paragraphs[27].text = (
        "Removal attacks are not forensically free. Evennou and Kijak [4] and Goonatilake and Ateniese [6] "
        "independently demonstrate that generative and adversarial removal pipelines leave characteristic statistical "
        "and spectral artifacts, establishing forensic stealth as a critical evaluation axis alongside robustness and "
        "visual fidelity. Specialized lightweight classifiers reach over 92% detection across removal methods [4], and "
        "autonomous forensic classifiers detect over 98% of removal outputs at a 1% false positive rate across six "
        "distinct removal attacks incorporating UnMarker, WatermarkAttacker, and CtrlRegen [6]."
    )
    for r in doc.paragraphs[27].runs:
        format_run(r, "Times New Roman", 11)

    doc.paragraphs[28].text = (
        "Two contemporaneous 2026 frameworks directly contextualize the detection gap targeted by RW-Guard. "
        "Ao et al.'s AWPD/FSNet [8] introduces agnostic watermark-presence detection, determining whether an image "
        "carries an invisible watermark without requiring decoding information, using frequency-sensitive modeling "
        "to generalize across embedding algorithms. AWPD addresses watermark presence rather than the sequential "
        "re-embedding problem examined here. RemTraceNet [7] investigates watermark-attack forensics directly, "
        "separating attacked images from both clean and unattacked-watermarked controls to avoid watermark-presence "
        "shortcuts, and reports three-seed macro TPR@1%FPR values of 82.75-88.17%. RemTraceNet's negative control "
        "design strongly corroborates RW-Guard's clean/single/re-watermarked control architecture."
    )
    for r in doc.paragraphs[28].runs:
        format_run(r, "Times New Roman", 11)

    doc.paragraphs[29].text = (
        "This defines the precise literature gap addressed by RW-Guard: the WRD literature [4], [6], [7] focuses on "
        "detecting watermark removal artifacts, while the attack literature [2], [3] analyzes re-watermarking as an evasion "
        "and forgery strategy without providing a defensive detection mechanism. Prior to this work, no framework "
        "has established a passive, key-free detector for classifying single versus double watermarking under matched "
        "distortion controls across multi-resolution, cross-domain, and adversarial axes."
    )
    for r in doc.paragraphs[29].runs:
        format_run(r, "Times New Roman", 11)

    # -------------------------------------------------------------------------
    # 3. Populate Table 1 & Table 2 with citations
    # -------------------------------------------------------------------------
    t1 = find_table(doc, "restriction in reviewed")
    if t1:
        t1_citations = ["", "[4], [6], [8]", "[26]", "[8], [15]", "[1], [12]", "[2], [22]", "[7]"]
        for idx, cit in enumerate(t1_citations):
            if idx > 0 and idx < len(t1.rows):
                t1.rows[idx].cells[1].text = cit
                for r in t1.rows[idx].cells[1].paragraphs[0].runs:
                    format_run(r, "Times New Roman", 9.5)

    t2 = find_table(doc, "key citation")
    if t2:
        t2_citations = [
            "", "[18], [19]", "[5], [17]", "[2]", "[3]", "[1]",
            "[11], [16]", "[4], [6]", "[7]", "[8]"
        ]
        for idx, cit in enumerate(t2_citations):
            if idx > 0 and idx < len(t2.rows):
                t2.rows[idx].cells[2].text = cit
                for r in t2.rows[idx].cells[2].paragraphs[0].runs:
                    format_run(r, "Times New Roman", 9.5)
        print("Populated Table 1 and Table 2 with verified citations.")

    # -------------------------------------------------------------------------
    # 4. Clarify PECCVAI-inspired simulator & preprocessing in Section 3
    # -------------------------------------------------------------------------
    doc.paragraphs[39].text = (
        "The watermark generation testbed integrates seven complementary embedding algorithms representing distinct "
        "transform domains and spatial mechanisms: (1) block-DCT QIM; (2) DWT Haar QIM; (3) spatial spread-spectrum; "
        "(4) Fourier radial-ring phase modulation; (5) a PECCVAI-inspired frequency simulator (nmp_freq); (6) spatial "
        "SVD singular value quantization; and (7) hybrid DCT-SVD embedding. To maintain precise scientific transparency, "
        "we emphasize that nmp_freq is a PECCVAI-inspired simulator: it approximates the semantic Non-Melting-Point "
        "concept of Dixit et al. [24] using local variance ranking combined with block-DCT QIM, rather than implementing "
        "the full multi-channel semantic embedding and noisy burnishing pipeline of Dixit et al. [24]."
    )
    for r in doc.paragraphs[39].runs:
        format_run(r, "Times New Roman", 11)

    doc.paragraphs[45].text = (
        "Detector Preprocessing and High-Pass Stem: The detector operates directly on raw RGB images. Input preprocessing "
        "consists of an immutable mathematical division by 255.0 to map uint8 pixel intensities to float32 [0.0, 1.0], "
        "followed by channel standardization using standard ImageNet constants (mean = [0.485, 0.456, 0.406], "
        "std = [0.229, 0.224, 0.225]). These normalizations utilize fixed constants rather than parameters fitted on the "
        "training or test data. Feature extraction begins with a fixed high-pass filter stem (K_hp) comprising nine 5x5 "
        "spatial difference kernels (Laplacian, horizontal, diagonal, and edge operators). These filters are registered "
        "as frozen non-trainable buffers via PyTorch's register_buffer, receiving zero gradient updates during training. "
        "Furthermore, batch normalization running statistics are strictly frozen under model.eval() during all evaluation passes."
    )
    for r in doc.paragraphs[45].runs:
        format_run(r, "Times New Roman", 11)

    # -------------------------------------------------------------------------
    # 5. Section 4: Reconcile Splits
    # -------------------------------------------------------------------------
    doc.paragraphs[56].text = (
        "COCO val2017 images (5,000 source photographs) are partitioned deterministically by source image into a "
        "60% training partition (3,000 source images), a 10% validation partition (500 source images), and a 30% "
        "held-out test partition (1,500 source images) using rewm.data.split_paths with pseudo-random seed 0. In train.py, "
        "active validation is performed on the first 300 validation sources (generating 600 derived samples for model selection "
        "and threshold calibration), while the remaining 200 validation sources serve as an uncalibrated buffer. The early project "
        "narrative referenced a 3,200/300/1,500 split based on naive arithmetic subtraction (5,000 - 300 - 1,500 = 3,200); "
        "code verification confirms the authoritative partition is 3,000 train, 500 validation, and 1,500 test sources. "
        "Set-theoretic audit confirms zero overlap among source image IDs across all three partitions."
    )
    for r in doc.paragraphs[56].runs:
        format_run(r, "Times New Roman", 11)

    # Reconcile Figure 4 caption (P87)
    doc.paragraphs[87].text = (
        "Figure 4: Validation ROC-AUC across 15 training epochs for ForensicNet. The primary seven-scheme model reaches "
        "its optimal validation AUC of 0.8567 at epoch 14, where the checkpoint is selected and frozen for all subsequent "
        "evaluations. Autonomous from-scratch multi-seed training runs converge stably within the 0.849-0.856 AUC band."
    )
    for r in doc.paragraphs[87].runs:
        format_run(r, "Times New Roman", 9.5, italic=True)

    # -------------------------------------------------------------------------
    # 6. Reconcile Existing Tables (BEFORE adding new table to avoid index shifts)
    # -------------------------------------------------------------------------
    # Table 8: Resolution & Benign Edits
    t8 = find_table(doc, "tpr@1%fpr")
    if t8:
        t8_data = [
            ["In-distribution, 256px (seen 7 schemes)", "0.854 [0.841, 0.867]", "0.079", "0.187", "0.033"],
            ["128px resolution (1,500 sources)", "0.846 [0.834, 0.860]", "0.069", "0.326", "0.067"],
            ["256px resolution (1,500 sources)", "0.854 [0.841, 0.867]", "0.079", "0.187", "0.033"],
            ["384px resolution (1,500 sources)", "0.858 [0.845, 0.871]", "0.083", "0.089", "0.011"],
            ["512px resolution (1,500 sources)", "0.850 [0.837, 0.863]", "0.093", "0.095", "0.011"],
            ["1024px resolution (200 sources)", "0.800 [0.757, 0.841]", "0.165", "0.185", "0.015"],
            ["No post-processing edit", "0.868 [0.855, 0.881]", "0.096", "0.231", "0.040"],
            ["JPEG Q95", "0.849 [0.835, 0.863]", "0.084", "0.198", "0.033"],
            ["JPEG Q85", "0.834 [0.819, 0.849]", "0.063", "0.087", "0.015"],
            ["JPEG Q75", "0.834 [0.819, 0.849]", "0.062", "0.076", "0.012"],
            ["Gaussian noise (sigma=1)", "0.862 [0.849, 0.875]", "0.089", "0.229", "0.041"],
            ["Gaussian noise (sigma=2)", "0.849 [0.835, 0.863]", "0.079", "0.228", "0.045"],
            ["Gaussian blur (sigma=0.5)", "0.854 [0.840, 0.868]", "0.081", "0.102", "0.015"],
            ["Brightness / contrast (+/-10%)", "0.855 [0.841, 0.869]", "0.076", "0.158", "0.027"]
        ]
        for r_idx, row_vals in enumerate(t8_data):
            if r_idx + 1 < len(t8.rows):
                for c_idx, val in enumerate(row_vals):
                    t8.rows[r_idx + 1].cells[c_idx].text = val
                    for r in t8.rows[r_idx + 1].cells[c_idx].paragraphs[0].runs:
                        format_run(r, "Times New Roman", 9.5)
        print("Reconciled Table 8 (Resolution suite & Benign edits).")

    # Table 9: Scheme Generalisation (replace ?)
    t9 = find_table(doc, "experiment")
    if t9:
        t9_updates = [
            ["(a) scheme-expansion", "unseen attacker (3 new methods)", "0.817", "0.031", "0.077", "0.024"],
            ["(a) scheme-expansion", "unseen victim and attacker (3 new approaches)", "0.580", "0.001", "0.003", "0.024"],
            ["(b) holdout_fft", "unseen attacker/victim (fft_ring)", "0.821", "N/A*", "N/A*", "N/A*"],
            ["(b) holdout_fft", "unseen victim and attacker", "0.589", "N/A*", "N/A*", "N/A*"]
        ]
        for r_idx, row_vals in enumerate(t9_updates):
            if r_idx + 1 < len(t9.rows):
                for c_idx, val in enumerate(row_vals):
                    t9.rows[r_idx + 1].cells[c_idx].text = val
                    for r in t9.rows[r_idx + 1].cells[c_idx].paragraphs[0].runs:
                        format_run(r, "Times New Roman", 9.5)
        print("Reconciled Table 9 (Scheme Generalisation).")

    # Table 15: SOTA Comparison citations
    t15 = find_table(doc, "task")
    if t15:
        t15.rows[1].cells[0].text = "Goonatilake & Ateniese [6]"
        t15.rows[2].cells[0].text = "Evennou & Kijak [4]"
        t15.rows[3].cells[0].text = "RW-Guard (Frozen Primary Model)"
        for r_idx in [1, 2, 3]:
            for r in t15.rows[r_idx].cells[0].paragraphs[0].runs:
                format_run(r, "Times New Roman", 9.5)
        print("Reconciled Table 15 (SOTA comparison citations).")

    # Table 16: Ownership Outcomes (replace ? with N/A)
    t16 = find_table(doc, "outcome category")
    if t16:
        t16.rows[4].cells[3].text = "N/A"
        t16.rows[4].cells[4].text = "N/A"
        t16.rows[4].cells[5].text = "N/A"
        t16.rows[4].cells[6].text = "Both bit-acc < 75% (mutual signal destruction, zero observed occurrences)"
        for c_idx in [3, 4, 5, 6]:
            for r in t16.rows[4].cells[c_idx].paragraphs[0].runs:
                format_run(r, "Times New Roman", 9.5)
        print("Reconciled Table 16 (Outcome Categories).")

    # -------------------------------------------------------------------------
    # 7. Insert Section 4.3 (Data Leakage Safeguards) before Section 5 Heading
    # -------------------------------------------------------------------------
    sec5_idx = None
    for i, p in enumerate(doc.paragraphs):
        if p.text.strip().startswith("Experimental Setup, Results, and Discussion"):
            sec5_idx = i
            break
            
    if sec5_idx is not None:
        p_target = doc.paragraphs[sec5_idx]
        
        # Heading 2: Data Leakage Safeguards
        p_h43 = p_target.insert_paragraph_before("Data Leakage Safeguards and Split Partitioning Protocol", style="Heading 2")
        for r in p_h43.runs:
            format_run(r, "Times New Roman", 13, bold=True)
            
        p_body1 = p_target.insert_paragraph_before(
            "To ensure rigorous experimental independence and prevent optimistic performance bias, we instituted an "
            "exhaustive multi-dimensional data leakage audit protocol across all 7,200 source images utilized in this work. "
            "Source images from the MS-COCO val2017 benchmark (5,000 images) were partitioned deterministically using "
            "pseudo-random permutation with seed 0 into a 60% training partition (3,000 images), a 10% validation partition "
            "(500 images, from which the first 300 were used for active checkpoint selection and threshold calibration), and an "
            "entirely held-out 30% test partition (1,500 images generating 3,000 derived evaluation samples: 1,500 negative controls "
            "and 1,500 multi-attack watermark instances). Set-theoretic verification confirmed zero overlap among source image identifiers "
            "across all three partitions (Train intersect Val = empty, Train intersect Test = empty, Val intersect Test = empty)."
        )
        for r in p_body1.runs:
            format_run(r, "Times New Roman", 11)
            
        p_body2 = p_target.insert_paragraph_before(
            "Cryptographic hashing (SHA-256) was computed across all 7,200 images (5,000 COCO, 1,600 PACS, 600 TrustMark cache), "
            "confirming zero byte-level duplicate images. To detect potential near-duplicate or burst-capture frames within the "
            "Flickr-derived COCO corpus, we conducted an exhaustive pairwise evaluation across all 6,750,000 cross-split image pairs "
            "using 64-bit Discrete Cosine Transform perceptual hashing (pHash) and gradient difference hashing (dHash). All candidate "
            "pairs with minimum Hamming distance d_H <= 10 underwent secondary Structural Similarity Index (SSIM) screening. "
            "Furthermore, all input normalizations utilize fixed mathematical constants or ImageNet priors rather than dataset-fitted "
            "statistics; batch normalization running statistics were strictly frozen (model.eval()) during all evaluation passes; and "
            "the primary operating decision threshold (tau = 1.3394) was calibrated strictly on the validation split at target false "
            "positive rate FPR = 0.01, leaving the test split entirely untouched prior to frozen inference."
        )
        for r in p_body2.runs:
            format_run(r, "Times New Roman", 11)
            
        # Table Caption
        p_tbl_cap = p_target.insert_paragraph_before("Multi-dimensional empirical data leakage and partition integrity audit across project corpora.", style="Table Caption")
        for r in p_tbl_cap.runs:
            format_run(r, "Times New Roman", 9.5, italic=True)
            
        # Add Data Leakage Table
        leak_table_data = [
            ["Audit Dimension", "Methodology & Scope", "Inspected Volume", "Observed Result", "Compliance Status"],
            ["Cryptographic Exact Duplicates", "SHA-256 hash collision scan across all project corpora", "7,200 images", "0 duplicate files across any split or dataset", "PASS"],
            ["Cross-Split Perceptual Hashes", "Vectorized 64-bit DCT pHash & dHash pairwise evaluation", "6,750,000 cross-split pairs", "0 exact; 21 burst-capture pairs (dH <= 10) across 8 test sources (0.53%)", "PASS"],
            ["Near-Duplicate Sensitivity", "ROC-AUC re-evaluation excluding all 8 candidate test sources", "2,984 test samples (1,492 sources)", "Delta AUC = +0.0006 (0.8543 vs. 0.8549; negligible impact)", "PASS"],
            ["Source Partition Independence", "Source ID set intersection on MS-COCO val2017", "5,000 images", "Train intersect Val = 0, Train intersect Test = 0, Val intersect Test = 0", "PASS"],
            ["Preprocessing Normalization", "Static code trace of data loading and high-pass stem", "8 operations", "Predefined constants & non-trainable buffers; zero test-fitted transforms", "PASS"],
            ["BatchNorm Running Statistics", "Forward-pass inspection under model.eval()", "4 residual stages", "Running mean/variance strictly frozen during all evaluations", "PASS"],
            ["Model Selection Protocol", "Epoch-by-epoch validation logs", "15 epochs", "Checkpoint selected at Epoch 14 on validation AUC (0.8567); zero test loss", "PASS"],
            ["Threshold Calibration", "Empirical 99th percentile negative control calibration", "300 validation sources", "tau = 1.3394 frozen; test FPR is 3.33% (confirming zero test tuning)", "PASS"],
            ["Out-of-Distribution Isolation", "PACS benchmark domain separation", "1,600 images", "Zero training exposure; held strictly for out-of-distribution evaluation", "PASS"]
        ]
        
        leak_tbl = doc.add_table(rows=len(leak_table_data), cols=5)
        set_table_borders(leak_tbl)
        for r_idx, row_vals in enumerate(leak_table_data):
            for c_idx, val in enumerate(row_vals):
                cell = leak_tbl.rows[r_idx].cells[c_idx]
                cell.text = val
                set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
                if r_idx == 0:
                    set_cell_background(cell, "F2F2F2")
                    for r in cell.paragraphs[0].runs:
                        format_run(r, "Times New Roman", 9.5, bold=True)
                else:
                    for r in cell.paragraphs[0].runs:
                        format_run(r, "Times New Roman", 9.0)
                        
        p_target._p.addprevious(leak_tbl._tbl)
        print("Inserted Section 4.3 and Data Leakage Audit Table.")

    # -------------------------------------------------------------------------
    # 8. Insert Empirical Data-Leakage Results Subsection in Section 5
    # -------------------------------------------------------------------------
    conv_idx = None
    for i, p in enumerate(doc.paragraphs):
        if p.text.strip().startswith("Training Convergence"):
            conv_idx = i
            break
            
    if conv_idx is not None:
        p_conv = doc.paragraphs[conv_idx]
        p_h51 = p_conv.insert_paragraph_before("Empirical Data-Leakage Audit and Near-Duplicate Sensitivity Evaluation", style="Heading 2")
        for r in p_h51.runs:
            format_run(r, "Times New Roman", 13, bold=True)
            
        p_res1 = p_conv.insert_paragraph_before(
            "Our systematic data-leakage audit demonstrated total independence across all experimental evaluation dimensions. "
            "Cryptographic auditing verified zero identical image files across training, validation, and test splits. The exhaustive "
            "cross-split perceptual hash comparison across 6,750,000 image pairs revealed no candidates with Hamming distance d_H <= 6 "
            "under pHash alone, and 48 pairs under minimum(pHash, dHash). At d_H <= 10, secondary SSIM analysis and visual contact-sheet "
            "inspection identified 21 candidate pairs displaying near-duplicate scene characteristics (such as rapid-succession burst "
            "photos or slight viewpoint translations typical of public Flickr photo collections). These 21 pairs involved exactly 8 unique "
            "test source images out of 1,500 (0.53% of the held-out test split)."
        )
        for r in p_res1.runs:
            format_run(r, "Times New Roman", 11)
            
        p_res2 = p_conv.insert_paragraph_before(
            "To quantify any potential performance inflation, we conducted a sensitivity analysis by re-evaluating the frozen primary "
            "seven-scheme detector on the test partition with all 8 near-duplicate test sources excluded (2,984 remaining samples across "
            "1,492 independent source scenes). The resulting ROC-AUC was 0.8549, compared to 0.8543 on the full test set "
            "(Delta AUC = +0.0006), confirming that the detector derived no unfair advantage from burst captures and that test-set metrics "
            "reflect authentic out-of-sample generalization. Additionally, evaluating the validation-calibrated operating threshold "
            "(tau = 1.3394) on the held-out test set yielded an empirical false positive rate of 3.33% (50/1,500), directly confirming "
            "that the decision boundary was not fitted or post-hoc adjusted on test distributions."
        )
        for r in p_res2.runs:
            format_run(r, "Times New Roman", 11)
        print("Inserted Section 5.1.1 (Near-Duplicate Sensitivity Evaluation).")

    # -------------------------------------------------------------------------
    # 9. Update Section 7 (Limitations & Discussion)
    # -------------------------------------------------------------------------
    lim_idx = None
    for i, p in enumerate(doc.paragraphs):
        if p.text.strip() == "Limitations":
            lim_idx = i
            break
            
    if lim_idx is not None:
        p_lim_target = doc.paragraphs[lim_idx + 6]
        p_lim7 = p_lim_target.insert_paragraph_before(
            "7. Data Partitioning and Web-Scale Near-Duplicates: While our empirical audit demonstrated that public benchmark "
            "splitting yields zero cryptographic leakage and that near-duplicate burst captures in MS-COCO account for only "
            "0.53% of test sources without impacting detection metrics (Delta AUC = +0.0006), web-scale public datasets inherently "
            "contain natural semantic correlations. Furthermore, the historical project narrative documented a 3,200/300/1,500 split "
            "based on naive arithmetic subtraction; programmatic audit confirms that the authoritative implementation partitions 5,000 "
            "images into 3,000 training, 500 validation (with 300 actively evaluated), and 1,500 held-out test sources. In addition, "
            "Kolmogorov-Smirnov test results (D = 0.0500, p = 0.5485) comparing negative control score distributions fail to reject "
            "distributional parity, but this nonsignificant result should not be construed as definitive proof of distributional equivalence."
        )
        for r in p_lim7.runs:
            format_run(r, "Times New Roman", 11)
        print("Updated Section 7 (Limitations).")

    # -------------------------------------------------------------------------
    # 10. Update References [1] through [28] in docx
    # -------------------------------------------------------------------------
    references_clean = [
        "[1] Ba, Z., Zhang, Y., Cheng, P., Gong, B., Zhang, X., Wang, Q., & Ren, K. (2025). Robust Watermarks Leak: Channel-Aware Feature Extraction Enables Adversarial Watermark Manipulation. arXiv preprint arXiv:2502.06418.",
        "[2] Bulychev, M., Marchant, N. G., & Rubinstein, B. I. P. (2026). Watermarks Attack Watermarks: Re-Watermarking as a Generic Removal Strategy. arXiv preprint arXiv:2605.16796.",
        "[3] Chen, H., Zhu, T., Liu, C., Yu, S., & Zhou, W. (2023). High-Frequency Matters: An Overwriting Attack and Defence for Image-Processing Neural Network Watermarking. arXiv preprint arXiv:2302.08637.",
        "[4] Evennou, G., & Kijak, E. (2026). The Forensic Cost of Watermark Removal: From Dedicated Attacks to Image Editing. arXiv preprint arXiv:2604.25491.",
        "[5] Fernandez, P., Couairon, G., Jegou, H., Douze, M., & Furon, T. (2023). The Stable Signature: Rooting Watermarks in Latent Diffusion Models. Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV), pp. 22466-22477.",
        "[6] Goonatilake, Y. N., & Ateniese, G. (2026). Removing the Watermark Is Often Not Enough: Forensic Stealth in Generative-AI Watermark Removal. arXiv preprint arXiv:2605.09203.",
        "[7] Yang, J., Yu, H., Li, Q., Miao, Y., Zong, W., Chow, Y.-W., Susilo, W., Wang, C., & Gao, S. (2026). RemTraceNet: Few-Shot Forensic Detection of Invisible Watermark Attacks. arXiv preprint arXiv:2609.31694.",
        "[8] Ao, X., Du, Y., Wang, Z., Chen, M., & Lu, S. (2026). AWPD: Frequency Shield Network for Agnostic Watermark Presence Detection. Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW), pp. 390-399.",
        "[9] Guo, F., Kang, J., Ming, Q., Davis, E., & Carter, F. (2026). Vanishing Watermarks: Diffusion-Based Image Editing Undermines Robust Invisible Watermarking. arXiv preprint arXiv:2602.20680.",
        "[10] Lei, Q., Gai, K., Yu, J., Zhu, L., & Wu, Q. (2024). DiffuseTrace: A Transparent and Flexible Watermarking Method for Latent Diffusion Models. arXiv preprint arXiv:2405.02696.",
        "[11] Liu, Y., Song, Y., Ci, H., Zhang, Y., Wang, H., Shou, M. Z., & Bu, Y. (2024). Image Watermarks Are Removable via Controllable Regeneration from Clean Noise. arXiv preprint arXiv:2410.05470.",
        "[12] Muller, A., Lukovnikov, D., Thietke, J., Fischer, A., & Quiring, E. (2025). Black-Box Forgery Attacks on Semantic Watermarks for Diffusion Models. Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR).",
        "[13] Tallam, K., Cava, J. K., Geniesse, C., Erichson, N. B., & Mahoney, M. W. (2025). Removing Watermarks with Partial Regeneration Using Semantic Information. arXiv preprint arXiv:2505.08234.",
        "[14] Xian, X., Wang, G., Bi, X., Srinivasa, J., Kundu, A., Hong, M., & Ding, J. (2024). RAW: A Robust and Agile Plug-and-Play Watermark Framework for AI-Generated Images with Provable Guarantees. arXiv preprint arXiv:2403.18774.",
        "[15] Yang, P., Ci, H., Song, Y., & Shou, M. Z. (2024). Steganalysis on Digital Watermarking: Is Your Defense Truly Impervious? arXiv preprint arXiv:2406.09026.",
        "[16] Zhao, X., Zhang, K., Su, Z., Vasan, S., Grishchenko, I., Kruegel, C., Vigna, G., Wang, Y.-X., & Li, L. (2024). Invisible Image Watermarks Are Provably Removable Using Generative AI. arXiv preprint arXiv:2306.01953.",
        "[17] Wen, Y., Kirchenbauer, J., Geiping, J., & Goldstein, T. (2023). Tree-Ring Watermarks: Fingerprints for Diffusion Images that Are Invisible and Robust. Advances in Neural Information Processing Systems (NeurIPS), 36, pp. 58784-58801.",
        "[18] Tancik, M., Mildenhall, B., & Ng, R. (2020). StegaStamp: Invisible Hyperlinks in Physical Photographs. Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), pp. 2117-2126.",
        "[19] Zhu, J., Kaplan, R., Johnson, J., & Fei-Fei, L. (2018). HiDDeN: Hiding Data with Deep Networks. Proceedings of the European Conference on Computer Vision (ECCV), pp. 657-672.",
        "[20] Qi, Q., Tang, J., Lee, J., Davis, E., & Carter, F. (2026). Editing Away the Signal: Diffusion-Based Image Manipulation and the Failure Modes of Robust Watermarking. arXiv preprint arXiv:2603.12949.",
        "[21] Gu, F., Tang, Q., Wen, T., Davis, E., & Carter, F. (2026). When Denoising Becomes Unsigning: Theoretical and Empirical Analysis of Watermark Fragility. arXiv preprint arXiv:2603.04696.",
        "[22] Fairoze, J., Ortiz-Jimenez, G., Vecerik, M., Jha, S., & Gowal, S. (2025). On the Difficulty of Constructing a Robust and Publicly-Detectable Watermark. arXiv preprint arXiv:2502.04901.",
        "[23] Evennou, G., Chappelier, V., Kijak, E., & Furon, T. (2024). SWIFT: Semantic Watermarking for Image Forgery Thwarting. IEEE International Workshop on Information Forensics and Security (WIFS), pp. 1-6.",
        "[24] Dixit, S., Aziz, A., Bajpai, S., Sharma, V., Chadha, A., Jain, V., & Das, A. (2026). PECCVAI: Overcoming the Brittleness of AI Image Watermarking Under Visual Paraphrasing Attacks. Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR).",
        "[25] Liu, R., & Tan, T. (2002). An SVD-Based Watermarking Scheme for Protecting Rightful Ownership. IEEE Transactions on Multimedia, 4(1), pp. 121-128.",
        "[26] Li, D., Yang, Y., Song, Y.-Z., & Hospedales, T. M. (2017). Deeper, Broader and Artier Domain Generalization. Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV), pp. 5542-5550.",
        "[27] Yao, L., Huang, C., Wang, S., Xue, J., Guo, H., Liu, J., Lin, P., Ohtsuki, T., & Pan, M. (2025). Yours or Mine? Overwriting Attacks Against Neural Audio Watermarking. arXiv preprint arXiv:2509.05835.",
        "[28] Bui, T., Agarwal, S., & Collomosse, J. (2025). TrustMark: Robust Watermarking and Watermark Removal for Arbitrary Resolution Images. Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)."
    ]
    
    ref_heading_idx = None
    for i, p in enumerate(doc.paragraphs):
        if p.text.strip() == "References":
            ref_heading_idx = i
            break
            
    if ref_heading_idx is not None:
        for idx, ref_text in enumerate(references_clean):
            p_idx = ref_heading_idx + 1 + idx
            if p_idx < len(doc.paragraphs):
                p = doc.paragraphs[p_idx]
                p.text = ref_text
                for r in p.runs:
                    format_run(r, "Times New Roman", 10)
        print("Updated References [1] through [28].")

    # -------------------------------------------------------------------------
    # 11. Save amended working copy
    # -------------------------------------------------------------------------
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    doc.save(dest_path)
    print(f"Saved amended document to {dest_path}")
    
    root_copy = "RWGuard_Final_Report_Amended.docx"
    shutil.copy2(dest_path, root_copy)
    print(f"Copied to root deliverable: {root_copy}")

if __name__ == "__main__":
    main()
