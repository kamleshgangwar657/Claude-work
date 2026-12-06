"""Build the recap video: each narration line's voiceover over its Muse image, with a slow zoom.
usage: python3 assemble.py <images_dir> <voiceover_dir> <work_dir> <out.mp4>"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from script_lines import LINES

IMG, VO, WORK, OUT = sys.argv[1:5]
os.makedirs(WORK, exist_ok=True)
FPS, GAP = 30, 0.25

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                 "-of", "csv=p=0", p], capture_output=True, text=True).stdout)

parts = []
for i in range(len(LINES)):
    img, aud, clip = f"{IMG}/{i:02d}.webp", f"{VO}/{i:02d}.mp3", f"{WORK}/c{i:02d}.mp4"
    d = dur(aud) + GAP
    frames = int(d * FPS) + 1
    zoom_in = i % 2 == 0  # alternate zoom in / zoom out
    z = "min(1.0+0.08*on/{n},1.08)".format(n=frames) if zoom_in else "max(1.08-0.08*on/{n},1.0)".format(n=frames)
    vf = (f"scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160,"
          f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s=1920x1080:fps={FPS},"
          f"format=yuv420p")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", img, "-i", aud,
                    "-filter_complex", f"[0]{vf}[v];[1]apad=pad_dur={GAP},aresample=44100[a]",
                    "-map", "[v]", "-map", "[a]", "-t", f"{d:.3f}",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-c:a", "aac", "-b:a", "192k", "-ac", "2", clip], check=True)
    parts.append(clip)
    print("clip", i, f"{d:.1f}s", flush=True)

with open(f"{WORK}/list.txt", "w") as f:
    f.writelines(f"file '{p}'\n" for p in parts)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{WORK}/list.txt",
                "-c", "copy", "-movflags", "+faststart", OUT], check=True)
print("video", OUT, f"{dur(OUT):.1f}s")
