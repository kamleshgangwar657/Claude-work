# Video banane ke niyam (har nayi video par yahi lagu honge)

Ye niyam "Lord Shiva vs Jalandhara" video se tay hue hain, jo user ne **perfect** kahi. Har nayi mythology video bilkul isi tareeke se banegi.
Jab tak user khud kuch alag na kahe, in niyamon ko mat badlo. Baat-cheet user ke saath **Hinglish** mein karni hai.

## 0. Nayi video kahan banegi

- Har video ka apna folder hoga: `videos/<topic-slug>/`, jaise `videos/durga-vs-mahishasura/`.
- `muse-video/tools/` ki scripts us folder ke `tools/` mein copy karo, aur topic ke hisaab se lists badlo:
  - `clips.py`: CLIPS, LOOK aur KIND
  - `shots_v2.py`
  - `narration_per_clip.txt`
  - `music_scenes.json`
- Scripts `ROOT = tools ka parent folder` maanti hain, isliye har video ka folder alag rehta hai.
- Shiva vs Jalandhara ka poora kaam `muse-video/` mein reference ke liye rakha hai.

## 1. Script aur reference sheets (tutorial ka tareeka)

1. **Topic:** user deta hai, ya Prompt 1 (Topic Generator) se chuno.
2. **Script, Prompt 2 (Master Script Architect):**
   - Phase 1 ke 4 sawal user se poocho.
   - Audio mode hamesha **Narration only** rakho. **Koi character dialogue nahi.**
   - Phase 2 mein script likho.
   - Phase 3 mein scenes bano. Har scene 20 sec ka hoga, aakhri scene 30 sec ka ho sakta hai.
3. **Master list:** saare characters, groups, props/weapons aur locations.
4. **Prompt 3 image prompts:** har item ke liye 3-panel reference sheet ka prompt user ko do. User sheets ChatGPT mein banakar deta hai. Har sheet `reference_sheets/NAME.png` mein save karo.

## 2. Video clips (Muse.ai)

- **Clip ki lambai:** har clip **10 sec** ki. 20 sec ka scene = 2 clips, 30 sec ka scene = 3 clips.
- **Prompt ka format:** har clip ka prompt video ke **Prompt 4 output format** mein ho:
  - `SCENE N — TITLE (CLIP x OF y)`, `TOTAL SHOTS: 7`, `FORMAT: …`
  - image tags, jaise `image1 : SHIVA`
  - GLOBAL VISUAL STYLE, CHARACTER CONSISTENCY
  - `SHOT 1 — …` se `SHOT 7 — …` tak
  - AUDIO AND GENERATION RESTRICTIONS, CONTINUITY REQUIREMENTS, FINAL OUTPUT

  10 sec mein **7 shots** honge (tutorial mein 20 sec = 15 shots tha).
- **Images upload karna:** scene ki reference sheets usi order mein upload karo jaise tags mein likhi hain.
- **Last-frame chaining:**
  - Pehli clip ko chhod kar, har clip ke saath **pichhli clip ka aakhri frame** sabse aakhir mein upload karo.
  - Tag hoga: `imageK : LAST FRAME OF THE PREVIOUS CLIP (SHOT 1 must start exactly from this frame)`.
  - Isse poori video mein continuity bani rehti hai.
- **Skin ka rang:** sirf Shiva, Vishnu aur blue-skinned asura neele honge. Baaki sab characters ki skin normal insaani hogi. Ye STYLE line mein likhna hai.
- **Bachche wale scene:** Muse असली छोटे बच्चे वाली वीडियो नहीं बनाता. Isliye bachcha hamesha **roshni aur jal se bana दिव्य बालक-रूप** ("small luminous child-shaped figure made of blue-gold light") dikhega. Narration aur screen ek jaise rahenge.
- **Har clip ki jaanch:** har clip ka contact sheet dekho. Galat character, galat rang ya galat hathiyar ho to prompt sudhaaro aur wo clip dobara banao.
- **Automation:** Playwright browser user ke Muse account mein login rehta hai. Naye session mein user se login aur OTP maango.
  - `genclip.sh` ek clip banata hai.
  - `batch.sh` saari clips ek ke baad ek banata hai.

