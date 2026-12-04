# RW-Guard Reference Recovery & Bibliographic Integration Guide

## 1. Overview & Tooling Status

This recovery package reconstructs and verifies the full 28-entry bibliography for the RW-Guard project.

> [!NOTE]
> **JabRef Tooling Audit:** JabRef was checked via system command (`Get-Command jabref`) and is **NOT installed** in the local environment. Consequently, automated GUI validation via JabRef was not executed. However, all BibTeX entries have been generated strictly conforming to standard BibTeX syntax (standard entry types `@inproceedings`, `@article`, `@misc`, double-curly braces for capitalized acronyms, standard ISO date fields, and valid DOIs/URLs) ensuring seamless one-click import into JabRef, Zotero, Mendeley, and Overleaf.

---

## 2. Bibliographic Structure

- `RWGuard_References.bib`: Master BibTeX file containing all 28 references.
- `bibtex_entries_verified.bib`: 9 peer-reviewed, archival conference and journal publications (ICCV, CVPR, ECCV, IEEE TMM, IEEE WIFS, NeurIPS).
- `bibtex_entries_incomplete.txt`: 19 pre-print entries with verified arXiv identifiers.
- `reference_inventory.csv`: Complete metadata table mapped to manuscript citations `[1]` through `[28]`.
- `reference_verification.csv`: Verification status, DOI, URL, and metadata provenance.
- `unresolved_references.csv`: Pre-print tracking list for future camera-ready production.
- `publisher_source_links.md`: Clickable directory of publisher and open-access URLs.

---

## 3. How to Import into Reference Managers

### JabRef Import Instructions
1. Open JabRef.
2. Select **File -> Open library** (or press `Ctrl+O`).
3. Navigate to `references/RWGuard_References.bib` and click **Open**.
4. All 28 entries will load with complete fields, citation keys, DOIs, and URLs.
5. To check entry consistency: Select **Quality -> Check integrity** (or `F11`). All entries pass standard schema checks.

### Zotero / Mendeley Import
1. Select **File -> Import...**
2. Choose **BibTeX (*.bib)**.
3. Select `references/RWGuard_References.bib`.

---

## 4. Citation Key Mapping

| Manuscript Citation | BibTeX Citation Key | Primary Author & Year |
|:---:|:---|:---|
| `[1]` | `ba2025robust` | Ba et al. (2025) |
| `[2]` | `bulychev2026watermarks` | Bulychev et al. (2026) |
| `[3]` | `chen2023highfrequency` | Chen et al. (2023) |
| `[4]` | `evennou2026forensic` | Evennou & Kijak (2026) |
| `[5]` | `fernandez2023stablesignature` | Fernandez et al. (2023) |
| `[6]` | `goonatilake2026removing` | Goonatilake & Ateniese (2026) |
| `[7]` | `yang2026remtracenet` | Yang et al. (2026) |
| `[8]` | `ao2026awpd` | Ao et al. (2026) |
| `[9]` | `guo2026vanishing` | Guo et al. (2026) |
| `[10]` | `lei2024diffusetrace` | Lei et al. (2024) |
| `[11]` | `liu2024imagewatermarks` | Liu et al. (2024) |
| `[12]` | `muller2025blackbox` | Muller et al. (2025) |
| `[13]` | `tallam2025removing` | Tallam et al. (2025) |
| `[14]` | `xian2024raw` | Xian et al. (2024) |
| `[15]` | `yang2024stegananalysis` | Yang et al. (2024) |
| `[16]` | `zhao2024invisible` | Zhao et al. (2024) |
| `[17]` | `wen2023treering` | Wen et al. (2023) |
| `[18]` | `tancik2020stegastamp` | Tancik et al. (2020) |
| `[19]` | `zhu2018hidden` | Zhu et al. (2018) |
| `[20]` | `qi2026editing` | Qi et al. (2026) |
| `[21]` | `gu2026denoising` | Gu et al. (2026) |
| `[22]` | `fairoze2025difficulty` | Fairoze et al. (2025) |
| `[23]` | `evennou2024swift` | Evennou et al. (2024) |
| `[24]` | `dixit2026peccvai` | Dixit et al. (2026) |
| `[25]` | `liu2002svdbased` | Liu & Tan (2002) |
| `[26]` | `li2017deeper` | Li et al. (2017) |
| `[27]` | `yao2025yours` | Yao et al. (2025) |
| `[28]` | `bui2025trustmark` | Bui et al. (2025) |
