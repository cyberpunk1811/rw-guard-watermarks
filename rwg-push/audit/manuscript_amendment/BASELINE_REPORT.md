# Manuscript Amendment Baseline Verification Report

**Audit Timestamp:** 2026-11-07 16:45:00
**Active Repository:** `D:\projects\rwg-push`
**Git Working Branch:** `amendment/manuscript-final`

## 1. Core Frozen Deliverables Verification

| Component | File Path | File Size | SHA-256 Checksum | Integrity |
|:---|:---|:---:|:---|:---:|
| **Original Manuscript DOCX** | `manuscript/corrected_final_manuscript.docx` | 3,087,478 bytes | `3c65624ee9389770f7808cc3b8e5cc73236adff7cab7cd631ea6bafb9b98d6ec` | **VERIFIED** |
| **Original Manuscript PDF** | `manuscript/corrected_final_manuscript.pdf` | 1,052,901 bytes | `240017de1a4167975353b7127a4420126dfee0a3b73b83b5ee12aad27d842403` | **VERIFIED** |
| **Primary 7-Scheme Checkpoint** | `checkpoints/final/rwguard_final_7scheme.pt` | 9,909,673 bytes | `37680cdd2d4e5100cbb8aa1642e78b9bb3df373e79efd9f8512f89e15d0c0573` | **VERIFIED** |
| **Defended Checkpoint (Adv-Eps1)** | `runs/adv_eps1/best.pt` | 9,909,673 bytes | `27954fd43360830d76fa107036567e9486844fa85d6a058c84d438b2e6caefed` | **VERIFIED** |
| **Baseline Submission Archive** | `deliverables/RW_GUARD_FINAL_FACULTY_SUBMISSION.zip` | 22,395,198 bytes | `2db18226660354f9577d7aaa64a414f03520fc5d7b4b8e6a13d132e7e87ba91b` | **VERIFIED** |
| **Leakage Audit Submission Archive** | `deliverables/RW_GUARD_FINAL_FACULTY_SUBMISSION_WITH_LEAKAGE_AUDIT.zip` | 30,051,920 bytes | `b6d27320aff0a290c4b7cb4f8588c032b0a6cb81463ff538a0d17fa6f17df046` | **VERIFIED** |

**ZIP Archive CRC-32 Test:** PASSED (288 members)

## 2. Baseline Preservation Protocol

- The original manuscript files (`manuscript/corrected_final_manuscript.docx` and `.pdf`) remain strictly frozen and untouched.
- The original submission archive (`deliverables/RW_GUARD_FINAL_FACULTY_SUBMISSION_WITH_LEAKAGE_AUDIT.zip`) remains strictly frozen.
- Amendments will be applied to a dedicated working copy `manuscript/RWGuard_Final_Report_Amended.docx`.
- The final deliverables will be compiled into `RWGuard_Final_Report_Amended.docx`, `RWGuard_Final_Report_Amended.pdf`, and `RWGuard_Final_Submission_Amended.zip`.