## 3. Narration (sirf narrator)

- **Koi dialogue nahi:** character ki baat bhi narrator hi bolega, indirect speech mein, jaise "जलंधर ने गरजकर ललकारा".
- **Har clip ki ek line:** har 10 sec ki clip ke liye ek narration line (`tools/narration_per_clip.txt`, format `CLIP_ID|text`).
  - Line **usi clip mein dikh rahe drishya** ke baare mein ho. Scene aur aawaz 100% match hone chahiye.
  - Kahani bhi usi line se aage badhe.
- **Aawaz:** user ke sample se clone ki gayi aawaz, OpenSpeaker voice `clone_2755560`.
- **Speed:** API speed `0.935`, jo user ki maangi hui 1.10x hai.
- **Line kab shuru ho:** har line clip shuru hone ke **0.2 sec** baad shuru ho.
- **Line ki lambai, taaki beech mein chuppi na rahe:**
  - Normal clip mein line ~9.0–9.5 sec ki ho.
  - Scene ki aakhri clip mein ~8.5–9.0 sec ki ho, kyunki wahan transition aata hai.
  - Line chhoti ho to usi drishya ke shabd jodo. Lambi ho to chhoti karo.
  - Line 8% se zyada tez karni pade to use chhota karo.
  - Do lines ke beech average gap 1 sec se kam ho.
- **Script:** `tools/build_vo_clips.py`.

## 4. Background music

- **Har scene ka apna track:** har scene ke liye ek alag AI music track, Suno se, OpenSpeaker ke through (`tools/music_scenes.json`, script `tools/make_music.py`).
- **Prompt:** usi scene ki situation aur mood par likho, jaise toofan, aag, samudra, yuddh, shok ya jeet.
- **Instrumental:** hamesha instrumental (`instrumental, no vocals, no lyrics`). Bante hi check karo ki koi gaane ke bol to nahi hain.
- **Mix:**
  - music ki volume **0.30** rakho, yani halki aawaz mein background;
  - narrator bolte waqt music dheema ho (sidechain ducking);
  - scene badalne par 1.5 sec ka crossfade;
  - har track ke shuru ke 2.5 sec chhod do.

## 5. Lighting aur editing

- **Rang neutral:** koi teal ya orange tint nahi, saturation lagbhag wahi.
- **Roshni:** sirf andhere hisson mein roshni badhao, jaise professional video mein hoti hai (`tools/lighting_filter.txt`).
- **Transitions aur fade:**
  - scene badalne par 0.6 sec ka cross-dissolve;
  - shuruaat mein 0.8 sec ka fade-in, aakhir mein 1.8 sec ka fade-out;
  - ek scene ki do clips ke beech koi transition nahi, kyunki wo last frame se pehle hi judi hui hain.
- **Clips ki apni aawaz:** 14% par.
- **Final file:** `final/final_video.mp4` (script `tools/final_edit.py`). GitHub limit ki wajah se file 100 MB se chhoti honi chahiye; video bitrate ~2.1 Mbps.

## 6. Final jaanch (bhejne se pehle)

1. Do-teen jagah video ka frame dekho aur us waqt ki narration sun kar (transcribe karke) pakka karo ki bola hua drishya screen par dikh raha hai.
2. Narration ke gap naapo.
3. Commit karo, push karo, aur video user ko bhejo.

## 7. API keys aur suraksha

- **OpenSpeaker (api.ai33.pro):** key environment mein save hai. Network proxy ise apne aap jodta hai, code mein `xi-api-key: proxy-injected` likhna hai.
  - Isi se ElevenLabs/clone voice, Suno music aur voice clone bante hain.
- **Key kabhi chat mein nahi:** user key chat mein paste kare to use kisi command mein mat use karo, aur user ko key revoke karne ko kaho.
- **Nayi key:** ho to `request_credential` form se lo.
- **User ki private jaankari** (email waghaira) kisi bahari service ko mat bhejo.
