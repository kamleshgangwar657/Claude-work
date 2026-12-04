#!/usr/bin/env python3
"""Generate 03_REFERENCE_SHEET_PROMPTS.md (Prompt 3 template, same as muse-video)."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

C_TAIL = """LEFT PANEL: full-body front view, neutral standing pose, head to feet visible, weapon visible if any, costume, armor, jewelry and proportions clearly shown. CENTER PANEL: full-body back view of the exact same character with identical proportions, costume, hairstyle, armor, jewelry and weapon; back construction clearly shown. RIGHT PANEL: detailed chest-up front portrait of the exact same character; face, eyes, hairstyle, headpiece, earrings, upper costume and skin texture clearly shown.
CHARACTER CONSISTENCY: all three panels depict the exact same character: identical facial structure, hairstyle, skin tone, body proportions, costume, armor, jewelry and weapon; no redesign between panels.
VISUAL STYLE: epic cinematic live-action with high-end film VFX polish, realistic skin, fabric, metal and stone, heightened dramatic lighting; no 3D render, no game engine, no game-cutscene aesthetic, no cartoon, no anime.
PRESENTATION: professional studio character reference sheet, neutral dark charcoal-gray background, subtle studio floor, clean controlled cinematic lighting, soft contact shadows, subtle rim lighting, clean separation between panels, consistent camera perspective, no environmental scenery. It must look like a real production-ready asset reference, not a fantasy illustration, grounded in Indian mythology and traditional Indian visual language.
NEGATIVE: no modern clothing, no modern accessories, no Western medieval armor, no generic Western fantasy design, no cartoon, no anime, no 2D illustration, no painterly style, no concept-art brush strokes, no extra limbs, no duplicate characters, no different designs between panels, no distorted anatomy, no text, no watermark, no background characters."""

P_TAIL = """LEFT PANEL: full main view of the object, entire silhouette visible. CENTER PANEL: full side or back view of the exact same object with identical proportions, materials and engravings. RIGHT PANEL: extreme close-up of the most detailed part of the exact same object.
CONSISTENCY: all three panels depict the exact same object: identical shape, size, materials, colors, engravings and wear; no redesign between panels.
VISUAL STYLE: epic cinematic live-action with high-end film VFX polish, realistic metal, wood, stone and fabric, heightened dramatic lighting; no 3D render, no game engine, no game-cutscene aesthetic, no cartoon, no anime.
PRESENTATION: professional studio prop reference sheet, neutral dark charcoal-gray background, subtle studio floor, clean controlled cinematic lighting, soft contact shadows, subtle rim lighting, clean separation between panels, consistent camera perspective, no environmental scenery. It must look like a real production-ready asset reference, not a fantasy illustration, grounded in Indian mythology and traditional Indian visual language.
NEGATIVE: no modern elements, no Western medieval design, no generic Western fantasy design, no cartoon, no anime, no 2D illustration, no painterly style, no concept-art brush strokes, no duplicate objects, no different designs between panels, no distorted shapes, no text, no watermark, no hands, no characters."""

L_TAIL = """LEFT PANEL: wide establishing view of the location. CENTER PANEL: medium view of the exact same location from a different angle. RIGHT PANEL: close-up detail of a defining surface or element of the exact same location.
CONSISTENCY: all three panels show the exact same location with identical architecture or terrain, materials, weather, time of day and color palette; no redesign between panels.
VISUAL STYLE: epic cinematic live-action cinematography with high-end film VFX polish, realistic stone, water, rock, foliage and atmosphere, heightened dramatic lighting; no 3D render, no game engine, no game-cutscene aesthetic, no cartoon, no anime.
PRESENTATION: professional production location reference sheet, three panels side-by-side in a single 16:9 image, clean thin dark separation between panels, consistent color grading across panels, grounded in Indian mythology and traditional Indian architecture and landscape.
NEGATIVE: no characters, no people, no creatures, no animals, no text, no watermark, no modern buildings or objects, no Western medieval or generic fantasy architecture, no cartoon, no anime, no 2D illustration, no painterly style, no concept-art brush strokes."""

CHARS = [
 ("KRISHNA", "Shri Krishna as Dwarkadhish, the divine king of Dwarka",
  "KRISHNA, Dwarkadhish, a divine king of ageless youthful appearance about 28 years old, soft luminous sky-blue skin, an enchanting gentle smile, calm knowing eyes full of love and mischief, the presence of a royal yet playful god",
  "tall graceful build, about 7.5 head-heights, slim athletic body, relaxed royal posture with weight on one leg",
  "large lotus-shaped dark eyes with long lashes, soft arched brows, a straight elegant nose, a soft smiling mouth, a white-and-gold U-shaped Vaishnava tilak with a red center line on the forehead, clean-shaven, smooth radiant skin",
  "long soft curly black hair falling to the shoulders, under the crown",
  "bright yellow silk pitambar dhoti with a gold border, a yellow silk uttariya draped over the left shoulder, a long fresh vaijayanti garland of white, red and yellow flowers falling to the knees",
  "none",
  "a tall ornate gold crown with rubies and emeralds and a single large peacock feather fixed upright in front, gold makara-shaped earrings, layered gold necklaces with the red Kaustubha gem on the chest, gold armlets, gold bangles, a gold waist belt, gold anklets",
  "a slim polished bamboo flute with gold bands tucked in the waist belt on the right side"),
 ("HANUMAN", "Mahabali Hanuman, the eternal devotee of Shri Ram",
  "HANUMAN, the immortal vanara devotee of Rama, mature and powerful but deeply humble, a vanara face with a forward muzzle and kind wise eyes, fine short golden-brown fur on the face and body, the calm presence of a great yogi and warrior",
  "very strong broad build, about 7.5 head-heights, massive shoulders, thick muscular arms and chest, a long golden-brown tail curling up behind him, humble slightly bowed posture",
  "a true vanara face: a forward rounded muzzle with a lighter reddish-tan skin area around the mouth and cheeks, small flat nose, warm amber-brown eyes full of devotion, a vertical red-orange sindoor tilak on the forehead, a soft gentle expression",
  "golden-brown fur forming a soft mane around the face and jaw, no human hair style",
  "a saffron-orange silk dhoti tied in warrior style with a gold border, a saffron uttariya across the chest, a sacred thread across the chest",
  "none",
  "a modest gold crown with a small red gem, gold ear studs, a necklace of rudraksha beads and a gold chain, gold armlets, plain gold wrist cuffs",
  "HANUMAN GADA held upright in the right hand: a large gold mace with a ribbed round head engraved with lotus patterns and a long gold shaft wrapped with red cloth at the grip"),
 ("GARUDA", "Pakshiraj Garuda, the king of birds and vahana of Vishnu",
  "GARUDA, king of birds, a proud majestic eagle-man about 30 years old, a human body with an eagle's head, a sharp curved golden-yellow beak, fierce bright eyes, huge golden wings, a proud confident presence",
  "tall powerful build, about 8 head-heights, broad chest, muscular arms, two huge golden-brown feathered wings growing from the upper back with a wingspan of about four meters, eagle talon-like toes",
  "an eagle head with fine golden-brown feathers, a large hooked golden-yellow beak, sharp amber eyes with a proud look, a small white Vaishnava tilak on the feathered forehead",
  "a crest of longer golden feathers flowing back from the head beneath the crown",
  "a crimson and gold silk dhoti, a red silk sash at the waist",
  "a sculpted gold chest plate with feather engravings, gold shoulder guards shaped like folded feathers, gold forearm guards",
  "a tall gold crown with rubies, gold earrings, a heavy gold necklace, gold armlets, gold anklets",
  "no weapon; hands empty, wings half-open"),
 ("SATYABHAMA", "Queen Satyabhama, the proud and beautiful queen of Krishna",
  "SATYABHAMA, a strikingly beautiful queen about 25 years old, natural warm wheat-toned human skin, proud confident eyes, a slightly raised chin, the aura of a queen fully aware of her beauty",
  "slender elegant build, about 7 head-heights, upright proud posture",
  "large kohl-lined almond eyes, sharp arched brows, a straight nose with a large gold nath nose ring with pearls, full lips with a confident smile, a red bindi, sindoor in the hair parting",
  "long thick black hair in an ornate braid decorated with gold and golden flowers",
  "a rich deep red Banarasi silk saree with heavy gold zari work, a matching red blouse with gold embroidery",
  "none",
  "very heavy royal jewelry: a large gold-and-diamond choker, long diamond and pearl necklaces, a gold maang tikka with a ruby, big gold jhumka earrings, stacks of gold and diamond bangles, a gold waist belt, gold anklets",
  "no weapon"),
 ("RUKMINI", "Queen Rukmini, the serene chief queen of Krishna",
  "RUKMINI, a serene, gentle chief queen about 27 years old, natural warm wheat-toned human skin, peaceful compassionate eyes, a soft humble smile, the calm grace of Goddess Lakshmi",
  "slender graceful build, about 7 head-heights, humble calm posture with hands folded at the waist",
  "soft dark-brown eyes with light kajal, gentle brows, a small gold nose stud, a soft calm smile, a small red bindi, sindoor in the hair parting",
  "long black hair in a simple low braid with a few white jasmine flowers",
  "a simple light cream silk saree with a thin gold border and a pale gold pallu, a matching blouse",
  "none",
  "minimal jewelry: one thin gold necklace, small gold earrings, two thin gold bangles on each wrist",
  "no weapon"),
 ("SUDARSHAN DVARPAL", "the Sudarshan Chakra in its human gatekeeper form at Dwarka",
  "SUDARSHAN DVARPAL, the divine discus in a human warrior form, a radiant young man about 26 years old, warm golden human skin glowing faintly from within, burning fiery orange eyes, a proud stern expression",
  "tall athletic build, about 8 head-heights, broad shoulders, upright rigid guard posture",
  "sharp features, fiery orange glowing eyes, straight brows, a firm unsmiling mouth, clean-shaven, a gold sun-mark on the forehead",
  "short black hair under the helmet-crown",
  "a deep orange silk dhoti, a red sash",
  "shining golden armor covering chest and shoulders engraved with spinning spoke patterns, gold forearm and shin guards, a gold helmet-crown with a sun-disc crest",
  "a gold necklace with a sun pendant, gold armlets",
  "a tall gold spear held upright in the right hand; behind his head a large spinning golden disc of light with flaming spokes like a halo"),
 ("RAMA", "Shri Ram as seen by Hanuman in place of Krishna",
  "RAMA, Maryada Purushottam, a noble calm prince-king about 30 years old, soft luminous sky-blue skin, kind serene eyes, a gentle dignified smile",
  "tall balanced build, about 7.5 head-heights, broad shoulders, upright noble posture",
  "lotus-shaped eyes, soft brows, a straight noble nose, a calm smile, a red-and-white Vaishnava tilak, clean-shaven",
  "long black hair tied in a royal style under the crown",
  "a saffron-yellow silk dhoti with a gold border, a saffron uttariya across the chest",
  "none",
  "a tall gold crown with a sun emblem, gold earrings, layered gold necklaces, gold armlets and bangles",
  "a tall golden bow (Kodanda) held in the left hand, a quiver of golden-feathered arrows on the back"),
]

PROPS = [
 ("SUDARSHAN CHAKRA", "the Sudarshan Chakra, the divine discus of Vishnu and Krishna",
  "SUDARSHAN CHAKRA, the supreme spinning war discus of Vishnu, shown hovering and spinning in the air, surrounded by rings of divine fire",
  "about 60 cm in diameter, 4 cm thick at the rim, with a small hollow center",
  "polished molten gold with a white-hot glowing center, the rim blazing with bright orange-gold fire, rings of fire and sparks circling around it",
  "1000 fine spokes radiating from the center, a serrated outer rim with sharp sun-ray teeth, an inner ring engraved with lotus petals and Sanskrit-like line patterns",
  "flawless and divine, glowing; motion-blur light trails on the rim to suggest fast spinning"),
]

LOCS = [
 ("DWARKA CITY", "Dwarka, the golden city of Krishna in the western sea",
  "DWARKA CITY, a magnificent golden island city rising from the deep blue sea, divine, prosperous and peaceful",
  "tall white-marble and gold palaces with golden domes and kalash finials, high golden ramparts with a huge arched main gate facing the sea, terraced streets, temples with saffron flags, a stone harbour with wooden ships, the sea surrounding the city on all sides",
  "white marble, polished gold, carved sandstone, turquoise sea water, foam",
  "early morning, warm golden sunlight on the domes, soft sea mist, gentle waves, birds in the sky",
  "gold, white marble, turquoise blue, saffron"),
 ("DWARKA RAJSABHA", "the royal throne hall of Krishna in Dwarka",
  "DWARKA RAJSABHA, a vast royal throne hall, opulent, warm and sacred",
  "rows of tall carved gold-and-marble pillars, red silk curtains, a raised marble platform with a grand jewelled gold throne for Krishna and a smaller ornate throne beside it, carved peacock motifs, hanging brass lamps, a long red carpet leading to the throne, high windows showing the sea",
  "white marble, polished gold, red silk, carved wood, brass",
  "warm golden light from many oil lamps and windows, soft incense haze",
  "deep red, gold, ivory white"),
 ("DWARKA GATE", "the main golden gate of Dwarka",
  "DWARKA GATE, the colossal main gate of Dwarka, imposing and sacred",
  "a huge arched gateway about 30 meters high set in thick golden ramparts, two massive gold-plated doors carved with Vishnu symbols, conch and chakra emblems on top, a wide stone-paved courtyard in front, the sea visible behind the walls",
  "gold plating, sandstone, white marble, bronze",
  "bright midday sunlight, long shadows, a faint divine glow at the center of the gate",
  "gold, sandstone beige, sky blue"),
 ("GANDHAMADAN PARVAT", "Gandhamadan mountain in the Himalayas where Hanuman meditates",
  "GANDHAMADAN PARVAT, a sacred Himalayan peak, peaceful and divine",
  "a green mountain top surrounded by deodar forests, a large flat grey meditation rock at the summit, snowy Himalayan peaks behind, mist in the valleys below, wild flowers around the rock",
  "grey granite, green moss, deodar wood, snow",
  "soft morning light, gentle mist, golden sunrays through clouds",
  "deep green, misty white, grey, soft gold"),
 ("SATYABHAMA CHAMBER", "Queen Satyabhama's royal dressing chamber",
  "SATYABHAMA CHAMBER, a luxurious queen's chamber",
  "a large carved gold-framed mirror, open jewellery chests overflowing with gold and diamond ornaments, a cushioned seat, silk drapes, a window to a courtyard with a glowing Parijat tree with golden flowers",
  "gold, silk, carved rosewood, marble",
  "warm lamp light mixed with soft daylight from the window",
  "red, gold, rose pink"),
 ("NANDAN VAN", "Indra's heavenly garden with the Parijat tree",
  "NANDAN VAN, the divine garden of Indra in Swarga",
  "a heavenly garden above the clouds, crystal ponds with lotuses, marble paths, and at the center the Parijat tree: a large tree with silver-white bark and glowing golden-orange flowers, petals floating in the air",
  "white marble, crystal water, glowing flowers, soft grass",
  "soft divine glow, golden light, floating petals and mist",
  "white, gold, soft green, orange"),
]

def char(i, n, short, ch, phy, face, hair, cos, arm, jew, wep):
    return f"""### {i}. {n}

