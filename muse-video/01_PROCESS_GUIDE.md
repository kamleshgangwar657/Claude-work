# Mythology Action Video: Pura Process (Muse.ai version)

Source video: "Make-AI-Mythological" tutorial (20:40 min). Isme Katha Sagar / Order of Legends style ki video
Seedance 2.5 se banayi gayi hai. Yahan har step video se decode karke likha hai, aur saath mein
**Muse.ai (10 second clip)** ke hisaab se kya badalna hai, wo bhi likha hai.

---

## 0. Video ka structure (timeline)

| Time | Kya dikhaya |
|---|---|
| 00:00–01:37 | Demo film: "Shiva vs Jalandhara" (final result ka sample) |
| 01:37–02:10 | Katha Sagar aur Order of Legends channel ka example (7 video mein 74K+ subscribers) |
| 02:10–03:27 | Google Doc ke 4 tab, Prompt 1 se topic chunna |
| 03:27–05:05 | Prompt 2 (Script Architect): Phase 1 aur Phase 2 |
| 05:05–06:50 | Prompt 3: character reference sheets (ChatGPT image) |
| 06:50–08:27 | Phase 3: scene-by-scene breakdown, NEXT/CONTINUE, reference checklist |
| 08:27–15:20 | Prompt 4: har scene ke shots, Lumina (Seedance 2.5) mein video |
| 15:20–16:44 | ElevenLabs voiceover |
| 16:44–19:10 | Prompt 5: background music (Flow Music aur Suno) |
| 19:10–20:10 | CapCut editing (voice changer: echo aur deep) |
| 20:10–20:40 | Export, outro |

---

## 1. Google Doc ke tabs (sab prompts ek jagah)

Doc mein tabs hain: **Topic Generator**, **MASTER PROMPT: VIDEO SCRIPT ARCHITECT**, **CHARACTER, PROP or LOCATION**,
**Tab 3 (shot prompt)** aur music prompt. Mobile par tabs ka list wala menu kholkar dekh sakte ho.

## 2. Step 1: Topic (Prompt 1, Topic Generator)

1. Topic Generator tab ka poora text upar se neeche tak select karke copy karo.
2. ChatGPT mein **new chat** kholo, paste karke enter dabao.
3. 20 topic milenge (Part 1: Avatar vs Demon / Deva vs Asura, Part 2: baaki). Har topic mein Conflict, Source,
   Hook, Action set-pieces, characters/weapons aur AI-video difficulty hoti hai.
4. Creator ne **"9. Lord Shiva vs Jalandhara"** chuna.
5. **Tip:** topic samay ke hisaab se chuno, yaani jo festival aane wala hai (jaise Durga Puja par Durga vs Mahishasura).
6. `NEXT` likhne par 20 naye topic milte hain. `DEVELOP 9` likhne par 150 words ka Topic Brief milta hai
   (cast, weapons, locations, source, climax), jo agle step mein kaam aata hai.
7. Chune gaye topic ka poora block copy kar lo.

## 3. Step 2: Script (Prompt 2, Master Prompt)

1. Master Prompt tab copy karo, ChatGPT ki **new chat** mein paste karo.
2. Wo 4 sawal poochega: TOPIC, AUDIO MODE, TOTAL DURATION, LANGUAGE.
   - Creator ke jawab: Topic = copy kiya hua topic block; Audio = **Narration only**; Duration = **5 minutes**;
     Language = **Hindi narration + Hindi dialogue**.
   - ChatGPT kabhi form jaisa UI dikhata hai. Tab "Your topic" box mein topic paste karke Submit Answers dabao.
     Mobile par jawab khud type kar do.
3. Phase 2 output: A. Story Summary, B. Full Script (sirf Hindi narration; yahi voiceover banega),
   C. Script Description (title, source, chapters, moments × 20 sec = runtime), D. Master List
   (characters, props, environments), E. "Is this story OK?"
4. Story pasand nahi aaye to `NEW` likho, ya batao kya badalna hai.
5. **Isi master list se characters banenge.** Scenes banne ke baad kuch aur characters bhi nikal sakte hain;
   aakhir mein ChatGPT unki list de deta hai.

## 4. Step 3: Reference sheets (Prompt 3, CHARACTER, PROP or LOCATION)

1. Prompt 3 copy karo, **new chat** kholo, paste karo, aur aakhri line `NAME TO CREATE:` ke aage naam likho
   (jaise `NAME TO CREATE: SHIVA`).
2. Output mein ek code block milega (ready image prompt) aur 3 Hindi lines (design decisions, AI kya galat kar
   sakta hai, aur kya check karna hai).
3. Image prompt copy karo, ChatGPT ki ek aur new chat mein **Create image** chuno, paste karke enter dabao.
4. Nateeja ek 16:9 image hoti hai jismein 3 panel hain: front full body, back full body aur chest-up portrait.
5. Agle character ke liye prompt-banane wali chat mein wapas jao aur bas naam badlo (`NAME TO CREATE: JALANDHARA`).
   Har character, prop, weapon aur location ke liye yahi karo.
