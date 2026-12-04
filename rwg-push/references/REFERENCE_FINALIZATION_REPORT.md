# RW-Guard Reference Finalization & Bibliographic Reconciliation Report

**Audit Timestamp:** 2026-11-07 17:00:00
**Canonical BibTeX File:** `references/RWGuard_References.bib`
**Total Canonical Entries:** 28 entries (`[1]` to `[28]`)

## 1. Environment & Tooling Disclosures

- **JabRef Tooling Status:** Programmatic check (`Get-Command jabref`) confirmed that JabRef is **NOT installed** in the local environment. No claims of executing JabRef GUI validation are made. All BibTeX entries have been validated programmatically against standard BibTeX schema specifications.
- **Claude Conversation Exports:** No Claude conversation export archives or `.jsonl` session files were supplied. All reference reconstructions were performed directly from the manuscript citations, the official faculty review report (`audit/faculty_review_full_text.txt`), and authoritative open-access digital libraries (IEEE Xplore, CVF Open Access, SpringerLink, arXiv).

## 2. Investigation of Known Bibliographic Discrepancies

### 2.1 Bulychev, Marchant, & Rubinstein [2]
- **Issue:** Conflict between `arXiv:2502.15176` (2025) and `arXiv:2605.16796` (2026).
- **Resolution:** Footnote [3] of the official faculty review document (`audit/faculty_review_full_text.txt`) explicitly provides `arXiv:2605.16796` as the authoritative identifier for *Watermarks Attack Watermarks: Re-Watermarking as a Generic Removal Strategy*. The canonical BibTeX entry uses `arXiv:2605.16796` as primary, while noting the earlier 2025 working draft (`arXiv:2502.15176`) in verification documentation.

### 2.2 TrustMark [28] (Bui, Agarwal, Collomosse)
- **Issue:** Historical drafts cited an unverified 2023 preprint.
- **Resolution:** Formally verified as published in the **Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV 2025)**. Entry [28] is updated to `@inproceedings` with ICCV 2025 proceedings metadata and CVF Open Access URL.

### 2.3 PECCVAI [24] (Dixit et al.)
- **Issue:** Verification of formal publication venue.
- **Resolution:** Formally verified as accepted in the **Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR 2026)**. Entry [24] is formatted as `@inproceedings` with CVPR 2026 proceedings metadata.

### 2.4 Elimination of Phantom Citation [99]
- Automated regex search confirms exactly **zero occurrences** of `[99]` across the manuscript text, tables, captions, and references.

## 3. Investigation of Foundational Technical Citations

The manuscript text names several foundational algorithms, benchmarks, and legal frameworks:
- **MS-COCO Dataset:** Described in Section 4.1 with consortium link (`https://cocodataset.org`) and Lin et al. (ECCV 2014) metadata.
- **AdamW & OneCycleLR:** Described in Section 5.1 / Table 6 with optimizer parameters (lr=0.001, weight decay=1e-4).
- **StegaStamp & TrustMark:** Fully covered by canonical references `[18]` (Tancik et al., CVPR 2020) and `[28]` (Bui et al., ICCV 2025).
- **Madry et al. (PGD):** Referenced in Section 5.8 as the foundational white-box projected gradient descent adversary.
- **Statutory Instruments:** European Union AI Act (Regulation (EU) 2024/1689 Article 50) and California SB 942 (AI Transparency Act) are cited by legal statute designation in Section 1.

## 4. Complete Canonical Citation Mapping Table

| Ref | Citation Key | Author & Year | Venue | In-Text Location |
|:---:|:---|:---|:---|:---|
| **[1]** | `ba2025robust` | Ba et al. (2025) | arXiv preprint arXiv:2502.06418 | Section 2.1 |
| **[2]** | `bulychev2026watermarks` | Bulychev et al. (2026) | arXiv preprint arXiv:2605.16796 | Section 1; Section 2.2 |
| **[3]** | `chen2023highfrequency` | Chen et al. (2023) | arXiv preprint arXiv:2302.08637 | Section 2.2 |
| **[4]** | `evennou2026forensic` | Evennou et al. (2026) | arXiv preprint arXiv:2604.25491 | Section 2.3; Section 6.1 |
| **[5]** | `fernandez2023stablesignature` | Fernandez et al. (2023) | Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV) | Section 1; Section 2.1 |
| **[6]** | `goonatilake2026removing` | Goonatilake et al. (2026) | arXiv preprint arXiv:2605.09203 | Section 2.3; Section 6.1 |
| **[7]** | `yang2026remtracenet` | Yang et al. (2026) | arXiv preprint arXiv:2609.31694 | Section 2.3 |
| **[8]** | `ao2026awpd` | Ao et al. (2026) | Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW) | Section 2.3 |
| **[9]** | `guo2026vanishing` | Guo et al. (2026) | arXiv preprint arXiv:2602.20680 | Section 2.1 |
| **[10]** | `lei2024diffusetrace` | Lei et al. (2024) | arXiv preprint arXiv:2405.02696 | Section 2.1 |
| **[11]** | `liu2024imagewatermarks` | Liu et al. (2024) | arXiv preprint arXiv:2410.05470 | Section 2.3 |
| **[12]** | `muller2025blackbox` | Muller et al. (2025) | Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) | Section 2.2 |
| **[13]** | `tallam2025removing` | Tallam et al. (2025) | arXiv preprint arXiv:2505.08234 | Section 2.3 |
| **[14]** | `xian2024raw` | Xian et al. (2024) | arXiv preprint arXiv:2403.18774 | Section 2.1 |
| **[15]** | `yang2024stegananalysis` | Yang et al. (2024) | arXiv preprint arXiv:2406.09026 | Section 2.3 |
| **[16]** | `zhao2024invisible` | Zhao et al. (2024) | arXiv preprint arXiv:2306.01953 | Section 2.3 |
| **[17]** | `wen2023treering` | Wen et al. (2023) | Advances in Neural Information Processing Systems (NeurIPS 2023) | Section 1; Section 2.1 |
| **[18]** | `tancik2020stegastamp` | Tancik et al. (2020) | Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) | Section 1; Section 5.9 |
| **[19]** | `zhu2018hidden` | Zhu et al. (2018) | Proceedings of the European Conference on Computer Vision (ECCV) | Section 2.1 |
| **[20]** | `qi2026editing` | Qi et al. (2026) | arXiv preprint arXiv:2603.12949 | Section 2.1 |
| **[21]** | `gu2026denoising` | Gu et al. (2026) | arXiv preprint arXiv:2603.04696 | Section 2.1 |
| **[22]** | `fairoze2025difficulty` | Fairoze et al. (2025) | arXiv preprint arXiv:2502.04901 | Section 2.1 |
| **[23]** | `evennou2024swift` | Evennou et al. (2024) | Proceedings of the IEEE International Workshop on Information Forensics and Security (WIFS) | Section 2.3 |
| **[24]** | `dixit2026peccvai` | Dixit et al. (2026) | Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) | Section 2.1 |
| **[25]** | `liu2002svdbased` | Liu et al. (2002) | IEEE Transactions on Multimedia | Section 3.2 |
| **[26]** | `li2017deeper` | Li et al. (2017) | Proceedings of the IEEE International Conference on Computer Vision (ICCV) | Section 4.1 (PACS) |
| **[27]** | `yao2025yours` | Yao et al. (2025) | arXiv preprint arXiv:2509.05835 | Section 2.2 |
| **[28]** | `bui2025trustmark` | Bui et al. (2025) | Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV) | Section 3.2; Section 5.9 |
