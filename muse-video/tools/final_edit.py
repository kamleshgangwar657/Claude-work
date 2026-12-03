"""Final edit: 33 Muse clips -> scenes, 0.6s cross-dissolves between scenes, neutral lighting lift,
fade in/out, narrator-only voiceover aligned to each scene's new start time, Suno BGM with ducking."""
import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
VO = Path(sys.argv[1])   # dir with S01_C1.wav.. (per-clip narrator lines from build_vo_clips.py)
OUT = ROOT / "final" / "final_video.mp4"
NAR_SPEED = 1.0; XF = 0.6; FADE_IN = 0.8; FADE_OUT = 1.8; CLIP_VOL = 0.14
LIGHT = (ROOT / "tools/lighting_filter.txt").read_text().strip()
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(f)]))
clips = sorted((ROOT/"clips").glob("S*_C*.mp4"))
scenes = {}
for c in clips: scenes.setdefault(int(c.name[1:3]), []).append(c)
inputs, f, idx = [], [], 0
scene_len = []
for s in sorted(scenes):
    labs = []
    for c in scenes[s]:
        inputs += ["-i", str(c)]
        f.append(f"[{idx}:v]scale=1280:720,setsar=1,fps=24,settb=AVTB,format=yuv420p[v{idx}]")
        f.append(f"[{idx}:a]aresample=44100,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS[a{idx}]")
        labs.append(idx); idx += 1
    n = len(labs)
    f.append("".join(f"[v{i}][a{i}]" for i in labs) + f"concat=n={n}:v=1:a=1[sv{s}][sa{s}]")
    scene_len.append(sum(dur(c) for c in scenes[s]))
# chain cross-dissolves
starts = [0.0]; cur_v, cur_a, total = "[sv1]", "[sa1]", scene_len[0]
for k, s in enumerate(sorted(scenes)[1:], 1):
    off = total - XF
    f.append(f"{cur_v}[sv{s}]xfade=transition=fade:duration={XF}:offset={off:.3f}[xv{s}]")
    f.append(f"{cur_a}[sa{s}]acrossfade=d={XF}[xa{s}]")
    starts.append(off); cur_v, cur_a = f"[xv{s}]", f"[xa{s}]"; total = off + scene_len[k]
f.append(f"{cur_v}{LIGHT},fade=t=in:d={FADE_IN},fade=t=out:st={total-FADE_OUT:.3f}:d={FADE_OUT},format=yuv420p[vout]")
f.append(f"{cur_a}volume={CLIP_VOL}[bg]")
# narration: one line per clip (tools/narration_per_clip.txt), placed at the start of its own clip
nar = []
for k, sc in enumerate(sorted(scenes)):
    t = starts[k]
    for c in scenes[sc]:
        inputs += ["-i", str(VO / f"{c.stem}.wav")]
        ms = int((t + 0.35) * 1000)
        f.append(f"[{idx}:a]atempo={NAR_SPEED},adelay={ms}|{ms}[n{idx}]"); nar.append(f"[n{idx}]"); idx += 1
        t += dur(c)
f.append("".join(nar) + f"amix=inputs={len(nar)}:normalize=0,loudnorm=I=-16:TP=-1.5,asplit=2[nar][key]")
# background music: one Suno track per scene (tools/music_scenes.json), low volume, crossfaded, ducked under narration
MUS_VOL, XM, SKIP = 0.30, 1.5, 2.5
mus = []
sc_list = sorted(scenes)
for k, sc in enumerate(sc_list):
    st = 0.0 if k == 0 else starts[k] - XM / 2
    en = total if k == len(sc_list) - 1 else starts[k + 1] + XF + XM / 2
    d = en - st; ms = int(st * 1000); fin = 0.4 if k == 0 else XM
    inputs += ["-i", str(ROOT / f"audio/bgm_scenes/S{sc:02d}.mp3")]
    f.append(f"[{idx}:a]aresample=44100,aformat=channel_layouts=stereo,atrim=start={SKIP}:duration={d:.3f},asetpts=PTS-STARTPTS,"
             f"afade=t=in:d={fin},afade=t=out:st={d - XM:.3f}:d={XM},adelay={ms}|{ms}[m{idx}]")
    mus.append(f"[m{idx}]"); idx += 1
f.append("".join(mus) + f"amix=inputs={len(mus)}:normalize=0,volume={MUS_VOL}[mraw]")
f.append("[mraw][key]sidechaincompress=threshold=0.02:ratio=5:attack=40:release=600[musd]")
f.append(f"[bg][musd][nar]amix=inputs=3:normalize=0,afade=t=in:d={FADE_IN},afade=t=out:st={total-FADE_OUT:.3f}:d={FADE_OUT},alimiter=limit=0.95[aout]")
cmd = ["ffmpeg","-nostdin","-loglevel","error","-y",*inputs,"-filter_complex",";".join(f),"-map","[vout]","-map","[aout]",
       "-t",f"{total:.3f}","-c:v","libx264","-preset","medium","-b:v","2100k","-maxrate","2800k","-bufsize","5600k",
       "-c:a","aac","-b:a","160k","-movflags","+faststart",str(OUT)]
print("scene starts:", [round(x,2) for x in starts], "total", round(total,2), flush=True)
subprocess.run(cmd, check=True)
print("done", OUT)