6. Prop/weapon ke liye bhi same tarika hai; character ke naam ki jagah prop ka naam do.

> **Hamare project mein:** ye saare image prompts maine `03_REFERENCE_SHEET_PROMPTS.md` mein bana diye hain.
> Aapko bas har prompt ChatGPT (Create image) mein paste karna hai.

## 5. Step 4: Scene-by-scene breakdown (Phase 3)

1. Script wali chat mein `NEXT` likho.
2. Har scene ka format: `Scene 1 | 00:00–00:20`, Duration, Audio Type, Narration (script se word-for-word),
   **Visual Action** (English mein, camera aur action ka detail), SFX, **Elements in Scene** (master list ke naam).
3. Ek baar mein lagbhag 12 scenes aate hain. `CONTINUE` likhne par baaki aate hain.
4. Aakhir mein total scenes, total runtime (jaise 15 × 20 = 5:00) aur **reference checklist** milti hai.
   Agar koi reference image chhoot gayi ho, to wo yahin se pata chal jaati hai.

## 6. Step 5: Video prompt aur video (Prompt 4, Tab 3)

Original video mein ye hua:
1. Scene 1 poora copy kiya (Scene line se Elements in Scene tak).
2. Ek **alag chat** kholi aur ussi chat mein har scene ek ke baad ek daala. Pehle scene paste kiya, phir uske neeche
   Tab 3 ka prompt paste kiya:
   ```
   Please give me a video prompt for this scene.
   Give me [ ] shots for this scene.
   IMPORTANT: Use narration/voiceover only as visual reference. Exclude it entirely from the shots. Generate visuals only, with no narration audio, subtitles, or captions. output in single code copy-paste
   ```
3. Shots: **20 sec scene → 15 shots**, **30 sec scene → 20 shots**. Scene ki duration chaahe to badha sakte ho
   (creator ne scene 3, 4 aur 5 ko 30 sec kar diya tha).
4. Mile hue prompt ka structure: `SCENE 1 — TITLE`, "Generate exactly 15 cinematic shots…", GLOBAL VISUAL STYLE,
   CHARACTER CONSISTENCY, `SHOT 1 — …` se `SHOT 15 — …` tak, AUDIO AND GENERATION RESTRICTIONS,
   CONTINUITY REQUIREMENTS, FINAL OUTPUT.
5. Scene ke **Elements in Scene** dekh kar usi scene ke characters ki reference sheets upload ki
   (scene 1: SHIVA, JALANDHARA, DEVA ARMY, ASURA ARMY).
6. Images ko serial order mein lagaya, phir `@` type karke image chuni aur aage naam likha:
   `image1 :SHIVA`, `image2 :JALANDHARA`, `image3 :DEVA ARMY`, `image4 :ASURA ARMY`.
   **Isse AI ko pata chalta hai kaunsi image kis character ki hai.**
7. Settings: model Seedance 2.5, ratio 16:9, resolution 1080p, duration 20s (ya 30s), phir Generate.
8. **Jab prompt bahut lamba ho gaya** (scene 3) aur Lumina ne accept nahi kiya, to creator ne ChatGPT se kaha
   "ise thode kam characters mein do", aur chhota prompt mil gaya.
9. Har scene ke liye yahi doharaya.

### Muse.ai mein kya badlega (hamara tareeka)

| Original (Seedance 2.5) | Hamara (Muse.ai) |
|---|---|
| Ek clip 20 ya 30 sec | **Ek clip 10 sec** (Muse ki fixed length, 1280×720, 16:9) |
| 20 sec scene = 1 clip, 15 shots | 20 sec scene = **2 clips**; har clip mein 3–4 shots |
| 30 sec scene = 1 clip, 20 shots | 30 sec scene = **3 clips** |
| Har clip alag se banti thi | **Clip 2 hamesha clip 1 ke LAST FRAME se shuru hogi** (consistency ke liye) |
| `@image1 :SHIVA` tagging | Muse chat mein images upload karke prompt mein likhenge: "Image 1 = SHIVA reference sheet …, Last image = previous clip ka last frame" |

**Muse ke liye Tab 3 prompt ka badla hua version** (scene ke neeche paste karna hai):
```
Please give me a video prompt for this scene for an AI video model that makes only 10-second clips.
This scene is [20] seconds, so split it into [2] clips of exactly 10 seconds each, with [3-4] shots per clip.
Clip 1 starts the scene. Every next clip must start EXACTLY from the last frame of the previous clip (same characters, same position, same lighting, same camera angle) and continue the action smoothly from there.
Write each clip as a separate code block that starts with: "Use the uploaded reference sheets for character design. The LAST uploaded image is the starting frame of this clip." (leave that sentence out for clip 1 of the whole film).
For every clip, list which master-list names appear (so I know which reference sheets to upload).
Keep each clip prompt under 1500 characters.
IMPORTANT: Use narration/voiceover only as visual reference. Exclude it entirely from the shots. Generate visuals only, with no narration audio, subtitles, or captions.
```

