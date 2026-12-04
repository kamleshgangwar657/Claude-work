"""Generate one Suno BGM track per scene (tools/music_scenes.json) via OpenSpeaker API. Instrumental (no sung words under narration)."""
import json, re, time, subprocess, urllib.request, urllib.error
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "audio/bgm_scenes"; OUT.mkdir(parents=True, exist_ok=True)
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
# one track per scene, written for that scene's situation (tools/music_scenes.json)
tracks = [(m["scene"], m["title"], m["tags"] + ", instrumental, no vocals, no lyrics, background score", m["lyrics"])
          for m in json.loads((ROOT / "tools/music_scenes.json").read_text())]
tasks = {}
for n, title, tags, lyrics in tracks:
    if (OUT / f"S{n:02d}.mp3").exists(): continue
    r = req(f"{API}/v1s/task/music-generation", {"create_mode": "custom", "title": title, "tags": tags[:1000], "lyrics": lyrics})
    tasks[n] = r["task_id"]; print("started", n, title, flush=True)
while tasks:
    time.sleep(10)
    for n, tid in list(tasks.items()):
        t = req(f"{API}/v1/task/{tid}")
        if t["status"] == "done":
            urls = t["metadata"].get("all_audio_urls") or [t["metadata"]["audio_url"]]
            for i, u in enumerate(urls[:2]):
                subprocess.run(["curl", "-sfL", "-o", str(OUT / (f"S{n:02d}.mp3" if i == 0 else f"S{n:02d}_alt.mp3")), u], check=True)
            print("done", n, flush=True); del tasks[n]
        elif t["status"] == "error":
            print("error", n, t.get("error_message"), flush=True); del tasks[n]
print("ALL DONE")
