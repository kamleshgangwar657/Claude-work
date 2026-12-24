"""Generate one voiceover MP3 per narration line with the cloned voice on ai33.pro (v3 TTS).
Keeps at most 8 tasks in the provider's queue (its limit is 10)."""
import json, os, subprocess, sys, time, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from script_lines import LINES

VOICE = "clone_2759054"
OUT = sys.argv[1]
MAX_INFLIGHT = 8
os.makedirs(OUT, exist_ok=True)

def sh(args):
    return subprocess.run(args, capture_output=True, text=True).stdout

def create(text):
    r = sh(["curl", "-s", "-m", "60", "-X", "POST", "https://api.ai33.pro/v3/text-to-speech",
            "-H", "xi-api-key: dummy", "--form-string", f"voice_id={VOICE}",
            "--form-string", "speed=1.1", "--form-string", f"text={text}"])
    try:
        return json.loads(r)["task_id"]
    except Exception:
        print("create failed:", r[:150], flush=True)
        return None

todo = [i for i in range(len(LINES)) if not os.path.exists(f"{OUT}/{i:02d}.mp3")]
inflight = {}
while todo or inflight:
    while todo and len(inflight) < MAX_INFLIGHT:
        tid = create(LINES[todo[0]][1])
        if not tid:
            break
        inflight[todo.pop(0)] = tid
    time.sleep(4)
    for i, tid in list(inflight.items()):
        j = json.loads(sh(["curl", "-s", f"https://api.ai33.pro/v1/task/{tid}", "-H", "xi-api-key: dummy"]))
        if j.get("status") == "done":
            sh(["curl", "-s", "-L", "-o", f"{OUT}/{i:02d}.mp3", j["metadata"]["audio_url"]])
            del inflight[i]
            print("saved", i, flush=True)
        elif j.get("status") == "error":
            print("error", i, j.get("error_message"), flush=True)
            del inflight[i]
            todo.append(i)
print("done")