**Muse mein ek clip banane ke steps:**
1. Muse chat mein `+` dabao aur upload karo: (a) us clip mein aane wale characters/props/location ki reference
   sheets, serial order mein; (b) clip 2 ke baad se **pichhli clip ka last frame, sabse aakhir mein**.
2. Message likho:
   `Image 1 = SHIVA, Image 2 = JALANDHARA, Image 3 = DEVA ARMY, last image = starting frame. Is prompt se 10 second ki 16:9 cinematic video banao, bina text, bina voice:` aur phir clip ka prompt paste karo.
3. Clip download karo aur uska **last frame** nikalo:
   - PC par: `ffmpeg -sseof -0.1 -i clip_01.mp4 -frames:v 1 -update 1 clip_01_last.png`
   - Phone par: clip ko bilkul aakhri frame par pause karke screenshot lo (UI crop kar dena).
4. Agli clip ke saath ye last frame upload karo. Isi tarah poori film ki clips ek chain mein banti hain.
5. Location badalne par bhi last frame do, aur prompt mein likho "start from this frame, then cut to …".
   Isse rang, roshni aur style ek jaisa rehta hai.
6. Clips ka naam scene aur clip ke number se rakho (`S01_C1.mp4`, `S01_C2.mp4`…) taaki editing mein order na bigde.

## 7. Step 6: Voiceover (ElevenLabs)

1. Script wali chat se **poori Hindi script** (part B) copy karo.
2. elevenlabs.io par Text to Speech kholo aur script paste karo.
3. Voice: **"Shardul K – Hindu Mythology Storyteller"**. Dusre options jo dikhe: Kanika (soft), Rajib
   (documentary), Ayush M (deep mythology narrator).
4. Model: **Eleven v4**.
5. **Auto-tag** par click karo. Isse script mein `[thoughtful]`, `[short pause]`, `[angry]` jaise emotion tags lag jaate hain.
6. Generate karo. 2 version banenge; dono sun kar jo pasand aaye wo download kar lo.
   (5 minute ki script lagbhag 4,100 characters ki thi.)

## 8. Step 7: Background music (Prompt 5)

1. Video-prompt wali chat mein Prompt 5 paste karo. `[ ]` mein character ka naam likho (Shiva ya Jalandhara).
2. Har scene ke hisaab se alag BGM chahiye to likho:
   "Meri story aur script ke according jitne bhi background music chahiye, sabke prompt bana do, aur duration bhi
   batao (yahan se yahan tak)."
   Isse BGM 1 "Epic Opening: Jalandhar ka aatank" (00:00–00:20), BGM 3 "The Conquest of Swarga" wagairah
   milte hain, har ek timestamps aur Style ke saath.
3. **Jaruri:** "Sirf mantra/lyrics (jaise ॐ नमः शिवाय, हर हर महादेव) Devanagari mein, baaki poora prompt English mein."
4. Music banane ke liye:
   - **Google Flow Music:** timestamped prompt paste karo; 2 versions milenge, jo pasand aaye download karo.
   - **Suno** (Advanced/Custom): Lyrics box mein timestamped lyrics, Styles box mein style prompt (1000 characters
     ke andar), phir Create.
5. Video mein bane BGM: Asura's Approach, Rise of the Asura, Jalandhara's Victory, Shiva's Arrival, हर हर महादेव.

## 9. Step 8: Editing (CapCut PC)

1. Saari clips serial order mein (scene aur story ke hisaab se) timeline par lagao.
2. Jahan zaroorat ho, transition lagao.
3. Voiceover track lagao, phir BGM tracks scene ke hisaab se alag-alag layers mein.
4. Voice mein halka deep aur echo: voiceover select karo, Voice changer, Voice filters mein search karo
   ("echo" ya "deep"), apne hisaab se Quantity/Strength set karo (video mein 12/12).
5. Do effect lagane hon to pehle ek effect lagao, phir clip ko **Compound clip** banao, phir dusra effect lagao.
6. Export karo.

## 10. Hamari film ke choices (replicate)

- Topic: **Lord Shiva vs Jalandhara**; Audio: **Narration only**; Duration: **5 min** (16 moments = 5:20);
  Language: **Hindi**.
- Muse par: 16 scenes × 20 sec = **32 clips × 10 sec**, sab last-frame chain mein.
- Script, description aur master list: `02_SCRIPT_Shiva_vs_Jalandhara.md`
- Reference sheet image prompts: `03_REFERENCE_SHEET_PROMPTS.md`
- Aage: sheets ban jaane par Phase 3 (scene breakdown) aur har scene ke 10-second clip prompts, phir Muse par generation.