```
Create a premium Indian mythology character reference sheet for {n}, {short}, designed as a professional cinematic production reference.
FORMAT: Three vertical panels side-by-side in a single 16:9 image. LEFT PANEL: full-body front view. CENTER PANEL: full-body back view. RIGHT PANEL: chest-up front portrait.
CHARACTER: {ch}
PHYSIQUE: {phy}
FACE: {face}
HAIR: {hair}
COSTUME: {cos}
ARMOR: {arm}
JEWELRY: {jew}
WEAPON: {wep}
{C_TAIL}
```
"""

def prop(i, n, short, p, size, mat, eng, wear):
    return f"""### {i}. {n}

```
Create a premium Indian mythology prop reference sheet for {n}, {short}, designed as a professional cinematic production reference.
FORMAT: Three vertical panels side-by-side in a single 16:9 image. LEFT PANEL: full main view. CENTER PANEL: full side or back view. RIGHT PANEL: extreme close-up of the most detailed part.
PROP: {p}
SIZE AND PROPORTIONS: {size}
MATERIALS AND COLORS: {mat}
ENGRAVINGS AND DETAILS: {eng}
WEAR AND CONDITION: {wear}
{P_TAIL}
```
"""

def loc(i, n, short, l, arch, mat, atm, pal):
    return f"""### {i}. {n}

