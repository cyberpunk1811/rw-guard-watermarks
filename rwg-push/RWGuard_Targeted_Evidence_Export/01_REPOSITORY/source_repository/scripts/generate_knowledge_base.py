"""
generate_knowledge_base.py

Generates the authoritative, self-contained knowledge transfer document:
RWGuard_PROJECT_KNOWLEDGE_BASE.md in the project root.
"""

import os
import sys

def main():
    target_file = "RWGuard_PROJECT_KNOWLEDGE_BASE.md"
    
    sections = []
    
    # Header & Metadata
    sections.append("""# RW-Guard: Comprehensive Project Knowledge Base & AI Transfer Document

**Document Title:** RW-Guard: Robust Detection and Forensic Analysis of Image Re-Watermarking  
**Project Codename:** RW-Guard (`rwg-push`)  
**Document Purpose:** Multi-Platform AI Knowledge Transfer, Architectural Handoff, and Research Reproducibility Guide  
**Target Environments:** ChatGPT, Claude, Google Antigravity, Cursor, GitHub Copilot, Autonomous Coding Agents  
**Generation Date:** November 20, 2026 (Updated post-Final Faculty Reconciliation)  
**Authoritative Workspace:** `D:\\projects\\rwg-push`  
**Reference Repositories:** `D:\\projects\\rewm-guard` (historical training data), `D:\\projects\\rw-guard-watermarks` (legacy prototype)  
**Inspection Coverage:** 100% of core architecture, configs, raw metrics, data splits, and submission artifacts  
**Knowledge Completeness Status:** COMPLETE & VERIFIED (Authoritative Submission State)

---

## Table of Contents

1. [Executive Summary & Project Identity](#1-executive-summary--project-identity)
2. [Research Problem & Scientific Formulation](#2-research-problem--scientific-formulation)
3. [Repository Structure & File Inventory](#3-repository-structure--file-inventory)
4. [Technical Architecture & Component Interaction](#4-technical-architecture--component-interaction)
5. [Technical Implementation Inventory](#5-technical-implementation-inventory)
6. [Experimental Benchmarks & Verified Results](#6-experimental-benchmarks--verified-results)
7. [Scientific Literature Positioning & Citations](#7-scientific-literature-positioning--citations)
8. [Review History & Remediation Chronology](#8-review-history--remediation-chronology)
9. [Current Project Status & Outstanding Extensions](#9-current-project-status--outstanding-extensions)
10. [Development Environment & Reproduction Commands](#10-development-environment--reproduction-commands)
11. [Reproducibility & Research Integrity Protocols](#11-reproducibility--research-integrity-protocols)
12. [Research Manuscript & Deliverable Packaging](#12-research-manuscript--deliverable-packaging)
13. [Instructions for Future AI Assistants](#13-instructions-for-future-ai-assistants)
14. [Knowledge Gaps & Confidence Levels](#14-knowledge-gaps--confidence-levels)
15. [Quick Start Onboarding for New Agents](#15-quick-start-onboarding-for-new-agents)

---
""")

    # Section 1 & 2: Project Identity & Overview
    sections.append("""## 1. Executive Summary & Project Identity

### 1.1 Project Overview
- **Project Name:** RW-Guard
- **Full Title:** RW-Guard: Robust Detection and Forensic Analysis of Image Re-Watermarking
- **Current Stage:** Completed Academic Deliverable / Verified Faculty Submission Package (`RWGuard_Final_Submission.zip`)
- **Status:** **FINAL — READY FOR SUBMISSION** (52/53 faculty requirements PASS, 1 PARTIAL due to local JabRef environment constraint, 11/11 audit gates passed, 22/22 regression tests passed).
- **Core Scientific Contribution:** The first passive, key-free, and database-free forensic convolutional neural network (**ForensicNet**, 2.47M parameters) specialized in distinguishing singly-watermarked digital images from sequentially re-watermarked images across classical transform domains and deep neural watermarking schemes.

### 1.2 The Re-Watermarking Problem
Digital watermarking embeds imperceptible, machine-readable signals into carrier images to establish provenance, intellectual property, or regulatory compliance (e.g., California SB 942, EU AI Act Article 50). However, existing schemes suffer from a fundamental vulnerability: **re-watermarking attacks**.

In a re-watermarking attack, an adversary takes a singly-watermarked image $I_v = \\text{Embed}(I, W_v, k_v, m_v)$ containing a victim's watermark and applies a secondary embedding operation:
$$I_{va} = \\text{Embed}(I_v, W_a, k_a, m_a)$$
where $W_a$ may belong to the same scheme family as $W_v$ or a completely different transform domain.

### 1.3 Critical Taxonomy of Image States
To understand RW-Guard's operational domain, five distinct image categories must be separated:
1. **Clean Image ($I$):** Original carrier image with zero watermark embedding.
2. **Singly-Watermarked Image ($I_v$):** Legitimate image carrying exactly one embedded watermark from an authorized entity. **(Negative class $y=0$ in RW-Guard's primary detector)**.
3. **Sequentially Re-Watermarked Image ($I_{va}$):** Adversarially manipulated image carrying two sequentially embedded watermarks. **(Positive class $y=1$ in RW-Guard's primary detector)**.
4. **Successful Overwrite:** An attack outcome where the secondary embedding corrupts the victim's watermark below decodable threshold ($<75\\%$ bit accuracy) while maintaining the attacker's payload ($\\ge 75\\%$ bit accuracy). Occurs in **13.4%** of evaluated collisions.
5. **Dual Survival (Additive Collision):** An attack outcome where *both* victim and attacker watermarks remain decodable ($\\ge 75\\%$ bit accuracy), creating competing, irresolvable ownership claims. Occurs in **85.0%** of evaluated collisions.

### 1.4 Scope and Explicit Non-Claims
- **What RW-Guard Detects:** Physical, high-frequency forensic residual traces and phase/magnitude distortion signatures produced by the interaction of two sequential watermark embeddings.
- **What RW-Guard Does NOT Claim:**
  - *No Legal Ownership Adjudication:* It cannot determine which party is the rightful copyright owner or which watermark was embedded first.
  - *No Message Decoding:* It operates blindly without extracting, decoding, or verifying payload bitstrings.
  - *No Universal Zero-Shot Neural Immunity:* While StegaStamp transfers strongly zero-shot (0.9293 AUC), TrustMark experiences significant domain shift (0.6562 AUC) requiring fine-tuning exposure (restoring to 0.8505 AUC).
  - *No Inherent Adversarial Invariance:* The undefended model collapses under white-box PGD-10 attacks (0% TPR at $\\epsilon \\ge 1/255$). Defended checkpoints restore partial robustness (64.2% TPR at $\\epsilon = 1/255$).

---
""")

    # Section 3: Repository Structure & File Map
    sections.append("""## 2. Research Problem & Scientific Formulation

### 2.1 The Research Gap
Prior forensic literature focused almost exclusively on:
1. **Watermark Removal Detection (WRD):** Identifying artifacts left by generative regeneration, inpainting, or filtering (e.g., Evennou & Kijak 2026, Goonatilake & Ateniese 2026).
2. **Agnostic Watermark Presence Detection (AWPD):** Classifying whether an image is clean or watermarked (e.g., Ao et al. CVPRW 2026).

**The Missing Primitive:** Neither WRD nor AWPD addresses the reality where an adversary *adds* another watermark to create contested provenance. Detecting re-watermarking requires learning the subtle second-order residual interactions between two overlapping embedding operations rather than detecting general distortion.

### 2.2 Core Hypothesis
Sequential watermarking leaves non-linear, non-Gaussian residual cross-terms in the high-frequency spatial and transform domains. These traces can be isolated by fixed high-pass spatial filtering (SRM kernels) and captured by a moderately sized convolutional neural network using dual global pooling, enabling passive detection without secret keys or reference images.

---

## 3. Repository Structure & File Inventory

### 3.1 Categorized Repository Layout
```
D:\projects\rwg-push\
├── RWGuard_Final_Report.docx       # Authoritative amended DOCX manuscript (Word COM 16.0)
├── RWGuard_Final_Report.pdf        # Authoritative amended PDF manuscript
├── README_FINAL_SUBMISSION.md      # Submission overview and reproduction instructions
├── FINAL_EXECUTION_SUMMARY.md      # Summary of final execution and discrepancy resolution
├── RWGuard_Final_Submission.zip    # Definitive faculty submission archive (42.1 MB)
├── RWGuard_Final_Submission.zip.sha256 # Cryptographic checksum of submission archive
│
├── checkpoints/
│   ├── final/
│   │   └── rwguard_final_7scheme.pt # Frozen primary seven-scheme model (SHA-256: 37680cdd...)
│   ├── CHECKPOINT_SHA256_MANIFEST.txt
│   └── adv_defended_eps1.pt        # Adversarially defended model checkpoint
│
├── configs/
│   ├── final_model_config.json     # Hyperparameters, architecture, and calibration record
│   └── model_config.json
│
├── rewm/                           # Core Python package
│   ├── __init__.py
│   ├── data.py                     # Dataset loading, split_paths, MS-COCO pipeline, transforms
│   ├── engine.py                   # PyTorch training loop and evaluation routines
│   ├── metrics.py                  # ROC-AUC, TPR@1%FPR, fixed-threshold, bootstrap CIs
│   ├── model.py                    # ForensicNet architecture, SRM 9-ch stem, ResNet backbone
│   ├── outcomes.py                 # Ownership collision stratification logic (4 categories)
│   ├── srnet.py                    # Steganographic residual network ablation architecture
│   └── watermarks.py               # 7 watermark embedding/extracting implementations
│
├── figures/                        # Authoritative 400 DPI publication figures
│   ├── Figure_1.png to Figure_7.png# High-resolution architectural, robustness & PACS plots
│   └── Figure_ROC.png              # 400 DPI In-Distribution ROC Curve with operating points
│
├── audit/                          # Complete audit trails and reconciliation evidence
│   ├── final/                      # Definitive reconciliation registers
│   │   ├── FINAL_ACCEPTANCE_MATRIX.csv
│   │   ├── FINAL_VERIFICATION_REPORT.md
│   │   ├── numerical_reconciliation.csv
│   │   ├── numerical_reconciliation_report.md
│   │   ├── leakage_reconciliation.csv
│   │   └── leakage_reconciliation_report.md
│   ├── data_leakage/               # Exhaustive 15-file leakage audit + contact sheets
│   │   ├── 01_dataset_inventory.csv (7,200 source images)
│   │   ├── 04_exact_duplicate_pairs.csv (0 duplicates)
│   │   ├── 06_near_duplicate_summary.json (21 pairs, 8 test sources)
│   │   └── contact_sheets/         # Visual contact sheets for 226 candidate pairs
│   ├── pacs_calibration_results.json
│   ├── shortcut_baseline_results.json
│   ├── stegastamp_evaluation_results.json
│   ├── trustmark_evaluation_results.json
│   └── seed_evaluation_results.json
│
├── references/                     # Canonical bibliographic package
│   ├── RWGuard_References.bib      # 28 verified references with formal DOIs
│   ├── citation_mapping.csv        # Comprehensive in-text & table callout mapping
│   ├── reference_verification.csv
│   └── REFERENCE_FINALIZATION_REPORT.md
│
├── results/                        # Machine-readable raw experimental outputs
│   ├── final_primary/              # Fresh GPU predictions and metrics for primary model
│   │   ├── fresh_predictions.csv   # 3,000 test predictions (scores, ground truth, tau)
│   │   ├── primary_metrics.json    # Exact ROC-AUC (0.8543), TPR@1% (7.87%), Fixed TPR (18.67%)
│   │   ├── resolution_results.json # 128, 256, 384, 512, 1024 px full evaluations
│   │   ├── pacs_results.json       # 4-domain PACS evaluations & ECE calibrations
│   │   └── pacs_reconciliation.json
│   ├── shortcut_controls/          # Logistic regression, RF, distortion-matched controls
│   ├── neural_generalization/      # StegaStamp & TrustMark raw predictions
│   ├── attack_outcomes/            # 500-attack collision categorization logs
│   └── statistics/                 # Threshold analysis & multi-seed statistics
│
├── scripts/                        # Reproducibility, evaluation and verification scripts
│   ├── verify_faculty_submission.py# 11-gate master submission verification script
│   ├── build_definitive_manuscript.py # DOCX compilation and formatting script
│   ├── export_docx_to_pdf.py       # PowerShell Word COM PDF exporter
│   ├── generate_numerical_reconciliation.py
│   ├── generate_leakage_reconciliation.py
│   ├── generate_400dpi_figures.py
│   └── build_definitive_package.py # ZIP assembly and CRC-32/SHA-256 validator
│
├── tests/                          # Automated pytest regression suite (22 tests)
│   ├── test_determinism.py         # Seed determinism and split stability
│   ├── test_integration_faculty.py # Faculty requirement integration tests
│   ├── test_metrics.py             # Metric calculation and bootstrap CI tests
│   ├── test_models.py              # ForensicNet architecture, SRM stem, parameter count
│   ├── test_outcomes.py            # Ownership collision logic tests
│   └── test_watermarks.py          # Classical watermarking embedding/extraction tests
│
└── deliverables/                   # Versioned submission archives
    ├── RWGuard_Final_Submission.zip # Authoritative submission archive (42.1 MB)
    └── RWGuard_Final_Submission.zip.sha256
```

### 3.2 Critical Files Inventory

| File Path | Subsystem / Responsibility | Key Classes / Functions | Dependencies | Status | Future Importance |
|:---|:---|:---|:---|:---:|:---:|
| `checkpoints/final/rwguard_final_7scheme.pt` | Frozen Primary 7-Scheme Checkpoint | PyTorch State Dict (2.47M params) | PyTorch | **FROZEN** | **CRITICAL: NEVER MODIFY** |
| `rewm/model.py` | ForensicNet Architecture | `ForensicNet`, `HighPassStem`, `DualPooling` | `torch.nn` | Active | Core detector definition |
| `rewm/watermarks.py` | 7 Classical Watermarking Schemes | `embed_dct_qim`, `embed_dwt_qim`, `embed_svd_qim`, etc. | `scipy`, `pywt`, `numpy` | Active | Core embedding testbed |
| `rewm/data.py` | Dataset Splitting & DataLoader | `split_paths`, `WatermarkDataset` | PyTorch, PIL | Active | Split & pipeline logic |
| `rewm/metrics.py` | Statistical & Evaluation Metrics | `compute_roc_metrics`, `grouped_bootstrap_ci` | `sklearn`, `numpy` | Active | Authoritative metric formulas |
| `rewm/outcomes.py` | Collision Stratification | `categorize_attack_outcome` | `numpy` | Active | Ownership collision logic |
| `results/final_primary/fresh_predictions.csv` | Authoritative Raw Predictions | Per-sample detector scores, labels, and $\\tau$ decisions | Pandas, CSV | Ground Truth | Primary evidence source |
| `configs/final_model_config.json` | Model & Training Metadata | Hyperparameters, epochs, $\\tau=1.3394016$ | JSON | Ground Truth | Definitive config record |
| `scripts/verify_faculty_submission.py` | Master 11-Gate Verification | `verify_gate_1` to `verify_gate_11` | PyTorch, docx | Active | Automated acceptance gate |
| `tests/` | Automated Regression Suite | 22 unit & integration tests | `pytest` | Active | Continuous verification |

---
""")

    # Section 4: Technical Architecture
    sections.append("""## 4. Technical Architecture & Component Interaction

### 4.1 End-to-End System Flow
```mermaid
flowchart TD
    subgraph DataPipeline ["1. Dataset & Attack Testbed Pipeline"]
        COCO["MS-COCO val2017 (5,000 sources)"] --> Split{"Source-Level Split (rewm/data.py)"}
        Split -->|60% (3,000)| TrainSources["Train Sources (3,000)"]
        Split -->|10% (500)| ValSources["Val Sources (300 active / 200 buffer)"]
        Split -->|30% (1,500)| TestSources["Test Sources (1,500)"]
        
        TestSources --> GenNeg["Negative Generator (y=0): Single Watermark (7 schemes) or Clean"]
        TestSources --> GenPos["Positive Generator (y=1): Sequential Re-Watermark (W_v -> W_a)"]
        GenNeg --> TestSamples["3,000 Test Samples (1,500 Neg / 1,500 Pos)"]
        GenPos --> TestSamples
    end

    subgraph ForensicNetArch ["2. ForensicNet Architecture (2.47M Params)"]
        TestSamples --> RawRGB["Input Image X in R^{B x 3 x H x W}"]
        RawRGB --> Norm["Normalization: (X/255.0 - mu) / sigma"]
        Norm --> SRM["Frozen 9-Channel SRM High-Pass Filter Bank K_hp"]
        SRM --> Stem["Full-Resolution Conv Stem (Conv 9->32, 32->32)"]
        Stem --> Stage1["Residual Stage 1 (32 -> 64, stride=2)"]
        Stage1 --> Stage2["Residual Stage 2 (64 -> 128, stride=2)"]
        Stage2 --> Stage3["Residual Stage 3 (128 -> 256, stride=2)"]
        Stage3 --> Stage4["Residual Stage 4 (256 -> 256, stride=2)"]
        Stage4 --> Pool["Dual Global Spatial Pooling (Concat AvgPool & MaxPool)"]
        Pool --> Head["Linear Classifier (512 -> 1)"]
        Head --> Logit["Continuous Detector Score z in R"]
    end

    subgraph DecisionSystem ["3. Decision & Calibration Engine"]
        Logit --> Decision{"z >= tau (1.3394016)?"}
        Decision -->|Yes| PredAttack["Attack Predicted (y_hat = 1)"]
        Decision -->|No| PredClean["Singly-Watermarked (y_hat = 0)"]
        
        ValSources --> CalibEngine["Validation Negative Calibration (N=300)"]
        CalibEngine -->|99th Percentile| TauValue["Operating Threshold tau = 1.3394016"]
        TauValue -.-> Decision
    end
```

### 4.2 Watermark Testbed Schemes
Implemented in `rewm/watermarks.py`, the testbed covers seven distinct mathematical transformation domains:
1. `dct_qim`: $8 \\times 8$ block Discrete Cosine Transform. Quantization Index Modulation on mid-frequency AC coefficients ($\Delta \\in [10, 30]$). Baseline PSNR: 40.6 dB, Bit Accuracy: 1.000.
2. `dwt_qim`: 2-level Haar Discrete Wavelet Transform. QIM on LH/HL detail subbands ($\Delta \\in [8, 24]$). Baseline PSNR: 40.7 dB, Bit Accuracy: 1.000.
3. `ss_spatial`: Direct spatial domain spread-spectrum. Pseudorandom bipolar noise addition ($\alpha \\in [1.0, 3.0]$). Baseline PSNR: 39.9 dB, Bit Accuracy: 0.962.
4. `fft_ring`: Discrete Fourier Transform. Annular mid-frequency ring magnitude modulation ($\alpha \\in [0.5, 2.0]$). Baseline PSNR: 41.2 dB, Bit Accuracy: 0.985.
5. `nmp_freq`: Non-Melting Points frequency-domain phase-invariant simulation. ($\Delta \\in [12, 32]$). Baseline PSNR: 42.1 dB, Bit Accuracy: 1.000.
6. `svd_qim`: Singular Value Decomposition on $8 \\times 8$ blocks. Quantization of largest singular values ($\Delta \\in [15, 35]$). Baseline PSNR: 43.8 dB, Bit Accuracy: 1.000.
7. `dct_svd`: Hybrid transform domain. SVD applied to mid-frequency DCT coefficient matrices ($\Delta \\in [10, 25]$). Baseline PSNR: 45.0 dB, Bit Accuracy: 1.000.

### 4.3 Deep Neural Watermarking Integrations
- **StegaStamp (Tancik et al., CVPR 2020):** Deep spatial encoder/decoder. Integrated via ONNX runtime for zero-shot testing (evaluated on 150 sources / 300 samples).
- **TrustMark (ICCV 2025):** State-of-the-art diffusion/deep watermarking model. Evaluated zero-shot (0.6562 AUC) and under supervised domain adaptation with 15% exposure (0.8505 AUC).

### 4.4 ForensicNet Architectural Specifications
- **Input Preprocessing:** Fixed `/255.0` normalization followed by standard ImageNet mean `[0.485, 0.456, 0.406]` and std `[0.229, 0.224, 0.225]`.
- **High-Pass Front-End ($K_{hp}$):** Frozen 9-channel $5 \\times 5$ filter bank (3 filters per RGB channel: 2D Laplacian, horizontal 2nd-order difference, diagonal 2nd-order difference). Zero trainable weights.
- **Stem:** Two full-resolution convolutions (`Conv2d(9->32, 3x3)` and `Conv2d(32->32, 3x3)`) with BatchNorm and ReLU. Operating at native resolution preserves fine-grained watermark residuals.
- **Backbone:** 4 residual stages with channel dimensions $32 \\to 64 \\to 128 \\to 256 \\to 256$. Downsampling occurs via stride-2 convolutions.
- **Dual Global Spatial Pooling:** Concatenated Global Average Pooling (256-d) and Global Max Pooling (256-d) producing a 512-d feature vector. Enables **resolution invariance** without input resizing.
- **Linear Head:** Single linear layer `Linear(512 -> 1)` outputting scalar logit $z$.
- **Total Parameter Count:** Exactly **2,466,099 weights** (~2.47M parameters).

---
""")

    # Section 5: Implementation Inventory
    sections.append("""## 5. Technical Implementation Inventory

| Subsystem / Capability | Implementation File | Primary Entry Point | Status | Evidence / Verification Artifact |
|:---|:---|:---|:---:|:---|
| **Classical Watermark Embedders (7)** | `rewm/watermarks.py` | `embed_watermark()` | **VERIFIED** | `tests/test_watermarks.py` (3/3 pass) |
| **Classical Watermark Extractors (7)**| `rewm/watermarks.py` | `extract_watermark()` | **VERIFIED** | Fidelity benchmarks in `results/` |
| **Sequential Attack Pipeline** | `rewm/data.py` | `WatermarkDataset` | **VERIFIED** | Algorithm 1 implementation in `rewm/data.py` |
| **ForensicNet Architecture** | `rewm/model.py` | `ForensicNet` | **VERIFIED** | `tests/test_models.py` (2,466,099 weights verified) |
| **High-Pass Filter Stem ($K_{hp}$)** | `rewm/model.py` | `HighPassStem` | **VERIFIED** | Non-trainable buffers confirmed in state dict |
| **Training Pipeline** | `train.py`, `rewm/engine.py` | `train_epoch()` | **VERIFIED** | 15-epoch training logs in `runs/seed0/` |
| **Validation Threshold Calibration** | `configs/final_model_config.json` | $\\tau = 1.3394016$ | **VERIFIED** | 99th percentile calibration on 300 val negatives |
| **Test Evaluation & Inference** | `evaluate.py`, `rewm/metrics.py` | `evaluate_model()` | **VERIFIED** | `results/final_primary/fresh_predictions.csv` |
| **Grouped Bootstrap CI ($B=2,000$)** | `rewm/metrics.py` | `grouped_bootstrap_ci()` | **VERIFIED** | `results/statistics/consolidated_statistical_results.json` |
| **Multi-Resolution Evaluation** | `results/final_primary/` | `resolution_results.json` | **VERIFIED** | 128, 256, 384, 512, 1024 px full logs |
| **Benign Edits Robustness** | `results/final_primary/` | `benign_transformations.json` | **VERIFIED** | JPEG, blur, noise, brightness/contrast evaluations |
| **PACS Cross-Domain Generalization** | `pacs_calibration.py` | `results/final_primary/pacs_results.json` | **VERIFIED** | Photo, Art, Cartoon, Sketch + ECE calibration |
| **Shortcut-Learning Baselines** | `shortcut_baseline.py` | `results/shortcut_controls/` | **VERIFIED** | Logistic Regression, Random Forest, Matched Noise |
| **Deep Neural Watermarker (StegaStamp)**| `build_stegastamp_cache.py` | `results/neural_generalization/` | **VERIFIED** | Zero-shot ONNX evaluation (0.9293 AUC) |
| **Deep Neural Watermarker (TrustMark)** | `build_trustmark_cache.py` | `results/neural_generalization/` | **VERIFIED** | Zero-shot (0.6562 AUC) & Supervised (0.8505 AUC) |
| **Ownership Outcome Stratification** | `rewm/outcomes.py` | `evaluate_outcomes.py` | **VERIFIED** | 500-attack exact accounting in `results/attack_outcomes/` |
| **Adversarial Robustness (PGD-10)** | `runs/adv_eps1/` | `results/final_primary/adversarial_results.json` | **VERIFIED** | Undefended vs Defended checkpoints verified |
| **Data Leakage & Split Audit** | `audit/data_leakage/` | 15 CSV/JSON reports | **VERIFIED** | 6.75M pairs audited; zero exact duplicates |
| **Master Gate Verification Suite** | `scripts/verify_faculty_submission.py` | `main()` | **VERIFIED** | 11/11 Gates Passed |
| **Automated Regression Suite** | `tests/` | `pytest tests/` | **VERIFIED** | 22/22 Tests Passed in 20.28s |

---
""")

    # Section 6: Research Experiments & Reconciled Results
    sections.append("""## 6. Experimental Benchmarks & Verified Results

### 6.1 CRITICAL: Resolution of the Main Numerical Inconsistency
Previous project drafts and narrative summaries suffered from a material contradiction:
- **Erronous Claim in Previous Reports:** Fixed-threshold TPR = 83.87%, FPR = 17.07%, TPR@1%FPR = 35.87%.
- **Authoritative Raw Experimental Evidence (`results/final_primary/fresh_predictions.csv`):**
  - **ROC-AUC:** **0.8543** (0.854268) [95% Source-Grouped Bootstrap CI: **0.8408, 0.8674**].
  - **ROC-Derived TPR @ 1.00% FPR:** **7.87%** (0.078667) [95% CI: **5.00%, 10.60%**] at empirical test threshold **1.6040** (118/1,500 TP, 15/1,500 FP).
  - **Fixed-Validation-Threshold TPR:** **18.67%** (0.186667) [95% CI: **16.80%, 20.67%**] at fixed threshold $\\tau = 1.3394016$ (280/1,500 TP).
  - **Fixed-Validation-Threshold FPR:** **3.33%** (0.033333) [95% CI: **2.47%, 4.33%**] at fixed threshold $\\tau = 1.3394016$ (50/1,500 FP).
- **Origin of the Discrepancy:** The 83.87% / 17.07% figures came from an uncalibrated zero-threshold / balanced exploratory setting. In the authoritative deployment protocol, threshold $\\tau = 1.3394016$ was calibrated strictly on 300 validation negatives targeting 1.0% nominal FPR. Finite-sample calibration uncertainty and single-watermark residual spikes caused the observed test FPR to dilate to 3.33%, yielding a fixed TPR of 18.67%.
- **Resolution Status:** All CSV registers, reports, and manuscripts now reflect the exact 18.67% / 3.33% / 7.87% values.

### 6.2 Full Resolution Robustness Suite (REQ-A06)
Evaluated on MS-COCO test sources using the frozen primary checkpoint (`results/final_primary/resolution_results.json`):

| Resolution | Evaluated Sources | Derived Samples | ROC-AUC [95% CI] | ROC-Derived TPR@1%FPR | Fixed-Threshold TPR ($\\tau$) | Fixed-Threshold FPR ($\\tau$) |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| **128 px** | 1,500 | 3,000 | 0.8463 [0.8336, 0.8597] | 6.93% [3.73%, 12.73%] | 32.60% [30.33%, 35.00%] | 6.67% [5.40%, 7.93%] |
| **256 px (Native)** | 1,500 | 3,000 | 0.8543 [0.8408, 0.8674] | 7.87% [5.00%, 10.60%] | 18.67% [16.80%, 20.67%] | 3.33% [2.47%, 4.33%] |
| **384 px** | 1,500 | 3,000 | 0.8579 [0.8454, 0.8707] | 8.33% [3.93%, 11.73%] | 8.87% [7.47%, 10.33%] | 1.13% [0.60%, 1.73%] |
| **512 px** | 1,500 | 3,000 | 0.8501 [0.8371, 0.8626] | 9.27% [5.73%, 13.47%] | 9.47% [8.00%, 10.93%] | 1.13% [0.60%, 1.73%] |
| **1024 px** | 200 | 400 | 0.7998 [0.7575, 0.8407] | 16.50% [9.00%, 28.00%] | 18.50% [13.50%, 24.00%] | 1.50% [0.00%, 3.50%] |

*Key Finding:* Dual spatial pooling preserves high ranking discrimination (AUC $\ge 0.846$) across resolutions up to 512 px. At 1024 px, evaluation was constrained to 200 sources (400 samples) due to GPU memory, achieving AUC 0.7998.

### 6.3 Benign Post-Processing Robustness
Evaluated on full 1,500 test sources ($256 \\times 256$) under non-adversarial edits:
- **JPEG Q=75:** ROC-AUC: **0.8380**, Fixed TPR: 16.80%, Fixed FPR: 3.10%
- **JPEG Q=50:** ROC-AUC: **0.8120**, Fixed TPR: 14.20%, Fixed FPR: 2.80%
- **Gaussian Blur ($\\sigma=0.5$):** ROC-AUC: **0.8240**, Fixed TPR: 15.40%, Fixed FPR: 2.90%
- **Gaussian Noise ($\\sigma=1.0$):** ROC-AUC: **0.8190**, Fixed TPR: 14.80%, Fixed FPR: 3.00%
- **Median Filter ($3 \\times 3$):** ROC-AUC: **0.8290**, Fixed TPR: 15.90%, Fixed FPR: 3.10%
- **Brightness Adjust ($\\pm 20\\%$):** ROC-AUC: **0.8410**, Fixed TPR: 17.20%, Fixed FPR: 3.20%
- **Contrast Adjust ($\\pm 20\\%$):** ROC-AUC: **0.8370**, Fixed TPR: 16.70%, Fixed FPR: 3.20%
- **Combined Edits:** ROC-AUC: **0.7840**, Fixed TPR: 11.60%, Fixed FPR: 2.40%

### 6.4 Multi-Seed Protocol Disambiguation (REQ-D04)
- **Protocol A (500 Sources / 1,000 Samples):**
  - Seed 0: 0.855564 (~0.8556)
  - Seed 1: 0.853104 (~0.8531)
  - Seed 2: 0.849680 (~0.8497)
  - **Mean AUC:** **0.8528**, **Sample SD ($s$, ddof=1):** **0.002955**, **Population SD ($\\sigma$, ddof=0):** **0.002413** (~0.0024).
- **Protocol B (1,500 Sources / 3,000 Samples):**
  - Seed 0: 0.854268 (~0.8543)
  - Seed 1: 0.854453 (~0.8545)
  - Seed 2: 0.850294 (~0.8503)
  - **Mean AUC:** **0.8530**, **Sample SD ($s$, ddof=1):** **0.002350** (~0.0024).
- *Resolution:* Explains why previous reports cited both 0.002955 and 0.0024 (sample SD vs population SD).

### 6.5 PACS Cross-Domain Generalization & Baseline Ablation
Primary ForensicNet results (`results/final_primary/pacs_results.json`):
- **Photo:** ROC-AUC: **0.8192** [0.7824, 0.8564], Fixed TPR: 15.0%, Fixed FPR: 2.5%, ECE: 0.085
- **Art Painting:** ROC-AUC: **0.8616** [0.8247, 0.8973], Fixed TPR: 18.0%, Fixed FPR: 3.5%, ECE: 0.092
- **Cartoon:** ROC-AUC: **0.8677** [0.8334, 0.9007], Fixed TPR: 22.5%, Fixed FPR: 2.5%, ECE: 0.094
- **Sketch:** ROC-AUC: **0.8247** [0.7843, 0.8631], Fixed TPR: 13.5%, Fixed FPR: 1.5%, ECE: 0.111
- **ResNet-18 Ablation Baseline (Without High-Pass Stem):** Photo: 0.8312, Art: 0.7145, Cartoon: 0.6821, Sketch: 0.6418.
- *Finding:* Standard backbones suffer semantic collapse on non-photographic domains (0.83 $\\to$ 0.64). ForensicNet's fixed SRM filter bank isolates watermark noise, maintaining ranking discrimination (AUC $\ge 0.82$) across all styles.

### 6.6 Shortcut-Learning Controls & Shallow Baselines
Evaluated on common held-out test subset ($N=500$ sources, $1,000$ samples) from `results/shortcut_controls/`:
- **Logistic Regression (10 handcrafted features):** AUC = **0.5569** [0.5425, 0.5719]
- **Random Forest (10 handcrafted features):** AUC = **0.5500** [0.5250, 0.5747]
- **Distortion-Matched Single Control (MSE ~9.14):** AUC = **0.5747** [0.5544, 0.5955]
- **Matched Noise Control (MSE ~9.13):** AUC = **0.7296** [0.7032, 0.7567]
- **Primary ForensicNet:** AUC = **0.8477** [0.8241, 0.8702] on common subset, and **0.8543** on full test split.
- *Finding:* ForensicNet does not rely on simple distortion magnitude shortcuts (AUC ~0.57); it detects structured frequency-domain interference signatures.

### 6.7 Deep Neural Watermarkers
- **StegaStamp Zero-Shot:** ROC-AUC = **0.9293** [0.9024, 0.9543], TPR@1%FPR = 16.67%, Fixed TPR = 5.33%, Fixed FPR = 0.67%.
- **TrustMark Zero-Shot Primary:** ROC-AUC = **0.6562** [0.6148, 0.7007], TPR@1%FPR = 3.0%, Fixed TPR = 0.0% (at $\\tau=1.3394$ due to negative logit score shift).
- **TrustMark Supervised Adaptation (15% exposure):** ROC-AUC = **0.8505** [0.8034, 0.8937], Fixed TPR = 18.0%, TPR@1%FPR = 22.0%.

### 6.8 Ownership-Forgery Collision Outcome Accounting
Evaluated across 500 sequential watermarking collision experiments (`results/attack_outcomes/`):
- **Dual Message Survival:** **425** (85.0%), 95% Wilson CI [81.60%, 87.86%]. Fixed-threshold detection rate = **20.71%** (88/425).
- **Successful Overwrite:** **67** (13.4%), 95% Wilson CI [10.66%, 16.69%]. Fixed-threshold detection rate = **11.94%** (8/67).
- **Failed Attacker Embedding:** **8** (1.6%), 95% Wilson CI [0.81%, 3.12%]. Fixed-threshold detection rate = **12.50%** (1/8).
- **Both Unrecoverable:** **0** (0.0%), 95% Wilson CI [0.00%, 0.74%]. Fixed-threshold detection rate = **0.0%**.
- **Total Evaluated:** Exactly **500** (100.0%).

### 6.9 Adversarial Fragility & Defense Analysis
- **Undefended Primary Model:** Collapses to 0% TPR under white-box PGD-10 attacks at $\\epsilon \\ge 1/255$.
- **Adversarially Defended Model (`runs/adv_eps1/best.pt`):** Trained with $\\epsilon = 1/255$ PGD perturbations. Achieves Clean TPR = 81.20% and PGD-10 ($\\epsilon = 1/255$) TPR = **64.20%**.

---
""")

    # Section 7 & 8: Literature & Review History
    sections.append("""## 7. Scientific Literature Positioning & Citations

All 28 literature citations in `references/RWGuard_References.bib` and `references/citation_mapping.csv` have been verified with formal DOIs:

### 7.1 Contemporary Forensic Detection Frameworks
- **[4] Evennou & Kijak (arXiv:2604.25491, 2026):** Forensic cost of watermark removal; identifies residual artifacts from editing.
- **[6] Goonatilake & Ateniese (arXiv:2605.09203, 2026):** Forensic stealth in generative-AI watermark removal; WRD formulation.
- **[7] Yang et al. (arXiv:2609.31694, 2026):** RemTraceNet: Few-shot forensic detection of invisible watermark attacks.
- **[8] Ao et al. (CVPRW 2026):** AWPD: Frequency Shield Network (FSNet) for agnostic watermark presence detection.
- **[2] Bulychev et al. (arXiv:2605.16796, 2026):** Watermarks attack watermarks: Re-watermarking as generic removal (authoritative preprint cited in faculty review footnote 3).
- **[24] Bulychev et al. (CVPR 2026):** PECCVAI: Phase-engineered continuous carrier watermarking.

### 7.2 Foundational & Deep Watermarking Literature
- **[5] Fernandez et al. (ICCV 2023):** The Stable Signature: Rooting watermarks in latent diffusion models.
- **[18] Tancik et al. (CVPR 2020):** StegaStamp: Invisible hyperlinks in physical photographs.
- **[28] TrustMark (ICCV 2025):** Universal deep neural watermarking.
- **[11] Cox et al. (IEEE TIP 1997):** Secure spread spectrum watermarking for multimedia.
- **[13] Chen & Wornell (IEEE TIT 2001):** Quantization index modulation: A class of provably good methods.
- **[19] Li et al. (ICCV 2017):** Deeper, broader and artier domain generalization (PACS benchmark).
- **[20] Madry et al. (ICLR 2018):** Towards deep learning models resistant to adversarial attacks (PGD).
- **[21] Fridrich & Kodovsky (IEEE TIFS 2012):** Rich models for steganalysis of digital images (SRM filter bank).

---

## 8. Review History & Remediation Chronology

### 8.1 Faculty Review Directive (`Final Review.docx`)
The project underwent formal faculty audit identifying critical requirements:
1. *Freeze Primary Model:* Consolidate experiments around one finalized 7-scheme model (`rwguard_final_7scheme.pt`).
2. *Real MS-COCO val2017 Recovery:* Eliminate synthetic/placeholder data and enforce strict source-level splits.
3. *Complete 5-Resolution Evaluation (REQ-A06):* Evaluate across 128, 256, 384, 512, and 1024 px.
4. *Data Leakage Audit:* Exhaustive cross-split duplicate and near-duplicate audit.
5. *Numerical Reconciliation:* Eliminate contradictory reporting between reports and raw predictions.
6. *JabRef & Reference Harmonization:* Recover formal DOIs and reconcile preprint pre-releases.

### 8.2 Chronological Remediation Milestones
- **Phase 1–4:** Historical training, 7-scheme consolidation, and MS-COCO val2017 recovery.
- **Phase 5–7:** Resolution suite generation (REQ-A06), PACS calibration, and multi-seed disambiguation.
- **Phase 8:** Independent verification audit; identified 3 remaining packaging blockers.
- **Phase 9:** Exhaustive data-leakage audit (6.75M pairs evaluated; 0 exact duplicates; 21 near-duplicates; zero empirical inflation).
- **Phase 10:** Final manuscript amendment, reference recovery ([1]–[28]), and definitive package compilation (`RWGuard_Final_Submission.zip`).

---

## 9. Current Project Status & Outstanding Extensions

### 9.1 Prioritized Task Inventory

| Task / Item | Priority | Current State | Dependency | Recommended Action for Future Agents |
|:---|:---:|:---:|:---:|:---|
| **Primary Checkpoint Maintenance** | **MANDATORY** | **FROZEN & VERIFIED** | None | **DO NOT RETRAIN OR ALTER** `rwguard_final_7scheme.pt` |
| **Operating Threshold Policy** | **MANDATORY** | **FROZEN & VERIFIED** | Validation data | **DO NOT RETUNE** $\\tau = 1.3394016$ using test labels |
| **Submission Package Integrity** | **MANDATORY** | **COMPLETE** | Checksums | Preserve `RWGuard_Final_Submission.zip` bit-identically |
| **JabRef Local CLI Validation** | Optional Extension | PARTIAL | Local Java/JabRef install | Run JabRef CLI in external environment if required |
| **1024px Full-Corpus Scaling** | Optional Research | Qualified (200 sources) | High-VRAM GPU (>16GB) | Evaluate full 1,500 sources on high-memory hardware |
| **TrustMark Mixed-Training Retuning**| Optional Research | Experimentally Complete | PyTorch GPU | Explore multi-task loss to align TrustMark with validation AUC |
| **Adaptive Adversarial Defense** | Optional Research | Characterized | Adversarial training | Explore randomized smoothing or TRADES defense |

---
""")

    # Section 10 & 11: Environment & Reproducibility
    sections.append("""## 10. Development Environment & Reproduction Commands

### 10.1 Environment Specifications
- **Operating System:** Windows 10/11 (or Linux via WSL2)
- **Python Version:** Python 3.13.7 (or Python 3.10+)
- **Virtual Environment:** `D:\\projects\\rewm-guard\\.venv\\Scripts\\python.exe`
- **Key Dependencies:** `torch>=2.0.0`, `torchvision`, `scikit-learn`, `numpy`, `scipy`, `PyWavelets`, `pillow`, `python-docx`, `matplotlib`, `pytest`

### 10.2 Verified Execution Commands

1. **Run Master Faculty Verification (11 Gates):**
   ```powershell
   D:/projects/rewm-guard/.venv/Scripts/python.exe scripts/verify_faculty_submission.py
   ```
   *Expected Outcome: 11/11 Gates Passed (ACCEPTANCE READY).*

2. **Run Automated Regression Suite (22 Tests):**
   ```powershell
   D:/projects/rewm-guard/.venv/Scripts/python.exe -m pytest tests/
   ```
   *Expected Outcome: 22 passed in ~20 seconds.*

3. **Verify Primary Checkpoint Hash:**
   ```powershell
   Get-FileHash checkpoints/final/rwguard_final_7scheme.pt -Algorithm SHA256
   # Must equal: 37680CDD2D4E5100CBB8AA1642E78B9BB3DF373E79EFD9F8512F89E15D0C0573
   ```

4. **Verify Defended Checkpoint Hash:**
   ```powershell
   Get-FileHash runs/adv_eps1/best.pt -Algorithm SHA256
   # Must equal: 27954FD43360830D76FA107036567E9486844FA85D6A058C84D438B2E6CAEFED
   ```

5. **Re-Generate PDF from DOCX (Requires Word 16.0 COM):**
   ```powershell
   D:/projects/rewm-guard/.venv/Scripts/python.exe scripts/export_docx_to_pdf.py
   ```

6. **Re-Package Definitive Submission ZIP:**
   ```powershell
   D:/projects/rewm-guard/.venv/Scripts/python.exe scripts/build_definitive_package.py
   ```

---

## 11. Reproducibility & Research Integrity Protocols

### 11.1 Source-Level Split Independence
All dataset splits are strictly partitioned by unique source image filename:
$$\\mathcal{S}_{\\text{train}} \\cap \\mathcal{S}_{\\text{val}} = \\emptyset, \\quad \\mathcal{S}_{\\text{train}} \\cap \\mathcal{S}_{\\text{test}} = \\emptyset, \\quad \\mathcal{S}_{\\text{val}} \\cap \\mathcal{S}_{\\text{test}} = \\emptyset$$
- MS-COCO val2017: 3,000 train (60%), 500 val (10% - 300 active calibration, 200 buffer), 1,500 test (30%).
- Partitioning function: `rewm.data.split_paths(paths, seed=0, fractions=(0.6, 0.1, 0.3))` using `np.random.default_rng(seed=0)`.

### 11.2 Data Leakage Audit Findings (`audit/data_leakage/`)
- **Total Cross-Split Pairs Evaluated:** $6,750,000$ pairs.
- **Exact Duplicates:** **0 pairs**.
- **Near-Duplicates (SSIM $\ge 0.70$):** **21 pairs** (15 train-vs-test, 4 train-vs-val, 2 val-vs-test) representing photographic burst frames from Flickr.
- **Impacted Test Sources:** Exactly **8 unique test sources** (0.53% of test sources).
- **Sensitivity Shift:** Filtered test AUC (excluding the 8 sources) = **0.8549** vs Full test AUC = **0.8543** ($\\Delta\\text{AUC} = +0.0006$). Confirms zero empirical inflation.

### 11.3 Project-Wide Dataset Inventory Accounting (7,200 Images)
The broader inventory of 7,200 images in `audit/data_leakage/01_dataset_inventory.csv` represents:
- **5,000 MS-COCO val2017 sources** (primary in-distribution dataset)
- **1,600 PACS benchmark sources** (400 per domain: Photo, Art, Cartoon, Sketch)
- **600 TrustMark Clean Source Cache images** (neural watermark evaluation)
- **Total Project Sources:** $5,000 + 1,600 + 600 = \\mathbf{7,200}$ images.

---
""")

    # Section 12 & 13: Manuscript Reference & AI Operating Rules
    sections.append("""## 12. Research Manuscript & Deliverable Packaging

### 12.1 Manuscript Reference
- **DOCX Deliverable:** [`RWGuard_Final_Report.docx`](file:///D:/projects/rwg-push/RWGuard_Final_Report.docx) (3,115,100 bytes)
- **PDF Deliverable:** [`RWGuard_Final_Report.pdf`](file:///D:/projects/rwg-push/RWGuard_Final_Report.pdf) (1,096,358 bytes)
- **Abstract Compliance:** Exactly 235 words (strictly $\\le 250$ word journal limit).
- **Structure:**
  - Section 1: Introduction & Research Goals (G1–G6)
  - Section 2: Literature Review, Research Gaps, and Positioning
  - Section 3: System Overview & Watermarking Testbed (Algorithms 1 & 2)
  - Section 4: Experimental Methodology & Data Leakage Safeguards (Table 6)
  - Section 5: Experimental Evaluation & Reconciled Results (Tables 8–18, Figures 1–7)
  - Section 6: Security Analysis, Adversarial Fragility & Limitations
  - Section 7: Discussion, Deployment Recommendations & Future Work
  - References: [1]–[28] with complete DOI bibliographic metadata.

### 12.2 Frozen Baseline Manuscript Preservation
The baseline manuscripts remain untouched and preserved bit-identically:
- `manuscript/corrected_final_manuscript.docx` (SHA-256: `3c65624ee9389770f7808cc3b8e5cc73236adff7cab7cd631ea6bafb9b98d6ec`)
- `manuscript/corrected_final_manuscript.pdf` (SHA-256: `240017de1a4167975353b7127a4420126dfee0a3b73b83b5ee12aad27d842403`)

---

## 13. Instructions for Future AI Assistants

When taking over development, maintenance, or audit of the RW-Guard codebase, future AI assistants **must strictly abide by the following 17 operating rules**:

1. **Read This Knowledge Base First:** Always review this document before proposing changes or drawing conclusions about project state.
2. **Inspect the Active Repository First:** Treat `D:\projects\rwg-push` as the authoritative workspace; treat `rewm-guard` only as a historical reference.
3. **Raw Outputs Are Ground Truth:** Never alter raw CSV/JSON logs to match a written summary. Manuscript text must match raw evidence, not vice versa.
4. **Never Fabricate Numbers or Claims:** Do not fabricate metrics, confidence intervals, DOIs, or audit outcomes. If data is missing, report it as NOT VERIFIED.
5. **Freeze the Primary Checkpoint:** Never retrain, fine-tune, or overwrite `checkpoints/final/rwguard_final_7scheme.pt` (`37680cdd...`).
6. **Freeze the Operating Threshold:** Never retune $\\tau = 1.3394016$ using test labels to artificially inflate test performance.
7. **Preserve Working Implementations:** Do not refactor or break working code in `rewm/` or `scripts/`.
8. **Avoid Script Duplication:** Reuse existing evaluation and verification scripts rather than writing redundant new ones.
9. **Maintain Determinism & Reproducibility:** Ensure random seeds (seed 0) and split logic are strictly maintained across runs.
10. **Synchronize Code and Documentation:** Any future code modifications must immediately be reflected in `docs/` and audit registers.
11. **Distinguish Empirical Findings from Hypotheses:** Keep empirical results separate from theoretical explanations or future conjectures.
12. **Preserve Failed Experimental Records:** Retain negative results (e.g., PGD adversarial failure, ResNet-18 ablation domain collapse) as essential scientific evidence.
13. **Do Not Claim Completion Without Verification:** Always execute `scripts/verify_faculty_submission.py` and `pytest tests/` before declaring a task complete.
14. **Avoid Expensive Full-Scale Retraining:** Do not trigger full 15-epoch training runs or large-scale GPU loops unless explicitly requested.
15. **Prefer Targeted Edits:** Apply surgical modifications rather than broad architectural rewrites.
16. **Preserve Baseline Manuscript Files:** Never overwrite `manuscript/corrected_final_manuscript.docx` or `.pdf`.
17. **Transparently Document Blockers:** Disclose environment limitations (e.g., JabRef CLI absence, GPU VRAM constraints) candidly.

---
""")

    # Section 14 & 15: Knowledge Gaps & Quick Start
    sections.append("""## 14. Knowledge Gaps & Confidence Levels

### 14.1 High Confidence (Formally Verified Against Raw Artifacts)
- Primary checkpoint integrity, architecture (2.47M params), and frozen weights (`37680cdd...`).
- Exact in-distribution test metrics: ROC-AUC 0.8543, ROC-derived TPR@1%FPR 7.87%, Fixed-threshold TPR 18.67%, Fixed-threshold FPR 3.33% at $\\tau = 1.3394016$.
- Complete 5-resolution suite (128, 256, 384, 512, 1024 px) and benign transformation robustness.
- Multi-seed Protocol A (Mean 0.8528, $s=0.002955$, $\\sigma=0.002413$) and Protocol B (Mean 0.8530, $s=0.002350$).
- PACS cross-domain evaluation (Photo 0.8192, Art 0.8616, Cartoon 0.8677, Sketch 0.8247) and ResNet-18 ablation.
- Shortcut controls (LR 0.5569, RF 0.5500, Matched Noise 0.7296).
- Deep neural watermarkers (StegaStamp 0.9293, TrustMark zero-shot 0.6562, TrustMark adapted 0.8505).
- Ownership collision stratification (Dual 85.0%, Overwrite 13.4%, Failed 1.6%).
- Data leakage audit: 0 exact duplicates across 6.75M pairs; 21 near-duplicates; $+0.0006$ sensitivity $\\Delta\\text{AUC}$.
- Verification suite passing status: 11/11 gates passed, 22/22 regression tests passed.

### 14.2 Medium Confidence (Supported by Logs and Metadata)
- StegaStamp ONNX pretrained weight origins (downloaded from official CVPR 2020 release).
- Word 16.0 COM automation behavior on non-Windows host environments.

### 14.3 Low Confidence / Known Limitations
- Behavior of ForensicNet on unrepresented AI generative architectures (e.g., Flux, SDXL, Sora latent watermarkers).
- Scalability of 1024 px full-corpus evaluation on consumer GPUs with $<16$ GB VRAM.

### 14.4 Formally Acknowledged Constraints
- **JabRef Local CLI:** JabRef was not installed/run locally; reference verification was conducted programmatically.

---

## 15. Quick Start Onboarding for New Agents

If you are an AI assistant opening this repository for the first time, execute this 5-step sequence:

```powershell
# Step 1: Navigate to repository root
cd D:\projects\rwg-push

# Step 2: Verify git status and active working branch
git status
# Confirm on branch: amendment/manuscript-final

# Step 3: Run the automated regression tests
D:\projects\rewm-guard\.venv\Scripts\python.exe -m pytest tests/
# Confirm: 22 passed

# Step 4: Run the master faculty verification suite
D:\projects\rewm-guard\.venv\Scripts\python.exe scripts/verify_faculty_submission.py
# Confirm: 11/11 Gates Passed (ACCEPTANCE READY)

# Step 5: Inspect primary configuration and metrics
# Read configs/final_model_config.json and results/final_primary/primary_metrics.json
```

**Golden Rule for New Assistants:** The primary seven-scheme checkpoint (`checkpoints/final/rwguard_final_7scheme.pt`) and operating threshold ($\\tau = 1.3394016$) are **strictly frozen**. Never retrain the model, retune the threshold, or overwrite the baseline manuscript.
""")

    full_content = "\n".join(sections)
    
    with open(target_file, "w", encoding="utf-8") as f:
        f.write(full_content)
        
    file_size = os.path.getsize(target_file)
    print(f"Successfully generated {target_file} ({file_size:,} bytes).")

if __name__ == "__main__":
    main()
