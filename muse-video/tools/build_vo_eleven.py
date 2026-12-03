"""ElevenLabs voiceover via OpenSpeaker API (api.ai33.pro): narrator = Shardul K (as in the tutorial) + character voices.
Key is injected by the environment's network proxy; the header value here is a placeholder."""
import re, subprocess, sys, json, time, urllib.request, urllib.error
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
TMP = Path(sys.argv[1]) / "vo11"; TMP.mkdir(exist_ok=True)
OUT = ROOT / "audio"; OUT.mkdir(exist_ok=True)
API = "https://api.ai33.pro"; KEY = "proxy-injected"
VOICE = {  # speaker -> (voice_id, speed, ffmpeg effect)
    "NARRATOR": ("elevenlabs_6EphsklDopDQ6eRkwNHT", 1.0, "aecho=0.8:0.5:40:0.15"),   # Shardul K – Hindu Mythology Storyteller
    "जलंधर":   ("elevenlabs_WffdYtALnWHwMOtLM7Hk", 1.0, "asetrate=44100*0.94,aresample=44100,aecho=0.8:0.6:60:0.3"),  # Jeet - Bollywood Villain, deeper
    "महादेव":  ("elevenlabs_HvtjkB4qXezhvD9lP84O", 0.9, "aecho=0.8:0.7:80:0.35"),     # Pavan M - Grand Hindu Mythology
    "नंदी":    ("elevenlabs_HBZPYXXu7MHBOUlDZtD6", 1.0, "aecho=0.8:0.6:50:0.3"),      # Rakshit - Angry & Intense
    "असुर दूत": ("elevenlabs_QCoV0Kn148gUghevEKxC", 1.0, "anull"),                     # Raqib - Angry & Loud
    "लक्ष्मी":  ("elevenlabs_FWGi6hLNzmq5DK8hxg9K", 1.0, "aecho=0.8:0.5:40:0.15"),     # Pratyasha M - Soft Devotional
    "पार्वती":  ("elevenlabs_OnEBeQazKx29cIsjC5EQ", 1.0, "aecho=0.8:0.6:50:0.25"),     # Riya Rao - Epic Mythology
    "वृंदा":   ("elevenlabs_ezeAwLRjAfnEJDChFnOB", 1.0, "aecho=0.8:0.5:40:0.2"),      # Nitya - Emotional Mythology
}
def req(url, data=None, headers=None):
    h = {"xi-api-key": KEY, **(headers or {})}
    for k in range(8):
        try:
            r = urllib.request.Request(url, data=data, headers=h)
            return json.loads(urllib.request.urlopen(r, timeout=120).read())
        except urllib.error.HTTPError as e:   # 429 / 503 server_busy: retry with backoff
            if e.code not in (429, 500, 502, 503, 504) or k == 7: raise
            time.sleep(int(e.headers.get("Retry-After") or 0) or 2 * (k + 1))
def tts(text, voice, speed, out):
    b = "----b0undary"; body = b""
    for k, v in (("text", text), ("voice_id", voice), ("speed", str(speed))):
        body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
    body += f"--{b}--\r\n".encode()
    tid = req(f"{API}/v3/text-to-speech", body, {"Content-Type": f"multipart/form-data; boundary={b}"})["task_id"]
    for _ in range(120):
        t = req(f"{API}/v1/task/{tid}")
        if t["status"] == "done":
            subprocess.run(["curl","-sfL","-o",str(out),t["metadata"]["audio_url"]], check=True); return
        if t["status"] == "error": raise RuntimeError(t.get("error_message"))
        time.sleep(2)
    raise TimeoutError(tid)
def run(*a): subprocess.run(a, check=True, stdin=subprocess.DEVNULL, capture_output=True)
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(f)]))
moments = [m.strip() for m in (ROOT/"tools/script_v2.txt").read_text().split("\n\n") if m.strip()]
starts = [i*20 for i in range(15)] + [300]; wins = [20]*15 + [30]
scene_files = []
for si, text in enumerate(moments, 1):
    parts = []
    for li, line in enumerate(text.splitlines()):
        m = re.match(r'^(\S[^:]*?):\s*"(.+)"$', line.strip())
        spk, say = (m.group(1), m.group(2)) if m and m.group(1) in VOICE else ("NARRATOR", line.strip())
        v, sp, fx = VOICE[spk]
        mp3 = TMP / f"s{si:02d}_{li}.mp3"; wav = TMP / f"s{si:02d}_{li}.wav"
        if not mp3.exists() or mp3.stat().st_size == 0:
            tts(say, v, sp, mp3)
        run("ffmpeg","-y","-i",str(mp3),"-af",f"{fx},apad=pad_dur=0.3","-ar","44100","-ac","2",str(wav))
        parts.append(wav)
    lst = TMP / f"s{si:02d}.txt"; lst.write_text("".join(f"file '{p}'\n" for p in parts))
    raw = TMP / f"s{si:02d}_raw.wav"; run("ffmpeg","-y","-f","concat","-safe","0","-i",str(lst),str(raw))
    d = dur(raw); room = wins[si-1] - 0.5; tempo = min(max(1.0, d/room), 1.25)
    fin = TMP / f"s{si:02d}.wav"; run("ffmpeg","-y","-i",str(raw),"-af",f"atempo={tempo:.3f}",str(fin))
    print(f"scene {si}: {d:.1f}s -> tempo {tempo:.2f} -> {d/tempo:.1f}s (window {wins[si-1]}s)", flush=True)
    scene_files.append(fin)
inputs, flt = [], []
for i, f in enumerate(scene_files):
    inputs += ["-i", str(f)]; ms = int((starts[i]+0.25)*1000); flt.append(f"[{i}]adelay={ms}|{ms}[a{i}]")
flt.append("".join(f"[a{i}]" for i in range(len(scene_files))) + f"amix=inputs={len(scene_files)}:normalize=0,apad=whole_dur=330[out]")
vo = TMP / "vo.wav"
run("ffmpeg","-y",*inputs,"-filter_complex",";".join(flt),"-map","[out]","-t","330",str(vo))
run("ffmpeg","-y","-i",str(vo),"-af","loudnorm=I=-16:TP=-1.5","-ar","44100","-b:a","160k",str(OUT/"voiceover_elevenlabs.mp3"))
print("done")
