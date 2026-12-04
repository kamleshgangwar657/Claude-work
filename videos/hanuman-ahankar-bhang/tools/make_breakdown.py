#!/usr/bin/env python3
"""Build 04_SCENE_BREAKDOWN.md from the script narration + tools/scene_plan.py."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from scene_plan import S
script = open(os.path.join(ROOT, "02_SCRIPT_Hanuman_Ahankar_Bhang.md")).read()
N = dict(re.findall(r'^- (S\d\d_C\d): (.+)$', script, re.M))
# also write narration_per_clip.txt (rule format CLIP_ID|text)
with open(os.path.join(ROOT, "tools", "narration_per_clip.txt"), "w") as f:
    for k in sorted(N): f.write(f"{k}|{N[k]}\n")
out = ["# Phase 3: Scene-by-Scene Breakdown (Muse.ai version)\n",
       "Har scene 20 sec ka hai, yani 2 Muse clips. Audio: **sirf narrator**. Har clip ki narration usi clip ke drishya se 100% match karti hai.",
       "`*` wale elements ki sheet nahi hai; woh prompt mein hi describe honge. Clip-wise 7-shot prompts Phase 4 mein `05_MUSE_CLIP_PROMPTS.md` mein aayenge.\n"]
sheets = set()
for i, (k, (title, sfx, el, vis)) in enumerate(sorted(S.items())):
    t0 = i * 20
    out.append(f"## Scene {i+1} | {t0//60:02d}:{t0%60:02d}–{(t0+20)//60:02d}:{(t0+20)%60:02d} | {title}")
    out.append(f"- **Clips:** {k}_C1, {k}_C2 (2 × 10 sec)")
    for c in (1, 2):
        out.append(f"- **{k}_C{c} Narration:** {N[f'{k}_C{c}']}")
        out.append(f"- **{k}_C{c} Visual:** {vis[c-1]}")
    out.append(f"- **SFX / Mood:** {sfx}")
    out.append(f"- **Elements:** {', '.join(el)}\n")
    sheets.update(e for e in el if not e.startswith("*"))
out.append("## Totals")
out.append(f"- Scenes: {len(S)}; Muse clips: {2*len(S)}; runtime {len(S)*20//60}:{len(S)*20%60:02d} (scenes ke beech transitions ke baad ~27:30)")
out.append(f"- Sheets used ({len(sheets)}): {', '.join(sorted(sheets))}")
open(os.path.join(ROOT, "04_SCENE_BREAKDOWN.md"), "w").write("\n".join(out) + "\n")
print(len(S), len(N), sorted(sheets))
