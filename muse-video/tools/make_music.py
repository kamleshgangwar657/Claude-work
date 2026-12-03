"""Generate the 9 BGM tracks (06_MUSIC_AND_EDIT.md, Prompt 5) with Suno via OpenSpeaker API. Instrumental (no sung words under narration)."""
import json, re, time, subprocess, urllib.request, urllib.error
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "audio/bgm"; OUT.mkdir(parents=True, exist_ok=True)
API = "https://api.ai33.pro"; KEY = "proxy-injected"
def req(url, body=None):
    for k in range(8):
        try:
            r = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                       headers={"xi-api-key": KEY, "Content-Type": "application/json"})
            return json.loads(urllib.request.urlopen(r, timeout=120).read())
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504) or k == 7: raise
            time.sleep(int(e.headers.get("Retry-After") or 0) or 3 * (k + 1))
md = (ROOT / "06_MUSIC_AND_EDIT.md").read_text()
tracks = []
for m in re.finditer(r"## BGM (\d): (.+?) \(.*?\*\*Style:\*\*\n```\n(.+?)\n```\n\*\*Lyrics:\*\*\n```\n(.+?)\n```", md, re.S):
    n, title, style, lyr = m.groups()
    sections = "\n".join(re.sub(r"^\[\d\d:\d\d\]\s*", "", l) for l in lyr.splitlines() if l.startswith("["))
    tracks.append((int(n), re.sub(r"[^\w ,']", "", title).strip()[:80], style + ", instrumental, no vocals, no lyrics", sections))
tasks = {}
for n, title, tags, lyrics in tracks:
    if (OUT / f"BGM{n}.mp3").exists(): continue
    r = req(f"{API}/v1s/task/music-generation", {"create_mode": "custom", "title": title, "tags": tags[:1000], "lyrics": lyrics})
    tasks[n] = r["task_id"]; print("started", n, title, flush=True)
while tasks:
    time.sleep(10)
    for n, tid in list(tasks.items()):
        t = req(f"{API}/v1/task/{tid}")
        if t["status"] == "done":
            urls = t["metadata"].get("all_audio_urls") or [t["metadata"]["audio_url"]]
            for i, u in enumerate(urls[:2]):
                subprocess.run(["curl", "-sfL", "-o", str(OUT / (f"BGM{n}.mp3" if i == 0 else f"BGM{n}_alt.mp3")), u], check=True)
            print("done", n, flush=True); del tasks[n]
        elif t["status"] == "error":
            print("error", n, t.get("error_message"), flush=True); del tasks[n]
print("ALL DONE")
