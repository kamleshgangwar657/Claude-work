"""Muse 10-second clip prompts (Prompt 4 format) for the Hanuman video.
Shots come from tools/shots.txt, scene titles + elements from tools/scene_plan.py.
Usage: python3 tools/clips.py [msgs_out_dir]"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from scene_plan import S  # noqa: E402

KIND = {
    "DWARKA CITY": "location", "DWARKA RAJSABHA": "location", "DWARKA GATE": "location",
    "GANDHAMADAN PARVAT": "location", "SATYABHAMA CHAMBER": "location", "NANDAN VAN": "location",
    "SWARGA": "location", "MOUNT KAILASH": "location", "SUDARSHAN CHAKRA": "prop", "VAJRA": "prop",
}

LOOK = {
    "KRISHNA": "KRISHNA: soft sky-blue skin, gold crown with ONE upright peacock feather in front, yellow silk pitambar, long vaijayanti flower garland, golden-banded flute at the waist, gentle smile",
    "HANUMAN": "HANUMAN: true vanara face with forward muzzle and golden-brown fur, red-orange sindoor tilak, modest gold crown, saffron dhoti and uttariya, rudraksha necklace, long tail, gold gada with red cloth grip. HANUMAN has NO wings and NO beak",
    "GARUDA": "GARUDA: muscular body covered in golden-brown feathered skin on arms, chest and legs (NEVER blue skin, even when standing next to KRISHNA), eagle head, hooked golden-yellow beak, huge golden wings from the back, sculpted gold feather armor, crimson-gold dhoti, ruby gold crown, eagle talon feet. GARUDA ALWAYS keeps his EAGLE HEAD with hooked beak and his golden-brown feathered arms in every shot; he never turns into a human, never gets a human face, and never looks like KRISHNA or HANUMAN; GARUDA has NO monkey face and NO tail",
    "SATYABHAMA": "SATYABHAMA: natural wheat-toned human skin, deep red Banarasi silk saree with heavy gold zari, VERY heavy diamond-gold-pearl jewelry, large gold nath, maang tikka, braid with golden flowers",
    "RUKMINI": "RUKMINI: natural wheat-toned human skin, simple cream silk saree with thin gold border, minimal jewelry (one thin necklace, small earrings), jasmine in a simple braid, serene smile",
    "SUDARSHAN DVARPAL": "SUDARSHAN DVARPAL: radiant young warrior, warm golden human skin, fiery orange glowing eyes, gold armor with chakra engravings, sun-crest helmet-crown, orange-red dhoti, tall gold spear, a spinning ring of fire behind his head",
    "RAMA": "RAMA: soft sky-blue skin, gold crown with a sun emblem and NO peacock feather, saffron-yellow silk dhoti and uttariya, tall golden bow in the left hand, quiver of arrows on the back",
    "SUDARSHAN CHAKRA": "SUDARSHAN CHAKRA: golden discus with many fine spokes, serrated sun-ray teeth on the rim, lotus engraving and red gems, ringed with orange-gold fire",
    "VISHNU": "VISHNU: four arms, deep sky-blue skin, tall gold kirita crown, yellow pitambara, flower garland",
    "SHIVA": "SHIVA: ash-blue skin, clean-shaven, matted jata with a silver crescent moon, third eye on the forehead, cobra around the neck, rudraksha, tiger-skin wrap",
    "INDRA": "INDRA: natural fair golden-wheat HUMAN skin (NOT blue), short brown beard, ornate gold crown with a diamond, white-gold armor with lightning engravings, royal blue sash; holds ONLY the short golden VAJRA, never a trident",
    "DEVA ARMY": "DEVA ARMY: soldiers in white-gold armor with sun emblems, gold helmets with white plumes, round gold sun shields and spears",
    "ASURA ARMY": "ASURA ARMY: huge warriors in dark iron and blood-red spiked armor, horned helmets, black war paint, spiked maces and shields",
}

GLOBAL_STYLE = ("Epic live-action Hindu mythology, photorealistic divine characters, intricate traditional Indian costumes and "
    "ornaments, realistic skin textures, supernatural fire and light simulations, physically accurate water, smoke and dust, "
    "volumetric lighting, atmospheric mist, cinematic depth of field, dramatic lighting, premium film color grading, highly "
    "detailed 4K visuals, smooth cinematic camera movement. Skin colors: only KRISHNA, RAMA, VISHNU and SHIVA have blue skin; "
    "every other character has natural human skin; HANUMAN has golden-brown vanara fur and GARUDA has golden feathers. "
    "No gore or blood, no prayer flags, no modern objects. Maintain consistent character designs, environments, and visual "
    "continuity throughout all shots.")

RESTRICT = ("Generate visuals only. Do not generate narration, voiceover, spoken dialogue, chanting, lyrics, subtitles, captions, "
    "written words, or title cards. Do not attempt to reproduce any narration visually as text. The shots must communicate the "
    "scene entirely through cinematic imagery, character actions, environmental movement, lighting, and visual storytelling. "
    "Characters may move their lips when speaking, but no audible words. No additional characters with identifiable designs "
    "unless described. Never show the three-panel reference sheet layout.")

MAX_UPLOADS = 4


def load_shots():
    t = (ROOT / "tools" / "shots.txt").read_text()
    out = {}
    for block in re.split(r"^## ", t, flags=re.M)[1:]:
        lines = block.strip().split("\n")
        out[lines[0].strip()] = [tuple(x.strip() for x in l.split("|", 1)) for l in lines[1:] if "|" in l]
    return out


ALIAS = {
    "SUDARSHAN CHAKRA": ["SUDARSHAN CHAKRA", "chakra"], "SUDARSHAN DVARPAL": ["SUDARSHAN DVARPAL", "guard"],
    "HANUMAN": ["HANUMAN", "Hanuman"], "KRISHNA": ["KRISHNA", "Krishna"], "GARUDA": ["GARUDA", "Garuda"],
    "SATYABHAMA": ["SATYABHAMA", "Satyabhama"], "RUKMINI": ["RUKMINI", "Rukmini"], "RAMA": ["RAMA"],
    "VISHNU": ["VISHNU", "Vishnu"], "SHIVA": ["SHIVA", "Shiva"], "INDRA": ["INDRA", "Indra"],
}


def mentioned(e, text):
    return any(a in text for a in ALIAS.get(e, [e]))


def uploads_for(cid, shots):
    """Characters/props of the scene that this clip mentions (scene order), then the scene location; max 4."""
    els = [e for e in S[cid[:3]][2] if not e.startswith("*")]
    vis = S[cid[:3]][3][int(cid[-1]) - 1]
    text = " ".join(p for _, p in shots) + " " + vis
    chars = [e for e in els if KIND.get(e) != "location" and mentioned(e, text)]
    if "SUDARSHAN DVARPAL" in chars and "SUDARSHAN CHAKRA" in chars and "true form" not in text and "TRUE FORM" not in text:
        chars.remove("SUDARSHAN CHAKRA")
    locs = [e for e in els if KIND.get(e) == "location" and mentioned(e, text)] or [e for e in els if KIND.get(e) == "location"][:1]
    return (chars + locs[:1])[:MAX_UPLOADS] if chars else locs[:MAX_UPLOADS]


def enrich(p):
    if len(p.split()) < 7:
        p = p.rstrip(".") + ", keeping exactly the same characters, setting, lighting and mood as the scene context."
    return p


def message(cid, uploads, shots, has_last):
    scene = int(cid[1:3]); part = int(cid[-1])
    title = S[cid[:3]][0]
    L = [f"SCENE {scene} — {title} (CLIP {part} OF 2)",
         f"TOTAL SHOTS: {len(shots)}",
         "DURATION: 10 seconds (about 1.4 seconds per shot)",
         "FORMAT: Cinematic 16:9, photorealistic Indian mythology, premium Hollywood-level VFX.", "",
         f"Generate exactly {len(shots)} cinematic shots in one continuous 10-second video, in the order given below.", ""]
    for i, n in enumerate(uploads, 1):
        L.append(f"image{i} : {n}" + ("" if KIND.get(n, "character") == "character" else f" ({KIND[n]})"))
    if has_last:
        L.append(f"image{len(uploads)+1} : LAST FRAME OF THE PREVIOUS CLIP (SHOT 1 must start exactly from this frame)")
    L += ["", "GLOBAL VISUAL STYLE:", GLOBAL_STYLE, "", "CHARACTER CONSISTENCY:"]
    for i, n in enumerate(uploads, 1):
        L.append(f"{LOOK[n]}. Match image{i} exactly in every shot." if n in LOOK
                 else f"{n}: match image{i} exactly ({KIND.get(n, 'character')} design).")
    L += ["", "SCENE CONTEXT (what this 10-second clip must show):", S[cid[:3]][3][part - 1],
          f"Mood and sound feel: {S[cid[:3]][1]}.", ""]
    for i, (t, p) in enumerate(shots, 1):
        L += [f"SHOT {i} — {t}", enrich(p), ""]
    L += ["AUDIO AND GENERATION RESTRICTIONS:", RESTRICT, "", "CONTINUITY REQUIREMENTS:"]
    if has_last:
        L.append(f"SHOT 1 begins exactly from image{len(uploads)+1} with the same framing, lighting and color grade, then continues smoothly.")
    L += ["Keep every character's face, skin color, costume, ornaments and weapons identical to the reference images in all shots.",
          *(["HANUMAN and GARUDA are two completely separate beings and must never blend: HANUMAN = monkey face, tail, no wings; GARUDA = eagle head with beak, wings, no tail."] if "HANUMAN" in uploads and "GARUDA" in uploads else []),
          "The final shot must end on a clean, stable frame so the next clip can start from it.", "", "FINAL OUTPUT:",
          f"One 10-second cinematic 16:9 video containing all {len(shots)} shots in order, visuals only, no text on screen."]
    return "\n".join(L)


def main():
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    SH = load_shots()
    ids = sorted(SH)
    md = ["# Muse.ai Clip Prompts: Hanuman aur teen ghamand", "",
          f"{len(ids)} clips × 10 sec. Har prompt Prompt 4 format mein hai (10 sec = 7 shots).",
          "Har clip ke liye ye karo:",
          "1. **Upload** mein di gayi sheets usi order mein upload karo.",
          "2. S01_C1 ko chhod kar, har clip ke saath pichhli clip ka last frame sabse aakhir mein upload karo.",
          "3. Neeche wala message paste karke bhejo.", ""]
    manifest = []
    prev = None
    for cid in ids:
        # a new chapter/scene still chains to the previous clip (continuous film), like the reference video
        has_last = prev is not None
        up = uploads_for(cid, SH[cid])
        msg = message(cid, up, SH[cid], has_last)
        files = up + ([f"{prev}_last.png"] if has_last else [])
        manifest.append({"id": cid, "scene": int(cid[1:3]), "files": files})
        md += [f"## {cid}", "", "**Upload:** " + ", ".join(f"`{f}`" if f.endswith(".png") else f"`{f}.png`" for f in files),
               "", "```", msg, "```", ""]
        if out_dir:
            out_dir.mkdir(parents=True, exist_ok=True)
            (out_dir / f"{cid}.txt").write_text(msg)
        prev = cid
    (ROOT / "05_MUSE_CLIP_PROMPTS.md").write_text("\n".join(md) + "\n")
    if out_dir:
        (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=1))
    print(len(ids), "clips")


if __name__ == "__main__":
    main()
