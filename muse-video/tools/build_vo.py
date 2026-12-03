"""Hindi voiceover (narrator + dialogue) with free edge-tts, fitted to each scene window, mixed onto the rough cut."""
import re, subprocess, sys, json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SP = Path(sys.argv[1])            # scratch dir holding tts.py
TMP = SP / "vo"; TMP.mkdir(exist_ok=True)
OUT = ROOT / "audio"; OUT.mkdir(exist_ok=True)
M, F = "hi-IN-MadhurNeural", "hi-IN-SwaraNeural"
# speaker -> (voice, rate, pitch, ffmpeg effect)
VOICE = {
    "NARRATOR": (M, "-8%", "-8Hz", "aecho=0.8:0.5:40:0.18"),   # Deep + light Echo (video ka CapCut step)
    "जलंधर": (M, "+0%", "-22Hz", "aecho=0.8:0.6:60:0.3,volume=1.3"),
    "महादेव": (M, "-15%", "-16Hz", "aecho=0.8:0.7:80:0.35"),
    "नंदी": (M, "+10%", "-4Hz", "aecho=0.8:0.6:50:0.3,volume=1.3"),
    "असुर दूत": (M, "+5%", "-12Hz", "volume=1.1"),
    "लक्ष्मी": (F, "-8%", "+2Hz", "aecho=0.8:0.5:40:0.15"),
    "पार्वती": (F, "+0%", "-6Hz", "aecho=0.8:0.6:50:0.25"),
    "वृंदा": (F, "-5%", "+0Hz", "aecho=0.8:0.5:40:0.2"),
}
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
        v, r, p, fx = VOICE[spk]
        mp3 = TMP / f"s{si:02d}_{li}.mp3"; wav = TMP / f"s{si:02d}_{li}.wav"
        if not mp3.exists() or mp3.stat().st_size == 0:
            for k in range(4):
                try: run("python3", str(SP/"tts.py"), v, say, str(mp3), r, p); break
                except subprocess.CalledProcessError:
                    if k == 3: raise
                    import time; time.sleep(3)
        run("ffmpeg","-y","-i",str(mp3),"-af",f"{fx},apad=pad_dur=0.35","-ar","44100","-ac","2",str(wav))
        parts.append(wav)
    lst = TMP / f"s{si:02d}.txt"; lst.write_text("".join(f"file '{p}'\n" for p in parts))
    raw = TMP / f"s{si:02d}_raw.wav"; run("ffmpeg","-y","-f","concat","-safe","0","-i",str(lst),str(raw))
    d = dur(raw); room = wins[si-1] - 0.6
    sp = max(1.0, d/room); fin = TMP / f"s{si:02d}.wav"
    run("ffmpeg","-y","-i",str(raw),"-af",f"atempo={sp:.3f}",str(fin))
    print(f"scene {si}: {d:.1f}s -> tempo {sp:.2f}")
    scene_files.append(fin)
# place each scene at its start time
inputs, flt = [], []
for i, f in enumerate(scene_files):
    inputs += ["-i", str(f)]; ms = int((starts[i]+0.3)*1000)
    flt.append(f"[{i}]adelay={ms}|{ms}[a{i}]")
flt.append("".join(f"[a{i}]" for i in range(len(scene_files))) + f"amix=inputs={len(scene_files)}:normalize=0,apad=whole_dur=330[out]")
vo = OUT / "voiceover_hindi.wav"
run("ffmpeg","-y",*inputs,"-filter_complex",";".join(flt),"-map","[out]","-t","330",str(vo))
run("ffmpeg","-y","-i",str(vo),"-b:a","128k",str(OUT/"voiceover_hindi.mp3")); vo.unlink()
rc = ROOT/"final/rough_cut.mp4"; outv = ROOT/"final/rough_cut_with_voiceover.mp4"
run("ffmpeg","-y","-i",str(rc),"-i",str(OUT/"voiceover_hindi.mp3"),"-filter_complex",
    "[0:a]volume=0.22[bg];[1:a]volume=1.6[v];[bg][v]amix=inputs=2:normalize=0,alimiter=limit=0.9[a]",
    "-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","128k",str(outv))
print("done", outv)