```
Create a premium Indian mythology location reference sheet for {n}, {short}, designed as a professional cinematic production reference.
FORMAT: Three vertical panels side-by-side in a single 16:9 image. LEFT PANEL: wide establishing view. CENTER PANEL: medium view from a different angle. RIGHT PANEL: close-up detail.
LOCATION: {l}
ARCHITECTURE OR TERRAIN: {arch}
MATERIALS AND TEXTURES: {mat}
ATMOSPHERE AND LIGHTING: {atm}
COLOR PALETTE: {pal}
{L_TAIL}
```
"""

NOTES = {
 "KRISHNA": "नीली त्वचा, मोर पंख, पीताम्बर और बाँसुरी। **Check karo:** मोर पंख मुकुट में सामने हो, और चेहरा राम से अलग (ज़्यादा मुस्कुराता) हो।",
 "HANUMAN": "असली वानर मुख (थूथन), सिंदूर तिलक, केसरिया धोती और गदा। **Check karo:** AI इंसानी चेहरा न बना दे, और पूँछ तीनों पैनलों में दिखे।",
 "GARUDA": "इंसानी शरीर, गरुड़ का मुख और चोंच, बड़े सुनहरे पंख। **Check karo:** चोंच पीली-सुनहरी और मुड़ी हुई हो, और पंख पीठ से निकलें।",
 "SATYABHAMA": "लाल साड़ी और बहुत भारी गहने, क्योंकि उनका पात्र रूप के घमंड का है। **Check karo:** त्वचा सामान्य इंसानी हो (नीली नहीं), और नथ दिखे।",
 "RUKMINI": "सादगी: हल्की क्रीम साड़ी और कम गहने, सत्यभामा का बिल्कुल उल्टा। **Check karo:** लुक सादा रहे, AI भारी गहने न जोड़ दे।",
 "SUDARSHAN DVARPAL": "चक्र का मानव रूप: सुनहरा कवच, आग जैसी आँखें, और सिर के पीछे घूमता चक्र। **Check karo:** पीछे का प्रकाश-चक्र तीनों पैनलों में हो।",
 "RAMA": "नीली त्वचा, धनुष और तरकश, केसरिया वस्त्र, मोर पंख नहीं। **Check karo:** राम और कृष्ण अलग पहचाने जाएँ (राम के पास धनुष, कृष्ण के पास मोर पंख)।",
 "SUDARSHAN CHAKRA": "सुदर्शन: सहस्र आरे, सूर्य-किरण जैसे दाँते और आग के घेरे; पिछली वीडियो के SHIVA CHAKRA से अलग रंग (नारंगी-सुनहरा)। **Check karo:** कोई हाथ या पात्र न हो।",
 "DWARKA CITY": "समुद्र के बीच सुनहरी नगरी। **Check karo:** चारों ओर समुद्र हो, और कोई आधुनिक इमारत न हो।",
 "DWARKA RAJSABHA": "बड़ा सिंहासन और उसके बगल में छोटा सिंहासन (सत्यभामा के लिए)। **Check karo:** दोनों सिंहासन दिखें।",
 "DWARKA GATE": "विशाल स्वर्ण द्वार, जहाँ सुदर्शन और हनुमान का दृश्य होगा। **Check karo:** सामने खुला पत्थर का आँगन हो।",
 "GANDHAMADAN PARVAT": "ध्यान की शिला और देवदार के जंगल। **Check karo:** शिला ऊपर साफ़ दिखे।",
 "SATYABHAMA CHAMBER": "दर्पण, गहनों की पेटियाँ, और खिड़की से पारिजात। **Check karo:** दर्पण में कोई चेहरा न हो।",
 "NANDAN VAN": "पारिजात वृक्ष बीच में, सुनहरे-नारंगी फूलों के साथ। **Check karo:** पेड़ साफ़ दिखे।",
}

out = ["""# Reference Sheet Image Prompts: Hanuman aur teen ghamand (Phase 3)

