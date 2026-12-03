"""All Muse 10-second clip definitions. Builds 05_MUSE_CLIP_PROMPTS.md and per-clip message files."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KIND = {
    "MOUNT KAILASH": "location", "GANGA SAGAR OCEAN": "location", "JALANDHARA PALACE": "location",
    "SWARGA": "location", "DRONA MOUNTAIN": "location", "KAILASH BATTLEFIELD": "location",
    "VRINDA CHAMBER": "location", "TRISHULA": "prop", "SHIVA CHAKRA": "prop", "VAJRA": "prop",
    "JALANDHARA MACE": "prop", "JALANDHARA WAR CHARIOT": "prop", "ASURA BANNER": "prop",
}

# Short look reminders added to every clip where the character appears (keeps Muse consistent).
LOOK = {
    "SHIVA": "SHIVA: ash-blue skin, clean-shaven, matted jata with a silver crescent moon, third eye on the forehead, cobra around the neck, rudraksha, tiger-skin wrap, steel trishula with a damaru",
    "JALANDHARA": "JALANDHARA: deep blue-gray skin, short black beard, tall spiked dark-gold crown with a central sapphire, dark-gold sea-wave armor, crimson cape and dhoti, huge dark-gold mace",
    "VRINDA": "VRINDA: maroon and gold silk saree, neat long braid with jasmine flowers, sindoor, gold temple jewelry, no crown, holding a lit brass diya",
    "VISHNU": "VISHNU: four arms, deep sky-blue skin, tall gold kirita crown, yellow pitambara, flower garland, chakra, conch, gold mace and lotus",
    "INDRA": "INDRA: natural fair golden-wheat HUMAN skin (NOT blue, NOT gray), short brown beard, ornate gold crown with a diamond, white-gold armor with lightning engravings, royal blue sash; ignore the long trident-like weapon in the INDRA sheet: he holds ONLY the short VAJRA exactly as in the VAJRA sheet, a forearm-length golden double-ended thunderbolt held in his fist by its central lotus grip, NEVER a trident or a long staff",
    "BRIHASPATI": "BRIHASPATI: elderly sage, long white beard, white hair in a topknot with rudraksha, saffron-yellow robes, wooden staff, cloth bundle of glowing green herbs",
    "BRAHMA": "BRAHMA: elderly creator god with three visible bearded faces, gold crowns, white and red silk, four arms holding the Vedas, lotus, rosary and kamandalu",
    "INFANT JALANDHARA": "INFANT JALANDHARA: chubby baby boy, sea-green eyes, glowing gold dot on the forehead, wet curly black hair, sea-blue silk cloth, soft blue-gold divine glow",
    "SHUKRACHARYA": "SHUKRACHARYA: elderly sage, left eye milky-white and blind, long gray beard, three ash lines and a red dot on the forehead, white robes with dark-red border and sash, knotted staff",
    "PARVATI": "PARVATI: bright red and gold silk saree, small gold crown, red bindi, gold jewelry, calm powerful gaze",
    "LAKSHMI": "LAKSHMI: four arms, rose-pink and red silk saree, tall gold crown, holding pink lotuses, gold coins falling from one hand",
    "NANDI": "NANDI: strong warrior with small curved bull horns, three ash lines on the forehead, bronze chest plate with a Shiva-linga engraving, bell necklace, white dhoti with saffron sash, spear-trident",
    "DEVA ARMY": "DEVA ARMY: soldiers in white-gold armor with sun emblems, gold helmets with white plumes, round gold sun shields and spears",
    "ASURA ARMY": "ASURA ARMY: huge warriors in dark iron and blood-red armor with spikes, horned helmets, black war paint, spiked maces and black spiked shields",
    "SHIVA GANAS": "SHIVA GANAS: wild ash-gray-skinned warriors with matted dreadlocks, beards, tiger and deer skins, rudraksha and iron tridents (no blue skin, no crescent moon)",
    "APSARA ILLUSION": "APSARA ILLUSION: translucent shimmering dancers in lavender and gold classical dance costume, violet smoke trailing from their hands",
}

STYLE = ("Skin colors: only SHIVA, VISHNU and JALANDHARA have blue skin; every other character has natural human skin. "
         "Style: epic mythological war film, realistic skin, metal, fabric and stone, dramatic cinematic lighting, "
         "smooth camera movement, every character exactly like the reference sheets, cinematic action without gore or blood, no prayer flags, no modern objects.")

# (clip id, scene, uploads, shots)
CLIPS = [
    ("S01_C1", 1, ["SHIVA", "JALANDHARA", "KAILASH BATTLEFIELD"], [
        "Wide aerial shot of KAILASH BATTLEFIELD under a dark storm, the snow pyramid peak of Mount Kailash behind, lightning flashing, dust and smoke drifting over a rocky valley with broken spears and torn red banners.",
        "Low-angle tracking shot: JALANDHARA strides forward through the smoke with his huge dark-gold mace on his right shoulder and roars toward the camera.",
        "Lightning flash reveals SHIVA standing calm on a rock across the valley holding his trishula; slow push-in on his calm face as wind blows his hair."]),
    ("S01_C2", 1, ["SHIVA", "JALANDHARA"], [
        "Continue the close-up of SHIVA in the rain: he slowly opens his eyes and the third eye on his forehead glows brighter ember-orange.",
        "Wide shot: JALANDHARA charges from the left with his mace raised high, cape flying; SHIVA steps forward from the right and lifts his trishula to meet him.",
        "Slow-motion medium shot: mace and trishula clash in the center, a massive shockwave of blue and gold light bursts outward, rain blows back, and the light grows until it fills the whole frame with white."]),
    ("S02_C1", 2, ["INDRA", "VAJRA", "BRIHASPATI", "MOUNT KAILASH"], [
        "The white light fades into a calm golden sunrise over MOUNT KAILASH, clouds below the peak.",
        "Wide shot: INDRA and BRIHASPATI walk up a narrow snowy rocky path toward the peak, Indra proud and impatient in front.",
        "Ahead, a mysterious ascetic in an ash-gray shawl stands still in the middle of the path with his back to them, long matted hair moving in the wind; Indra stops, frowns and points at him arrogantly."]),
    ("S02_C2", 2, ["INDRA", "VAJRA", "BRIHASPATI", "SHIVA"], [
        "Medium shot: INDRA angrily raises the golden VAJRA above his head with his right hand, blue lightning crackling between its prongs.",
        "BRIHASPATI reaches out in alarm, eyes wide.",
        "Close-up: the ascetic slowly turns his head; it is SHIVA, calm, and the third eye on his forehead begins to glow red-hot."]),
    ("S03_C1", 3, ["SHIVA", "INDRA", "VAJRA", "BRIHASPATI"], [
        "Extreme close-up: SHIVA's third eye opens and blazing fire erupts from it.",
        "A roaring torrent of fire rushes toward INDRA; his raised arm freezes in fear and the VAJRA drops from his hand into the snow.",
        "BRIHASPATI falls to his knees in the snow, palms joined, bowing his head and begging for forgiveness."]),
    ("S03_C2", 3, ["SHIVA", "GANGA SAGAR OCEAN"], [
        "SHIVA's face softens with compassion; he gathers the blazing fire into a swirling fireball in his right palm.",
        "He turns and hurls the fireball far into the sky; it streaks over the clouds like a comet.",
        "Wide shot of GANGA SAGAR OCEAN, where golden river water meets the deep blue sea under storm clouds: the fireball plunges into the waves and a huge column of steam and golden light erupts."]),
    ("S04_C1", 4, ["INFANT JALANDHARA", "GANGA SAGAR OCEAN"], [
        "The golden glow sinks beneath the waves of GANGA SAGAR OCEAN; underwater, the light swirls and takes the shape of a child.",
        "A rolling wave rises and gently carries INFANT JALANDHARA to the surface, sitting in a cradle of white foam, glowing softly.",
        "Close-up: the baby cries loudly with tiny clenched fists; the storm calms and a ray of sunlight falls on him."]),
    ("S04_C2", 4, ["BRAHMA", "INFANT JALANDHARA", "GANGA SAGAR OCEAN"], [
        "BRAHMA descends from golden clouds and kneels on the calm water, lifting INFANT JALANDHARA in his arms.",
        "The baby grabs Brahma's long white beard with both hands and pulls hard.",
        "Close-up: tears roll from Brahma's eyes, he smiles kindly, and a tear falls onto the baby's glowing forehead."]),
    ("S05_C1", 5, ["BRAHMA", "INFANT JALANDHARA", "JALANDHARA"], [
        "BRAHMA raises his right hand in blessing over INFANT JALANDHARA; golden light flows from his palm into the baby.",
        "Extreme close-up: the baby's sea-green eyes glow brightly.",
        "Match cut: the glowing eyes become the eyes of adult JALANDHARA opening, then the camera pulls back to reveal his proud face and crown."]),
    ("S05_C2", 5, ["JALANDHARA", "VRINDA", "JALANDHARA PALACE"], [
        "JALANDHARA sits on the golden throne in the fire-lit throne hall of JALANDHARA PALACE while asura generals bow before him.",
        "VRINDA walks to his side holding her lit brass diya and gently places her hand on his shoulder.",
        "A faint translucent golden shield-dome shimmers around Jalandhara for a moment and then fades to invisible; Vrinda smiles softly."]),
    ("S06_C1", 6, ["SHUKRACHARYA", "JALANDHARA", "JALANDHARA PALACE"], [
        "SHUKRACHARYA walks up to the throne of JALANDHARA in the fire-lit throne hall and waves his hand over a bronze fire brazier.",
        "In the flames a vision appears: gods churning a glowing ocean with a mountain and a great serpent, and jewels and treasures rising from the sea being carried away by the gods.",
        "Close-up: Jalandhara watches the vision, his jaw clenching and his eyes burning with anger."]),
    ("S06_C2", 6, ["JALANDHARA", "ASURA ARMY", "ASURA BANNER", "JALANDHARA PALACE"], [
        "JALANDHARA rises from the throne and crushes the armrest in his fist; low-angle side shot as he roars a command, mouth open.",
        "Cut to the palace courtyard at dusk: thousands of ASURA ARMY soldiers raise maces and spears and roar.",
        "Red ASURA BANNERs rise over the army and black-and-gold war chariots roll out of the palace gates."]),
    ("S07_C1", 7, ["ASURA ARMY", "ASURA BANNER", "DEVA ARMY", "SWARGA"], [
        "Aerial shot: the dark ASURA ARMY with red ASURA BANNERs storms through the clouds toward the white and gold city of SWARGA.",
        "The sky fills with thousands of arrows raining down on the city.",
        "At the great gate, asura maces smash against the golden sun shields of the DEVA ARMY, sparks flying."]),
    ("S07_C2", 7, ["INDRA", "VAJRA", "DEVA ARMY", "ASURA ARMY"], [
        "Black-and-gold asura war chariots with crimson drapes thunder across the white marble courtyard, wheels shaking the ground.",
        "On the palace steps INDRA raises the golden VAJRA; a bolt of lightning strikes the asura front line and throws warriors back.",
        "The DEVA ARMY with sun shields and spears charges past Indra into battle; wide shot of the clash."]),
    ("S08_C1", 8, ["SHUKRACHARYA", "ASURA ARMY", "SWARGA"], [
        "On the smoky battlefield of SWARGA, fallen asura warriors lie still among broken weapons.",
        "SHUKRACHARYA raises his left palm, which glows with golden Sanjivani light; the light washes over the fallen warriors.",
        "The asuras gasp, open their eyes and rise again, grabbing their maces and roaring."]),
    ("S08_C2", 8, ["BRIHASPATI", "DEVA ARMY", "DRONA MOUNTAIN"], [
        "On the other side of the battlefield, BRIHASPATI kneels beside wounded Deva soldiers.",
        "He presses glowing green herbs from his cloth bundle onto them; soft green light spreads and the soldiers stand up strong again.",
        "Wide shot: far away on the horizon, the green DRONA MOUNTAIN glows with healing herbs."]),
    ("S09_C1", 9, ["JALANDHARA", "ASURA ARMY", "DRONA MOUNTAIN"], [
        "Side profile: JALANDHARA, standing on his war chariot, points his mace toward DRONA MOUNTAIN and roars an order.",
        "Dozens of giant asura warriors grab the base of the glowing green mountain; the ground cracks and rocks fall.",
        "The entire mountain is torn from the earth and lifted into the sky, waterfalls pouring off its sides."]),
    ("S09_C2", 9, ["JALANDHARA", "DEVA ARMY", "ASURA BANNER", "SWARGA"], [
        "The asuras hurl the mountain; it flies over the clouds and crashes into a dark ocean with a gigantic splash, sinking as its green glow fades.",
        "In SWARGA, exhausted Deva soldiers drop their shields and kneel in defeat.",
        "JALANDHARA walks up the white marble steps of the palace while red ASURA BANNERs are raised over the golden domes."]),
    ("S10_C1", 10, ["VISHNU", "JALANDHARA"], [
        "On a battlefield of clouds above a stormy cosmic ocean, four-armed VISHNU and JALANDHARA face each other.",
        "Fast fight: Vishnu blocks Jalandhara's mace with his gold mace, sparks flying; Jalandhara pushes back without yielding.",
        "Vishnu spins the golden Sudarshana chakra on his finger, ready to strike; Jalandhara raises his mace again."]),
    ("S10_C2", 10, ["LAKSHMI", "VISHNU", "JALANDHARA"], [
        "LAKSHMI appears in a burst of soft pink light between them.",
        "Over-the-shoulder shot from behind Lakshmi as she raises her hand toward Vishnu with a pleading look.",
        "Vishnu stops; the spinning chakra slows and he lowers it; Jalandhara steps back proudly and laughs."]),
    ("S11_C1", 11, ["JALANDHARA", "ASURA ARMY", "JALANDHARA PALACE"], [
        "JALANDHARA lounges arrogantly on his golden throne in JALANDHARA PALACE, laughing, his crown gleaming in the firelight.",
        "He hands a rolled scroll to a kneeling asura envoy in ASURA ARMY armor with a dark-red cloak.",
        "The envoy bows and rushes out of the hall toward the snowy mountains."]),
    ("S11_C2", 11, ["SHIVA", "NANDI", "ASURA ARMY", "MOUNT KAILASH"], [
        "On the snowy meditation ledge of MOUNT KAILASH, SHIVA sits in meditation on the tiger skin while NANDI stands guard.",
        "The asura envoy in a dark-red cloak arrives, unrolls the scroll and shouts arrogantly, seen from behind and the side.",
        "NANDI grips his spear in anger; SHIVA slowly opens his eyes and dark storm clouds gather over Kailash."]),
    ("S12_C1", 12, ["NANDI", "SHIVA GANAS", "MOUNT KAILASH"], [
        "Huge war drums and conch shells sound on the slopes of MOUNT KAILASH.",
        "NANDI raises his spear-trident high and roars a battle cry, his bell swinging.",
        "Thousands of SHIVA GANAS pour down the snowy mountain like an avalanche, tridents raised."]),
    ("S12_C2", 12, ["SHIVA GANAS", "ASURA ARMY", "NANDI", "KAILASH BATTLEFIELD"], [
        "The Shiva Ganas crash into the ASURA ARMY in the rocky valley of KAILASH BATTLEFIELD.",
        "Tridents flash against spiked maces and shields, dust explodes, lightning cracks overhead; NANDI fights at the front.",
        "Wide crane shot rising over the chaotic battle with the snow pyramid of Mount Kailash behind."]),
    ("S13_C1", 13, ["APSARA ILLUSION", "SHIVA", "JALANDHARA", "KAILASH BATTLEFIELD"], [
        "Violet mist rises over the battlefield and translucent APSARA ILLUSION dancers appear, dancing gracefully between the warriors.",
        "SHIVA watches the dancers, his attention drawn away from the fight.",
        "Behind the illusion JALANDHARA smiles slyly and his body shimmers, transforming into a figure with ash-blue skin and matted hair that resembles Shiva, but his eyes still glow sea-green."]),
    ("S13_C2", 13, ["PARVATI", "MOUNT KAILASH"], [
        "On the meditation ledge of MOUNT KAILASH, PARVATI turns as a false Shiva walks toward her through the snow, seen from behind.",
        "Close-up: Parvati notices his sea-green glowing eyes, steps back with a stern face and raises her hand, speaking firmly.",
        "Parvati dissolves into a column of golden light and vanishes, leaving the impostor alone in the falling snow."]),
    ("S14_C1", 14, ["VRINDA", "JALANDHARA", "VISHNU", "VRINDA CHAMBER"], [
        "Night in VRINDA CHAMBER: VRINDA prays before the tulsi altar holding her lit diya, moonlight and sea through the window.",
        "A figure that looks exactly like JALANDHARA enters; Vrinda rises joyfully and greets him with folded hands.",
        "Close-up of a polished brass plate: for a moment the reflection shows four-armed blue VISHNU instead of Jalandhara."]),
    ("S14_C2", 14, ["VRINDA", "VISHNU", "JALANDHARA", "VRINDA CHAMBER"], [
        "Vrinda realizes the truth: the flame of her diya goes out; she steps back with tears, points at the figure and speaks a curse, side profile.",
        "The figure turns back into VISHNU, who lowers his head in silence; Vrinda's form dissolves into golden light and sacred flames at the tulsi altar.",
        "Cut to the battlefield: the translucent golden shield-dome around JALANDHARA cracks and shatters like glass, and he looks up in shock."]),
    ("S15_C1", 15, ["SHIVA", "JALANDHARA", "KAILASH BATTLEFIELD"], [
        "The battlefield falls silent; SHIVA and JALANDHARA face each other across the rocky valley, wind blowing dust between them.",
        "Low-angle shot: Jalandhara points his mace at Shiva and shouts a challenge.",
        "Close-up: Shiva answers calmly, completely unafraid, his hair moving in the wind."]),
    ("S15_C2", 15, ["SHIVA", "JALANDHARA", "TRISHULA"], [
        "JALANDHARA unleashes a storm of weapons: flaming arrows, spears and blasts of dark energy fly toward Shiva.",
        "SHIVA stands unmoving and spins his TRISHULA; every weapon shatters against a glowing blue aura around him.",
        "Jalandhara hurls his mace with all his strength; it bounces off the aura and falls to the ground."]),
    ("S16_C1", 16, ["SHIVA", "SHIVA CHAKRA", "KAILASH BATTLEFIELD"], [
        "SHIVA steps to the edge of the mountain lake in KAILASH BATTLEFIELD and draws a line on the water with the big toe of his right foot.",
        "The line glows white-gold and the water begins to spiral.",
        "The blazing SHIVA CHAKRA rises out of the water, spinning, water spraying from its serrated rim."]),
    ("S16_C2", 16, ["SHIVA", "SHIVA CHAKRA", "JALANDHARA"], [
        "SHIVA raises his right hand; the SHIVA CHAKRA spins above his finger, then he hurls it.",
        "The chakra streaks across the valley leaving a trail of light and water spray; JALANDHARA raises his arms to defend himself.",
        "The chakra strikes Jalandhara in a blinding flash of white light that fills the screen, with no gore."]),
    ("S16_C3", 16, ["SHIVA", "MOUNT KAILASH", "DEVA ARMY", "SHIVA GANAS"], [
        "As the light fades, a glowing blue radiance rises from where Jalandhara stood and flows through the air into SHIVA's chest; Shiva closes his eyes peacefully.",
        "The storm clouds part and golden sunlight falls on MOUNT KAILASH; Deva soldiers and SHIVA GANAS raise their weapons in joy.",
        "Final wide shot: Shiva stands alone on the lake shore at sunrise, his trishula in hand, the snow peak glowing behind him."]),
]


GLOBAL_STYLE = ("Epic live-action Hindu mythology, photorealistic divine characters, intricate traditional Indian costumes and "
    "ornaments, realistic skin textures, supernatural fire and energy simulations, physically accurate water, smoke and dust, "
    "volumetric lighting, atmospheric mist, cinematic depth of field, dramatic lighting, premium film color grading, highly "
    "detailed 4K visuals, smooth cinematic camera movement. Skin colors: only SHIVA, VISHNU and JALANDHARA have blue skin; "
    "every other character has natural human skin. No gore or blood, no prayer flags, no modern objects. Maintain consistent "
    "character designs, environments, and visual continuity throughout all shots.")

RESTRICT = ("Generate visuals only. Do not generate narration, voiceover, spoken dialogue, chanting, lyrics, subtitles, captions, "
    "written words, or title cards. Do not attempt to reproduce any narration visually as text. The shots must communicate the "
    "scene entirely through cinematic imagery, character actions, environmental movement, lighting, and visual storytelling. "
    "Characters may move their lips when shouting or speaking, but no audible words. No additional characters with "
    "identifiable designs unless required by the described army formations. Never show the three-panel reference sheet layout.")


def message(clip_id, uploads, shots, has_last, scene=None, part=None, nparts=None):
    from shots_v2 import SCENE_TITLES, SHOTS
    shots = SHOTS[clip_id]
    title = SCENE_TITLES[scene]
    L = [f"SCENE {scene} \u2014 {title} (CLIP {part} OF {nparts})",
         f"TOTAL SHOTS: {len(shots)}",
         "DURATION: 10 seconds (about 1.4 seconds per shot)",
         "FORMAT: Cinematic 16:9, photorealistic Indian mythology, premium Hollywood-level VFX.", "",
         f"Generate exactly {len(shots)} cinematic shots in one continuous 10-second video, in the order given below.", ""]
    for i, n in enumerate(uploads, 1):
        L.append(f"image{i} : {n}" + ("" if KIND.get(n, "character") == "character" else f" ({KIND[n]})"))
    if has_last:
        k = len(uploads) + 1
        L.append(f"image{k} : LAST FRAME OF THE PREVIOUS CLIP (SHOT 1 must start exactly from this frame)")
    L += ["", "GLOBAL VISUAL STYLE:", GLOBAL_STYLE, "", "CHARACTER CONSISTENCY:"]
    looks = [LOOK[n] for n in uploads if n in LOOK]
    for i, n in enumerate(uploads, 1):
        if n in LOOK:
            L.append(f"{LOOK[n]}. Match image{i} exactly in every shot.")
        else:
            L.append(f"{n}: match image{i} exactly ({KIND.get(n, 'character')} design).")
    L.append("")
    for i, (t, p) in enumerate(shots, 1):
        L += [f"SHOT {i} \u2014 {t}", p, ""]
    L += ["AUDIO AND GENERATION RESTRICTIONS:", RESTRICT, "", "CONTINUITY REQUIREMENTS:"]
    cont = ["Keep every character's face, skin color, costume, ornaments and weapons identical to the reference images in all shots."]
    if has_last:
        cont.insert(0, f"SHOT 1 begins exactly from image{len(uploads)+1} with the same framing, lighting and color grade, then continues smoothly.")
    cont.append(f"The final shot must end on a clean, stable frame so the next clip can start from it.")
    L += cont + ["", "FINAL OUTPUT:",
                 f"One 10-second cinematic 16:9 video containing all {len(shots)} shots in order, visuals only, no text on screen."]
    return "\n".join(L)


def main():
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    md = ["# Muse.ai Clip Prompts: Lord Shiva vs Jalandhara", "",
          "33 clips × 10 sec = 5:30. Har prompt video ke Prompt 4 (Tab 3) ke output format mein hai: 20 sec = 15 shots, isliye 10 sec = 7 shots. Har clip ke liye: (1) list ki reference sheets usi order mein upload karo, "
          "(2) S01_C1 ko chhod kar har clip ke saath **pichhli clip ka last frame sabse aakhir mein** upload karo, "
          "(3) neeche wala poora message paste karke bhejo, (4) clip download karke naam `Sxx_Cy.mp4` rakho.", "",
          "Last frame nikalna: `ffmpeg -sseof -0.2 -i S01_C1.mp4 -frames:v 1 -update 1 S01_C1_last.png` "
          "(phone par: clip ke bilkul aakhri frame par pause karke screenshot).", ""]
    prev = None
    manifest = []
    for cid, scene, uploads, shots in CLIPS:
        has_last = prev is not None
        part = sum(1 for c in CLIPS[:CLIPS.index((cid, scene, uploads, shots))+1] if c[1] == scene)
        nparts = sum(1 for c in CLIPS if c[1] == scene)
        msg = message(cid, uploads, shots, has_last, scene, part, nparts)
        files = list(uploads) + ([f"{prev}_last.png"] if has_last else [])
        manifest.append({"id": cid, "scene": scene, "files": files})
        md += [f"## {cid} (Scene {scene})", "",
               "**Upload:** " + ", ".join(f"`{f}`" if f.endswith('.png') and f.startswith('S') else f"`{f}.png`" for f in files), "",
               "```", msg, "```", ""]
        if out_dir:
            out_dir.mkdir(parents=True, exist_ok=True)
            (out_dir / f"{cid}.txt").write_text(msg)
        prev = cid
    (ROOT / "05_MUSE_CLIP_PROMPTS.md").write_text("\n".join(md) + "\n")
    if out_dir:
        (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=1))
    print(len(CLIPS))


if __name__ == "__main__":
    main()
