import json, re
from pathlib import Path

TEX = Path(r"d:\projects\rwg-push\submission\cas_revised_v2\RWGuard_CAS_Manuscript.tex")
OUT = Path(r"d:\projects\rwg-push\audit\scientific_correction_run_02\RUN_LOGS")
lines = TEX.read_text(encoding="utf-8").splitlines()

patterns = {
    "P05_resolution_overclaims": r"(resolution invariant|resolution-invariant|resolution invariance|arbitrary resolution|arbitrary input resolutions|seamless|seamlessly|resolution-agnostic)",
    "P05_shortcut_overclaims": r"(refuted|disprov|proved|proves)",
    "P05_repro_overclaims": r"(fully reconciled|fully reproducible|100%|exceptional)",
    "P16_multi_restart": r"multi-restart",
    "P18_project_history": r"(earlier draft|earlier manuscript|revision|earlier version|archived|active implementation repository|phase|handoff|companion)",
    "P15_author_placeholders": r"(Author confirmation required|Asrar|Rajesh|Eapen|Corresponding author|Competing interests|Funding|Ethics|CRediT|Generative-AI)",
}

report = {}
for k, pat in patterns.items():
    rx = re.compile(pat, re.I)
    matches = []
    for i, ln in enumerate(lines, 1):
        if rx.search(ln):
            matches.append({"line": i, "text": ln.strip()[:220]})
    report[k] = matches

(OUT / "p05_p15_p18_wording_scan.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
for k, m in report.items():
    print(f"{k}: {len(m)} hits")
