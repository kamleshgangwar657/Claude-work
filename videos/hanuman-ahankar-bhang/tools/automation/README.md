# Muse.ai automation

These scripts drive a logged-in Muse.ai browser to generate clips.

1. Start the browser: `node live2.js $WORK`. It uses the persistent profile `$WORK/profile`.
   - In a new session, log in once in that browser. The user gives the email OTP.
   - Never commit the profile.
2. Build the clip messages: `python3 tools/clips.py $WORK/msgs`. This writes `msgs/*.txt` and `manifest.json`.
3. Generate all clips: `WORK=... VIDEO=... bash batch.sh`.
   - It generates every clip that does not exist yet, using last-frame chaining.
   - It retries a failed clip twice.
   - It copies finished clips to `$VIDEO/clips`.
   - To stop after a given clip, put that clip's id in `$WORK/stop_after`.
4. One clip only: `WORK=... bash genclip.sh OUT MSGFILE img1 img2 ... [prev_last.png]`.

`tts.py` is the free edge-tts fallback. It is not needed now that the OpenSpeaker voice clone is used.
