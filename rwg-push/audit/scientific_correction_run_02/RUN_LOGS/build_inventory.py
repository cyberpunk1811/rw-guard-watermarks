import csv, hashlib, json, subprocess
from pathlib import Path

R1 = Path(r"d:\projects\rwg-push")
R2 = Path(r"D:\projects\rewm-guard")
R3 = Path(r"d:\new wm\RWGuard_Scientific_Revision_Inputs")
OUT = R1 / "audit" / "scientific_correction_run_02"
LOGS = OUT / "RUN_LOGS"

def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

# 1. Search key mystery tokens across all three roots
tokens = ["0.0483", "0.8087", "7,200", "7200", "82.7588", "multi-restart"]
hits = {t: [] for t in tokens}
for root in [R1, R2, R3]:
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        if any(seg in p.parts for seg in [".git", "__pycache__", ".venv", "scientific_correction_run_02", "data"]):
            continue
        if p.suffix.lower() not in {".py", ".md", ".txt", ".tex", ".bib", ".csv", ".json", ".log"}:
            continue
        if p.stat().st_size > 15_000_000:
            continue
        try:
            txt = p.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        for t in tokens:
            if t in txt:
                for ln, line in enumerate(txt.splitlines(), 1):
                    if t in line:
                        hits[t].append(f"{p}:{ln}: {line.strip()[:140]}")
                        if len([x for x in hits[t] if x.startswith(str(p))]) >= 3:
                            break

(LOGS / "token_search_hits.json").write_text(json.dumps(hits, indent=2), encoding="utf-8")

# 2. Inventory key artifacts with SHA-256
inventory_patterns = [
    (R1, ["rewm/*.py", "*.py", "scripts/*.py", "scripts/remediation/*.py", "tests/*.py",
          "checkpoints/**/*.pt", "checkpoints/**/*.json", "runs/**/*.pt", "runs/**/*.json",
          "results/**/*.json", "results/**/*.npz", "results/**/*.csv",
          "audit/data_leakage/*", "audit/final_independent_verification/*.json",
          "audit/final_independent_verification/verified_artifacts/*.json",
          "submission/cas_revised_v2/*.tex", "submission/cas_revised_v2/*.bib",
          "submission/cas_revised_v2/*.txt", "submission/cas_revised_v2/*.csv",
          "submission/cas_revised_v2/*.md", "submission/cas_revised_v2/figures/*"]),
    (R2, ["runs/**/*.pt", "runs/**/*.json", "results/**/*.json", "results/**/*.npz", "results/**/*.csv"]),
    (R3, ["**/*.tex", "**/*.bib", "**/*.txt", "**/*.md", "**/*.csv", "**/*.json", "**/*.pdf", "01_MANUSCRIPT/figures/*"]),
]

rows = []
seen_paths = set()
ev_idx = 1

def rel_label(root: Path, p: Path) -> str:
    if root == R1: return str(p.relative_to(R1)).replace("\\", "/")
    if root == R2: return "rewm-guard/" + str(p.relative_to(R2)).replace("\\", "/")
    return "revision-inputs/" + str(p.relative_to(R3)).replace("\\", "/")

def classify_origin(rel: str) -> str:
    if rel.startswith("submission/cas_revised_v2/"): return "prior_revision_pass_output"
    if rel.startswith("revision-inputs/"): return "input_handoff_bundle"
    return "canonical_repo_artifact"

for root, globs in inventory_patterns:
    for pat in globs:
        for p in sorted(root.glob(pat)):
            if not p.is_file() or p in seen_paths:
                continue
            seen_paths.add(p)
            rel = rel_label(root, p)
            h = sha256(p) if p.stat().st_size <= 250_000_000 else "SKIPPED_LARGE"
            rows.append({
                "evidence_id": f"EV-{ev_idx:03d}",
                "relative_path": rel,
                "file_type": p.suffix.lstrip(".") or "unknown",
                "size_bytes": p.stat().st_size,
                "mtime_local": str(p.stat().st_mtime),
                "sha256": h,
                "origin": classify_origin(rel),
                "directly_inspected": "YES" if p.suffix in {".py", ".json", ".csv", ".txt", ".tex", ".bib", ".md"} and p.stat().st_size < 2_000_000 else "HASH_AND_METADATA",
            })
            ev_idx += 1

with (OUT / "EVIDENCE_INVENTORY.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

print(f"Wrote {len(rows)} inventory items to EVIDENCE_INVENTORY.csv")
for t, lst in hits.items():
    print(f"Token '{t}': {len(lst)} hits")