Ye prompts pichhli video jaise hi **Prompt 3** template se bane hain. Har code block ko ChatGPT mein **Create image** ke saath paste karo; image 16:9 ki hogi aur usmein 3 panel honge.
Image ka naam **bilkul wahi** rakhna jo yahan CAPITAL mein hai, jaise `HANUMAN.png`, aur bhej dena. Main inhe `reference_sheets/` mein save karunga.

**Nayi sheets: 14** (7 characters, 1 prop, 6 locations).

**Purani sheets, `muse-video/reference_sheets/` se, dobara use hongi (8):** VISHNU, SHIVA, INDRA, VAJRA, ASURA ARMY, DEVA ARMY, SWARGA, MOUNT KAILASH.

**Sheet ki zarurat nahi (✳️):** ye kirdaar prompt mein hi describe honge, kyunki ye sirf 1–4 clips mein aate hain:
- Vinata, Kadru, Satrajit, Jambavan, Narakasur, Shishupal, Bhim;
- Sita (Rukmini ki sheet par divya chamak ke saath);
- amrit kalash, Syamantak mani, hazaar kamal;
- sabha ke darbari aur daasiyan.
"""]
i = 1
out.append("## Characters\n")
for c in CHARS:
    out.append(char(i, *c)); out.append(f"- **Design:** {NOTES[c[0]]}\n"); i += 1
out.append("## Props\n")
for p in PROPS:
    out.append(prop(i, *p)); out.append(f"- **Design:** {NOTES[p[0]]}\n"); i += 1
out.append("## Locations\n")
for l in LOCS:
    out.append(loc(i, *l)); out.append(f"- **Design:** {NOTES[l[0]]}\n"); i += 1
open(os.path.join(ROOT, "03_REFERENCE_SHEET_PROMPTS.md"), "w").write("\n".join(out))
print("sheets:", i - 1)
