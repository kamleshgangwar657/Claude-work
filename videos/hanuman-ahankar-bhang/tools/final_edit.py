"""Final edit for the long (170-clip) video, same look and mix rules as muse-video/tools/final_edit.py:
0.6s cross-dissolves between scenes, neutral lighting lift, fade in/out, narrator line at the start of its own clip,
one Suno BGM track per chapter (tools/music_scenes.json, keyed by the chapter's first scene), ducked under narration.
Rendered in stages (scene -> chapter -> film) so ffmpeg never opens hundreds of inputs at once.
Usage: python3 tools/final_edit.py <work_dir>   (work_dir has clips/S01_C1.mp4.. and voclip/S01_C1.wav..)"""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
W = Path(sys.argv[1]); CLIPS = W / "clips"; VO = W / "voclip"; TMP = W / "edit"; TMP.mkdir(exist_ok=True)
import os
OUT = Path(os.environ.get("OUT_FILE", ROOT / "final" / "final_video.mp4")); OUT.parent.mkdir(exist_ok=True)
VBR = sys.argv[2] if len(sys.argv) > 2 else "2100k"
XF = 0.6; FADE_IN = 0.8; FADE_OUT = 1.8; CLIP_VOL = 0.14; MUS_VOL, XM, SKIP = 0.30, 1.5, 2.5; SR = 44100
LIGHT = (ROOT / "tools/lighting_filter.txt").read_text().strip()
MID = ["-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "-ar", str(SR), "-ac", "2"]
def run(*a): subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *a], check=True)
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(f)]))

clips = sorted(CLIPS.glob("S*_C?.mp4"))
scenes = {}
for c in clips: scenes.setdefault(int(c.name[1:3]), []).append(c)
sc_list = sorted(scenes)
chap_first = [m["scene"] for m in json.loads((ROOT / "tools/music_scenes.json").read_text())]
chapters = [[s for s in sc_list if a <= s < b] for a, b in zip(chap_first, chap_first[1:] + [999])]
chapters = [c for c in chapters if c]

# 1) scene files: its clips concatenated (hard cuts inside a scene, the clips are frame-chained)
scene_len = {}
for s in sc_list:
    out = TMP / f"scene_{s:02d}.mkv"; ins, fl = [], []
    for i, c in enumerate(scenes[s]):
        ins += ["-i", str(c)]
        fl.append(f"[{i}:v]scale=1280:720,setsar=1,fps=24,settb=AVTB,format=yuv420p[v{i}];"
                  f"[{i}:a]aresample={SR},aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS[a{i}]")
    n = len(scenes[s])
    fl.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]")
    if not out.exists(): run(*ins, "-filter_complex", ";".join(fl), "-map", "[v]", "-map", "[a]", *MID, str(out))
    scene_len[s] = sum(dur(c) for c in scenes[s])

def xfade_chain(files, lens, out):
    ins, fl, total = [], [], lens[0]
    for f in files: ins += ["-i", str(f)]
    cv, ca = "[0:v]", "[0:a]"
    for k in range(1, len(files)):
        off = total - XF
        fl.append(f"{cv}[{k}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[xv{k}]")
        fl.append(f"{ca}[{k}:a]acrossfade=d={XF}[xa{k}]")
        cv, ca, total = f"[xv{k}]", f"[xa{k}]", off + lens[k]
    if len(files) == 1: fl = ["[0:v]null[xv0]", "[0:a]anull[xa0]"]; cv, ca = "[xv0]", "[xa0]"
    if not out.exists(): run(*ins, "-filter_complex", ";".join(fl), "-map", cv, "-map", ca, *MID, str(out))
    return total

# 2) chapter files, 3) the whole film (picture + clip ambience)
ch_files, ch_len = [], []
for k, ch in enumerate(chapters):
    f = TMP / f"chap_{k:02d}.mkv"
    ch_len.append(xfade_chain([TMP / f"scene_{s:02d}.mkv" for s in ch], [scene_len[s] for s in ch], f)); ch_files.append(f)
film = TMP / "film.mkv"
total = xfade_chain(ch_files, ch_len, film)

# global scene start times (identical to one flat xfade chain)
starts, t = {}, 0.0
for k, s in enumerate(sc_list):
    starts[s] = t; t += scene_len[s] - XF

# 4) narration track: each clip's line placed 0.2s after its clip starts
def read_wav(p):
    with wave.open(str(p)) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, w.getnchannels())
    return a.astype(np.float32) / 32768
nar = np.zeros((int((total + 1) * SR), 2), np.float32)
for s in sc_list:
    t = starts[s]
    for c in scenes[s]:
        a = read_wav(VO / f"{c.stem}.wav"); i = int((t + 0.2) * SR)
        nar[i:i + len(a)] += a[: len(nar) - i]; t += dur(c)
nar_f = TMP / "nar.wav"
with wave.open(str(nar_f), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(nar, -1, 1) * 32767).astype(np.int16).tobytes())

# 5) music track: one track per chapter, crossfaded at chapter boundaries
ins, fl, mus = [], [], []
for k, ch in enumerate(chapters):
    st = 0.0 if k == 0 else starts[ch[0]] - XM / 2
    en = total if k == len(chapters) - 1 else starts[chapters[k + 1][0]] + XF + XM / 2
    d = en - st; ms = int(st * 1000); fin = 0.4 if k == 0 else XM
    ins += ["-stream_loop", "-1", "-i", str(ROOT / f"audio/bgm_scenes/S{ch[0]:02d}.mp3")]
    fl.append(f"[{k}:a]aresample={SR},aformat=channel_layouts=stereo,atrim=start={SKIP}:duration={d:.3f},asetpts=PTS-STARTPTS,"
              f"afade=t=in:d={fin},afade=t=out:st={d - XM:.3f}:d={XM},adelay={ms}|{ms}[m{k}]")
    mus.append(f"[m{k}]")
fl.append("".join(mus) + f"amix=inputs={len(mus)}:normalize=0,volume={MUS_VOL}[m]")
mus_f = TMP / "music.wav"
run(*ins, "-filter_complex", ";".join(fl), "-map", "[m]", "-t", f"{total:.3f}", "-ar", str(SR), "-ac", "2", str(mus_f))

# 6) final mix + grade + encode
fl = [f"[0:v]{LIGHT},fade=t=in:d={FADE_IN},fade=t=out:st={total-FADE_OUT:.3f}:d={FADE_OUT},format=yuv420p[vout]",
      f"[0:a]volume={CLIP_VOL}[bg]",
      "[1:a]loudnorm=I=-16:TP=-1.5,asplit=2[nar][key]",
      "[2:a][key]sidechaincompress=threshold=0.02:ratio=5:attack=40:release=600[musd]",
      f"[bg][musd][nar]amix=inputs=3:normalize=0,afade=t=in:d={FADE_IN},afade=t=out:st={total-FADE_OUT:.3f}:d={FADE_OUT},alimiter=limit=0.95[aout]"]
print("chapters:", [c[0] for c in chapters], "total", round(total, 2), flush=True)
run("-i", str(film), "-i", str(nar_f), "-i", str(mus_f), "-filter_complex", ";".join(fl), "-map", "[vout]", "-map", "[aout]",
    "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "medium", "-b:v", VBR, "-maxrate", "2800k", "-bufsize", "5600k",
    "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(OUT))
print("done", OUT)
