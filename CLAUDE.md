# Claude-work

The user makes Hindu mythology AI videos with this repository. They talk in Hinglish; reply in Hinglish.

**Whenever the user asks for a new video, follow `muse-video/00_VIDEO_RULES.md` exactly.** The user approved those rules after
the "Lord Shiva vs Jalandhara" video, which they called perfect. Apply them unless the user explicitly changes them.

- **Reference project:** `muse-video/`, the Shiva vs Jalandhara video.
  - Scripts are in `muse-video/tools/`; browser automation is in `muse-video/tools/automation/`.
  - The final video is `muse-video/final/final_video.mp4`.
- **New videos:** each one goes in its own folder, `videos/<topic-slug>/`, with a copy of the tools.
- **OpenSpeaker:** the API (api.ai33.pro) handles voice clone narration and Suno music.
  - Its key is a saved environment credential that the proxy injects. Send `xi-api-key: proxy-injected` as the header.
  - Never ask for keys in chat, and never use a key that was pasted in chat.
- **Narrator voice:** OpenSpeaker `clone_2755560`, made from the user's sample. Narration only, no character dialogue.
