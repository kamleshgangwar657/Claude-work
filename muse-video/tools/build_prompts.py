"""Builds 03_REFERENCE_SHEET_PROMPTS.md from the Prompt-3 templates (CHARACTER / PROP / LOCATION)."""
from pathlib import Path

CHAR_FIXED = """LEFT PANEL: full-body front view, neutral standing pose, head to feet visible, weapon visible if any, costume, armor, jewelry and proportions clearly shown. CENTER PANEL: full-body back view of the exact same character with identical proportions, costume, hairstyle, armor, jewelry and weapon; back construction clearly shown. RIGHT PANEL: detailed chest-up front portrait of the exact same character; face, eyes, hairstyle, headpiece, earrings, upper costume and skin texture clearly shown.
CHARACTER CONSISTENCY: all three panels depict the exact same character: identical facial structure, hairstyle, skin tone, body proportions, costume, armor, jewelry and weapon; no redesign between panels.
VISUAL STYLE: epic cinematic live-action with high-end film VFX polish, realistic skin, fabric, metal and stone, heightened dramatic lighting; no 3D render, no game engine, no game-cutscene aesthetic, no cartoon, no anime.
PRESENTATION: professional studio character reference sheet, neutral dark charcoal-gray background, subtle studio floor, clean controlled cinematic lighting, soft contact shadows, subtle rim lighting, clean separation between panels, consistent camera perspective, no environmental scenery. It must look like a real production-ready asset reference, not a fantasy illustration, grounded in Indian mythology and traditional Indian visual language.
NEGATIVE: no modern clothing, no modern accessories, no Western medieval armor, no generic Western fantasy design, no cartoon, no anime, no 2D illustration, no painterly style, no concept-art brush strokes, no extra limbs, no duplicate characters, no different designs between panels, no distorted anatomy, no text, no watermark, no background characters."""

PROP_FIXED = """LEFT PANEL: full main view of the object, entire silhouette visible. CENTER PANEL: full side or back view of the exact same object with identical proportions, materials and engravings. RIGHT PANEL: extreme close-up of the most detailed part of the exact same object.
CONSISTENCY: all three panels depict the exact same object: identical shape, size, materials, colors, engravings and wear; no redesign between panels.
VISUAL STYLE: epic cinematic live-action with high-end film VFX polish, realistic metal, wood, stone and fabric, heightened dramatic lighting; no 3D render, no game engine, no game-cutscene aesthetic, no cartoon, no anime.
PRESENTATION: professional studio prop reference sheet, neutral dark charcoal-gray background, subtle studio floor, clean controlled cinematic lighting, soft contact shadows, subtle rim lighting, clean separation between panels, consistent camera perspective, no environmental scenery. It must look like a real production-ready asset reference, not a fantasy illustration, grounded in Indian mythology and traditional Indian visual language.
NEGATIVE: no modern elements, no Western medieval design, no generic Western fantasy design, no cartoon, no anime, no 2D illustration, no painterly style, no concept-art brush strokes, no duplicate objects, no different designs between panels, no distorted shapes, no text, no watermark, no hands, no characters."""

LOC_FIXED = """LEFT PANEL: wide establishing view of the location. CENTER PANEL: medium view of the exact same location from a different angle. RIGHT PANEL: close-up detail of a defining surface or element of the exact same location.
CONSISTENCY: all three panels show the exact same location with identical architecture or terrain, materials, weather, time of day and color palette; no redesign between panels.
VISUAL STYLE: epic cinematic live-action cinematography with high-end film VFX polish, realistic stone, water, rock, foliage and atmosphere, heightened dramatic lighting; no 3D render, no game engine, no game-cutscene aesthetic, no cartoon, no anime.
PRESENTATION: professional production location reference sheet, three panels side-by-side in a single 16:9 image, clean thin dark separation between panels, consistent color grading across panels, grounded in Indian mythology and traditional Indian architecture and landscape.
NEGATIVE: no characters, no people, no creatures, no animals, no text, no watermark, no modern buildings or objects, no Western medieval or generic fantasy architecture, no cartoon, no anime, no 2D illustration, no painterly style, no concept-art brush strokes."""


def char(name, desc, **s):
    head = (f"Create a premium Indian mythology character reference sheet for {name}, {desc}, designed as a "
            "professional cinematic production reference.\nFORMAT: Three vertical panels side-by-side in a single "
            "16:9 image. LEFT PANEL: full-body front view. CENTER PANEL: full-body back view. RIGHT PANEL: chest-up "
            "front portrait.\n")
    body = "\n".join(f"{k}: {s[k.lower()]}" for k in
                     ["CHARACTER", "PHYSIQUE", "FACE", "HAIR", "COSTUME", "ARMOR", "JEWELRY", "WEAPON"])
    return head + body + "\n" + CHAR_FIXED


def prop(name, desc, **s):
    head = (f"Create a premium Indian mythology prop reference sheet for {name}, {desc}, designed as a "
            "professional cinematic production reference.\nFORMAT: Three vertical panels side-by-side in a single "
            "16:9 image. LEFT PANEL: full main view. CENTER PANEL: full side or back view. RIGHT PANEL: extreme "
            "close-up of the most detailed part.\n")
    keys = [("PROP", "prop"), ("SIZE AND PROPORTIONS", "size"), ("MATERIALS AND COLORS", "materials"),
            ("ENGRAVINGS AND DETAILS", "engravings"), ("WEAR AND CONDITION", "wear")]
    return head + "\n".join(f"{k}: {s[v]}" for k, v in keys) + "\n" + PROP_FIXED


def loc(name, desc, **s):
    head = (f"Create a premium Indian mythology location reference sheet for {name}, {desc}, designed as a "
            "professional cinematic production reference.\nFORMAT: Three vertical panels side-by-side in a single "
            "16:9 image. LEFT PANEL: wide establishing view. CENTER PANEL: medium view from a different angle. "
            "RIGHT PANEL: close-up detail.\n")
    keys = [("LOCATION", "location"), ("ARCHITECTURE OR TERRAIN", "terrain"), ("MATERIALS AND TEXTURES", "materials"),
            ("ATMOSPHERE AND LIGHTING", "atmosphere"), ("COLOR PALETTE", "palette")]
    return head + "\n".join(f"{k}: {s[v]}" for k, v in keys) + "\n" + LOC_FIXED


ITEMS = []  # (section, NAME, prompt, [3 hindi lines])

# ---------------- CHARACTERS ----------------
ITEMS.append(("Characters", "SHIVA", char(
    "SHIVA", "the supreme ascetic god Mahadev",
    character="SHIVA, the eternal destroyer and supreme yogi, appearing as a man of ageless early thirties, calm and immensely powerful, with ash-blue skin, a serene yet intense gaze, matted jata hair crowned with a crescent moon, and the overall presence of a Himalayan ascetic king",
    physique="tall, about 7.5 head-heights, broad shoulders, lean athletic muscles with a defined chest and arms, narrow waist, upright balanced yogic posture, powerful but never exaggerated bodybuilder anatomy",
    face="half-closed deep amber-brown eyes with a calm piercing look, straight dark eyebrows, a vertical third eye in the center of the forehead shown closed as a thin glowing ember-orange slit, three horizontal white ash tripundra lines across the forehead, straight noble nose, strong defined jawline, full calm lips, clean-shaven, a pale blue tint on the throat, the Neelkanth mark",
    hair="long thick matted dark-brown jata twisted into a tall topknot bun, several matted locks falling to the mid-back, a silver crescent moon fixed on the left side of the bun, a thin silver stream motif of the Ganga emerging from the top of the bun",
    costume="knee-length real tiger-skin wrap with natural orange and black stripes tied at the waist with a rough rope belt, a short ash-gray cloth layer beneath, bare upper body smeared lightly with white ash, bare feet",
    armor="none",
    jewelry="three long strands of large brown rudraksha beads on the chest, rudraksha armlets on both upper arms, rudraksha bracelets on both wrists, a live-looking gray cobra coiled calmly around the neck with its hood resting near the right shoulder, plain silver ear studs",
    weapon="TRISHULA held upright in the right hand, a tall polished steel trident about 1.2 times his height with three sharp prongs, the central prong longer, a small wooden damaru with a red cord tied just below the prongs, a dark wooden shaft wrapped with ash-gray cloth near the grip"),
    ["त्रिपुंड, तीसरा नेत्र (बंद, हल्की चमक), चंद्रमा, नीला कंठ और गले में सर्प रखा, ताकि शिव की पहचान हर फ्रेम में साफ़ रहे।",
     "AI तीसरे नेत्र को खुली आँख बना सकता है या सर्प हटा सकता है; बाघ की खाल का पैटर्न पैनलों में बदल सकता है।",
     "तीनों पैनलों में चेहरा, जटा, चंद्रमा की जगह (बाईं ओर) और त्रिशूल पर डमरू एक जैसे हों, ये ज़रूर जाँचें।"]))

ITEMS.append(("Characters", "JALANDHARA", char(
    "JALANDHARA", "the invincible Asura emperor born of Shiva's fire and raised by the ocean",
    character="JALANDHARA, a powerful Asura king about 30 years old, arrogant and commanding, with deep oceanic blue-gray skin, a heroic but menacing face, long wavy black hair and the presence of a conqueror of the three worlds",
    physique="very tall and massive, about 8 head-heights, broad heavy shoulders, thick muscular arms and chest, solid legs, a proud upright chest-forward posture",
    face="sharp dark eyes with a faint sea-green glow in the irises, thick angled brows, a strong straight nose, a wide squared jaw, firm lips set in a slight sneer, a short trimmed black beard along the jaw, a thin dark-gold vertical tilak",
    hair="long thick wavy black hair reaching below the shoulders, partly tied back under the crown, glossy and heavy",
    costume="deep crimson silk dhoti with a dark-gold wave border, a long crimson cape fixed at both shoulders and falling to the calves, a black leather waist belt with a gold sea-serpent buckle",
    armor="dark-gold chest cuirass sculpted with ocean-wave and sea-serpent engravings, layered dark-gold shoulder guards shaped like curling waves, dark-gold forearm guards, knee-high dark-gold greaves",
    jewelry="a tall spiked dark-gold crown set with a large deep-blue sapphire in the center, heavy gold earrings shaped like sea-serpents, a thick gold necklace with a blue pearl pendant, gold armlets with blue stones, a gold waist chain",
    weapon="JALANDHARA MACE held in the right hand resting on the shoulder: a huge dark-gold gada with a ribbed spherical head engraved with sea serpents and a long dark-gold shaft with a blue-gem pommel"),
    ["समुद्र से जन्म दिखाने के लिए नीली-धूसर त्वचा, लहरों और समुद्री सर्प की नक्काशी वाला गहरा सुनहरा कवच और नीलम वाला मुकुट रखा।",
     "AI त्वचा को शिव या विष्णु जैसी चमकीली नीली कर सकता है, जिससे पात्र आपस में मिल जाएँ।",
     "जाँचें कि जलंधर की त्वचा शिव से अलग (धूसर-नीली, गहरी) दिखे, दाढ़ी हो, और गदा का डिज़ाइन तीनों पैनलों में एक जैसा हो।"]))

ITEMS.append(("Characters", "VRINDA", char(
    "VRINDA", "the devoted and virtuous wife of the Asura emperor Jalandhara",
    character="VRINDA, a graceful devoted queen about 25 years old, warm wheat-toned skin, gentle calm eyes, a serene spiritual expression, and the dignified appearance of a deeply devout pativrata queen",
    physique="slender graceful build, about 7 head-heights, natural feminine proportions, upright calm posture with hands relaxed",
    face="large almond-shaped dark-brown eyes lined with kajal, softly arched brows, a small straight nose with a small gold nose ring, soft rounded jaw, gentle closed-lip smile, a round red bindi and a line of red sindoor in the hair parting",
    hair="long thick black hair in a neat low braid down to the waist, decorated with small white jasmine flowers, center parting",
    costume="deep maroon Kanjivaram-style silk saree with a broad gold zari border and small gold motifs, draped in classical style with the pallu over the left shoulder, a matching maroon blouse with gold edging",
    armor="none",
    jewelry="gold temple-jewelry necklace with red stones, a long gold haram, gold jhumka earrings, a gold maang tikka, gold bangles stacked on both wrists, a gold waist belt, silver anklets",
    weapon="no weapon; she holds a small brass diya oil lamp with a lit flame in both hands at waist height"),
    ["वृंदा को लाल-मरून साड़ी, सिंदूर और दीपक के साथ एक पवित्र, तपस्विनी रानी की तरह दिखाया गया है।",
     "AI बहुत ज़्यादा आधुनिक मेकअप या फैशन-शूट जैसा लुक बना सकता है, या दीपक की लौ गायब कर सकता है।",
     "चेहरा सौम्य और पारंपरिक हो, साड़ी का बॉर्डर और गहने तीनों पैनलों में एक जैसे हों, और दीपक हाथ में दिखे।"]))

ITEMS.append(("Characters", "VISHNU", char(
    "VISHNU", "the preserver of the universe",
    character="VISHNU, the supreme preserver, appearing as a radiant divine man of ageless early thirties, serene, compassionate and majestic, with smooth dark sky-blue skin and four arms",
    physique="tall, about 7.5 head-heights, balanced divine proportions, smooth athletic body, broad shoulders, four arms naturally attached at the shoulders, a calm upright posture",
    face="large lotus-shaped dark eyes with a gentle knowing look, softly curved brows, a straight refined nose, a smooth oval jaw, a faint serene smile, clean-shaven, a white and red U-shaped urdhva pundra tilak on the forehead",
    hair="long glossy black wavy hair flowing to the shoulders from beneath the crown",
    costume="bright golden-yellow silk pitambara dhoti with a red and gold border, a thin yellow silk uttariya over the shoulders, a long vaijayanti garland of fresh forest flowers reaching the knees",
    armor="none",
    jewelry="a tall conical gold kirita mukuta set with rubies and emeralds, large gold makara-shaped earrings, the red Kaustubha gem on a gold chain at the chest, a gold yajnopavita thread, gold armlets and bracelets on all four arms, gold anklets",
    weapon="upper right hand: SUDARSHANA chakra, a spinning gold discus with a serrated rim on the index finger; upper left hand: a white Panchajanya conch with gold fittings; lower right hand: a gold Kaumodaki mace resting downward; lower left hand: a pink lotus"),
    ["पारंपरिक मूर्तिकला के अनुसार चार भुजाएँ, शंख-चक्र-गदा-पद्म, पीतांबर और ऊँचा किरीट मुकुट रखा।",
     "AI भुजाओं की संख्या या हाथों में चीज़ों का क्रम गड़बड़ कर सकता है, या त्वचा का रंग शिव जैसा कर सकता है।",
     "चार भुजाएँ सही जगह से निकलें, हर हाथ में सही चीज़ हो, और नीला रंग शिव (राख जैसा) से गहरा और चमकीला हो।"]))

ITEMS.append(("Characters", "INDRA", char(
    "INDRA", "the king of the Devas and lord of Swarga",
    character="INDRA, king of the Devas, a regal warrior king about 35 years old with golden-fair skin, a proud slightly arrogant expression and the bearing of the ruler of heaven",
    physique="tall athletic warrior build, about 7.5 head-heights, broad shoulders, strong arms, fit torso, a confident upright royal stance",
    face="sharp light-brown eyes, straight thick brows, a straight nose, a defined jaw, a neat short brown beard and mustache, a vertical red tilak",
    hair="shoulder-length wavy dark-brown hair under the crown",
    costume="white silk dhoti with a broad gold border, a royal blue silk sash across the chest, a short white and gold cape",
    armor="polished white-gold chest armor engraved with clouds and lightning motifs, gold shoulder guards, gold forearm guards",
    jewelry="a tall ornate gold crown with a central diamond, gold earrings shaped like lightning bolts, a layered gold necklace with pearls, gold armlets and bracelets",
    weapon="VAJRA held in the right hand: a golden double-ended thunderbolt weapon with a central grip and two clusters of curved prongs"),
    ["इंद्र को सफ़ेद-सुनहरे कवच, बादल और बिजली की नक्काशी और वज्र के साथ देवराज के रूप में बनाया गया है।",
     "AI वज्र को साधारण गदा या तलवार बना सकता है।",
     "वज्र के दोनों सिरों पर मुड़े काँटे साफ़ हों, और चेहरे पर दाढ़ी व मुकुट तीनों पैनलों में एक जैसे हों।"]))

ITEMS.append(("Characters", "BRIHASPATI", char(
    "BRIHASPATI", "the wise guru of the Devas",
    character="BRIHASPATI, guru of the Devas, an elderly wise sage about 70 years old with fair golden-wheat skin, a kind and deeply learned expression and a dignified spiritual presence",
    physique="medium height, about 7 head-heights, lean aged build, slightly stooped but steady posture",
    face="warm light-brown eyes with wrinkles at the corners, thick white eyebrows, a straight nose, a long flowing white beard reaching the chest, a white mustache, a yellow-saffron vertical tilak",
    hair="long white hair tied into a topknot on the crown of the head",
    costume="golden-saffron cotton dhoti and a golden-yellow upper shawl draped over one shoulder, a white sacred thread",
    armor="none",
    jewelry="two strands of rudraksha beads, a small gold ring on one finger, simple wooden sandals",
    weapon="a tall polished wooden staff in the right hand; in the left hand a cloth bundle of fresh green healing herbs glowing with a faint soft green light"),
    ["बृहस्पति को पीले-केसरिया वस्त्र, सफ़ेद दाढ़ी और चमकती औषधियों की पोटली के साथ देवगुरु के रूप में बनाया गया है।",
     "AI बृहस्पति और शुक्राचार्य को एक जैसा बना सकता है।",
     "बृहस्पति के वस्त्र पीले-केसरिया हों और दोनों आँखें सामान्य हों (शुक्राचार्य की एक आँख सफ़ेद है), ताकि दोनों गुरु अलग दिखें।"]))

ITEMS.append(("Characters", "BRAHMA", char(
    "BRAHMA", "the four-faced creator god",
    character="BRAHMA, the creator, an elderly divine being with four faces facing the four directions, golden skin, calm and wise expressions and a regal priestly presence",
    physique="tall dignified build, about 7.5 head-heights, slightly heavy aged frame, four arms, a calm upright posture",
    face="four bearded faces, facing front, back, left and right with gentle half-closed dark eyes, white eyebrows, long flowing white beards and mustaches, a red tilak on each forehead",
    hair="white hair under the crowns",
    costume="white silk dhoti with a red border, a saffron-red uttariya shawl, a white sacred thread",
    armor="none",
    jewelry="a cluster of tall gold crowns over the four heads, gold earrings, a rudraksha and gold bead necklace, gold armlets",
    weapon="four hands holding a palm-leaf manuscript of the Vedas, a brass kamandalu water pot, a rudraksha rosary and a pink lotus"),
    ["पारंपरिक प्रतिमा के अनुसार चार मुख, चार भुजाएँ, सफ़ेद दाढ़ी, वेद और कमंडल रखे।",
     "AI चार मुख ठीक से न बना पाए और एक ही चेहरा दिखा दे।",
     "सामने, बगल और पीछे के पैनल में चारों मुख सही जगह हों, और दाढ़ी लंबी व सफ़ेद हो।"]))

ITEMS.append(("Characters", "INFANT JALANDHARA", char(
    "INFANT JALANDHARA", "the newborn child formed from Shiva's fire in the ocean",
    character="INFANT JALANDHARA, a glowing newborn baby boy a few days old, healthy and chubby, with a faint blue-gold radiant sheen on the skin, an innocent but intense look",
    physique="newborn infant proportions, about 4 head-heights, chubby arms and legs, lying or sitting naturally",
    face="large dark eyes with a faint sea-green glint, soft brows, a small button nose, round full cheeks, small lips, a tiny golden glowing dot on the forehead",
    hair="a little soft wet black hair",
    costume="wrapped loosely in a soft sea-blue silk cloth, partly uncovered",
    armor="none",
    jewelry="a thin black thread with a tiny gold bead around one wrist",
    weapon="none; tiny fists slightly clenched"),
    ["बच्चे पर हल्की नीली-सुनहरी चमक और माथे पर सुनहरा बिंदु रखा, ताकि अग्नि से जन्म साफ़ दिखे।",
     "AI बच्चे को बड़ा (toddler) बना सकता है या खड़ा कर सकता है।",
     "बच्चा नवजात हो, शरीर प्राकृतिक हो, और पीछे वाले पैनल में भी वही कपड़ा और चमक दिखे।"]))

ITEMS.append(("Characters", "SHUKRACHARYA", char(
    "SHUKRACHARYA", "the cunning guru of the Asuras and master of the Sanjivani vidya",
    character="SHUKRACHARYA, guru of the Asuras, an elderly sharp-minded sage about 70 years old with dusky wheat skin and a shrewd, intense expression",
    physique="medium height, about 7 head-heights, lean wiry aged build, upright alert posture",
    face="the left eye clouded milky-white and blind, the other dark and piercing, heavy gray eyebrows, a hooked nose, a long gray-white beard, three horizontal ash lines with a red dot on the forehead",
    hair="long gray hair tied in a topknot",
    costume="white cotton dhoti and white upper shawl with a dark-red border and a dark-red sash, a white sacred thread",
    armor="none",
    jewelry="several strands of dark rudraksha beads, a silver bracelet, wooden sandals",
    weapon="a dark knotted wooden staff in the right hand; the left hand raised in a blessing gesture with a faint golden Sanjivani glow"),
    ["शुक्राचार्य की बाईं आँख सफ़ेद (अंधी) रखी, जो उनकी पारंपरिक पहचान है; लाल किनारी से वे असुर पक्ष के गुरु लगते हैं।",
     "AI सफ़ेद आँख हटा सकता है या दोनों आँखें सफ़ेद कर सकता है।",
     "सिर्फ़ बाईं आँख सफ़ेद हो और चेहरा बृहस्पति से साफ़ अलग दिखे।"]))

ITEMS.append(("Characters", "PARVATI", char(
    "PARVATI", "the divine mother and consort of Shiva",
    character="PARVATI, the divine mother goddess, radiant and youthful about 25 years old, warm golden skin, a calm loving yet powerful expression and a royal divine presence",
    physique="graceful build, about 7 head-heights, balanced feminine proportions, upright serene posture",
    face="large dark lotus-shaped eyes lined with kajal, gracefully arched brows, a straight nose with a gold nose ring, an oval face, a soft composed smile, a red bindi and sindoor",
    hair="long thick black hair in a decorated bun at the back with gold ornaments and red flowers",
    costume="bright red silk saree with a broad gold zari border and gold motifs, a red blouse with gold edging, a sheer red dupatta over the shoulders",
    armor="none",
    jewelry="a small gold crown, layered gold necklaces with rubies, gold jhumkas, a maang tikka, gold bangles, a gold waist belt, anklets",
    weapon="no weapon; the right hand in abhaya mudra, the left hand holding a small pink lotus"),
    ["पार्वती को लाल-सुनहरी साड़ी, छोटा मुकुट और अभय मुद्रा के साथ माँ के शांत-शक्तिशाली रूप में बनाया गया है।",
     "AI पार्वती और वृंदा को एक जैसा बना सकता है।",
     "पार्वती की साड़ी चमकीली लाल और मुकुट वाली हो, जबकि वृंदा मरून और बिना मुकुट की हो। दोनों के चेहरे भी अलग दिखें।"]))

ITEMS.append(("Characters", "LAKSHMI", char(
    "LAKSHMI", "the goddess of prosperity and consort of Vishnu",
    character="LAKSHMI, goddess of prosperity, radiant and gentle about 25 years old, golden-fair skin, a serene benevolent expression",
    physique="graceful build, about 7 head-heights, soft feminine proportions, calm upright posture, four arms in traditional form",
    face="large gentle dark eyes, arched brows, a small nose with a gold nose ring, a soft oval face, a kind smile, a red bindi",
    hair="long black hair under a gold crown with pearl strings",
    costume="rose-pink and red silk saree with a heavy gold border, a pink blouse, a sheer gold-edged dupatta",
    armor="none",
    jewelry="a tall gold crown, layered gold and pearl necklaces, gold jhumkas, gold bangles and armlets, a gold waist belt",
    weapon="upper hands each holding a pink lotus, lower right hand in varada mudra with gold coins falling gently, lower left hand in abhaya mudra"),
    ["पारंपरिक चित्रण के अनुसार चार भुजाएँ, कमल, सोने के सिक्के और गुलाबी साड़ी रखी।",
     "AI भुजाएँ कम कर सकता है या सिक्कों को बहुत ज़्यादा बना सकता है।",
     "चार भुजाएँ प्राकृतिक दिखें, और गुलाबी रंग पार्वती के लाल से अलग हो।"]))

ITEMS.append(("Characters", "NANDI", char(
    "NANDI", "Shiva's chief attendant and commander of the Shiva Ganas, in humanoid warrior form",
    character="NANDI, Shiva's loyal gatekeeper and gana commander, a strong man about 35 years old with light wheat skin and small curved bull horns, a fiercely loyal determined expression",
    physique="tall heavy-set warrior build, about 7.5 head-heights, thick neck, broad chest, powerful arms, grounded stance",
    face="calm deep-brown eyes, thick brows, a broad nose, a strong jaw, clean-shaven, three ash lines on the forehead, two short curved cream-white bull horns emerging from the temples",
    hair="short thick black hair, slightly curly",
    costume="white cotton dhoti with a saffron border, a saffron sash across the chest",
    armor="simple bronze chest plate with a Shiva-linga engraving, bronze forearm guards",
    jewelry="rudraksha necklace, bronze armlets, a small brass bell on a cord around the neck",
    weapon="a short steel trident-spear with a bronze shaft held in the right hand"),
    ["नंदी को मानव-योद्धा रूप में छोटे बैल-सींग, गले में घंटी और रुद्राक्ष के साथ बनाया गया है, ताकि वे शिवगणों के सेनापति लगें।",
     "AI पूरा बैल बना सकता है या सींग बहुत बड़े कर सकता है।",
     "सींग छोटे हों, चेहरा इंसानी हो, और घंटी व त्रिशूल-भाला तीनों पैनलों में दिखें।"]))

# ---------------- GROUPS ----------------
ITEMS.append(("Groups", "DEVA ARMY", char(
    "DEVA ARMY", "represented by one typical Deva soldier who defines the look of the whole celestial army",
    character="DEVA ARMY soldier, a disciplined celestial warrior about 28 years old with fair golden skin and a brave composed expression, representing thousands of identical Deva soldiers",
    physique="athletic soldier build, about 7.5 head-heights, fit and lean, alert ready stance",
    face="focused brown eyes, straight brows, clean-shaven, a small red tilak",
    hair="short dark hair under a helmet",
    costume="white knee-length dhoti with a gold border, a gold sash, a short white cape",
    armor="polished white-gold chest armor with a sun emblem, a rounded gold helmet with a short white plume, gold forearm and shin guards",
    jewelry="simple gold armlets and a thin gold neck band",
    weapon="a long gold-tipped spear in the right hand, a round gold shield with a sun emblem on the left arm, a recurved bow and quiver of white-feathered arrows on the back"),
    ["पूरी देव सेना एक जैसी दिखे, इसलिए एक मानक सैनिक का डिज़ाइन बनाया: सफ़ेद-सुनहरा कवच, सूर्य चिह्न वाली ढाल।",
     "AI पीछे बहुत सारे सैनिक बना सकता है, जबकि यहाँ सिर्फ़ एक सैनिक चाहिए।",
     "सूर्य चिह्न, हेलमेट की कलगी और रंग एक जैसे हों; ये रंग असुर सेना (काला-लाल) से बिल्कुल अलग होने चाहिए।"]))

ITEMS.append(("Groups", "ASURA ARMY", char(
    "ASURA ARMY", "represented by one typical Asura soldier who defines the look of Jalandhara's whole army",
    character="ASURA ARMY soldier, a massive fierce Asura warrior about 30 years old with dark gray-brown skin, a savage aggressive expression, representing thousands of identical Asura soldiers",
    physique="huge heavy brute build, about 8 head-heights, thick muscles, broad back, forward aggressive stance",
    face="glaring red-brown eyes, heavy brows, a broad nose, small lower tusks, a thick black beard, black war paint stripes across the cheeks",
    hair="long wild black hair partly braided",
    costume="dark blood-red dhoti, black leather straps and belts",
    armor="dark iron chest armor with red lacquered plates and spikes, a horned dark iron helmet, spiked iron shoulder guards, iron forearm guards",
    jewelry="bone-and-iron bead necklace, iron armlets",
    weapon="a heavy spiked iron mace in the right hand, a round black spiked shield with a red sea-serpent emblem on the left arm, a short spear on the back"),
    ["असुर सेना को काले लोहे और खून जैसे लाल कवच, सींग वाले हेलमेट और समुद्री सर्प चिह्न के साथ जलंधर से जोड़ा गया है।",
     "AI सैनिक को राक्षस जैसा डरावना (horror) बना सकता है।",
     "दाँत छोटे रहें, शरीर इंसानी हो, और ढाल पर लाल समुद्री सर्प हर पैनल में हो।"]))

ITEMS.append(("Groups", "SHIVA GANAS", char(
    "SHIVA GANAS", "represented by one typical Shiva Gana warrior who defines the look of Shiva's wild mountain army",
    character="SHIVA GANAS warrior, a wild fearless Himalayan ascetic-warrior about 30 years old with ash-smeared gray skin and a fierce joyful battle expression, representing the whole army of ganas",
    physique="lean strong wiry build, about 7.5 head-heights, sinewy muscles, crouched ready-to-charge stance",
    face="wide intense dark eyes, thick brows, a broad nose, a rough short beard, three ash lines and a red dot on the forehead",
    hair="long matted dreadlock-like jata tied high with rudraksha",
    costume="short tiger-skin and deer-skin loincloth, a rough rope belt, ash on the body",
    armor="none except rough leather wrist wraps",
    jewelry="rudraksha necklaces and armlets, a small damaru hanging at the waist",
    weapon="an iron trident with a wooden shaft in the right hand, a small white conch tied at the waist"),
    ["शिवगणों को राख लगे, जटाधारी, बाघ-छाल पहने जंगली तपस्वी-योद्धाओं की तरह बनाया गया है, ताकि वे शिव जैसे दिखें पर शिव न लगें।",
     "AI गण को डरावना भूत-प्रेत बना सकता है या शिव जैसा नीला कर सकता है।",
     "त्वचा राख-धूसर हो (नीली नहीं), और कोई चंद्रमा या तीसरा नेत्र न हो, ताकि गण शिव से अलग दिखें।"]))

ITEMS.append(("Groups", "APSARA ILLUSION", char(
    "APSARA ILLUSION", "one illusionary celestial dancer created by Jalandhara's maya, defining the look of the whole illusion troupe",
    character="APSARA ILLUSION dancer, a celestial dancer about 22 years old who is visibly an illusion: semi-translucent body with a shimmering violet-gold haze, graceful mesmerizing expression",
    physique="slender dancer build, about 7 head-heights, elegant classical dance posture",
    face="large kajal-lined eyes, arched brows, a soft oval face, a faint enigmatic smile, a small violet bindi",
    hair="long black hair in a braid decorated with gold ornaments and small white flowers",
    costume="flowing sheer lavender and gold silk classical dance costume with pleated fan skirt, fully covering, with a sheer dupatta trailing like smoke",
    armor="none",
    jewelry="gold temple jewelry, ghungroo ankle bells, gold bangles, a maang tikka",
    weapon="none; hands in a classical Bharatanatyam mudra, with faint violet smoke trailing from the fingertips"),
    ["माया दिखाने के लिए नर्तकी को हल्का पारदर्शी बनाया, बैंगनी-सुनहरी धुंध के साथ, और पूरे शालीन वस्त्र रखे।",
     "AI पारदर्शिता हटा सकता है या वस्त्र बहुत कम कर सकता है।",
     "शरीर हल्का पारदर्शी हो, वस्त्र शालीन हों, और बैंगनी धुंध तीनों पैनलों में दिखे।"]))

# ---------------- PROPS ----------------
ITEMS.append(("Props / Weapons", "TRISHULA", prop(
    "TRISHULA", "the divine trident of Shiva",
    prop="TRISHULA, Shiva's divine three-pronged trident, a tall standing polearm weapon",
    size="about 2.2 meters tall; the head is about 45 cm wide with three prongs, the central prong 10 cm longer than the side prongs; the shaft is about 4 cm thick",
    materials="polished silver-steel prongs with a faint cold blue sheen, a dark sheesham-wood shaft, a bronze collar below the head, ash-gray cotton cloth wrapped around the grip area",
    engravings="the three prongs are leaf-shaped with sharp edges and subtle Sanskrit-style line patterns, the bronze collar is engraved with a coiled serpent, a small wooden damaru with taut leather heads and a red cord is tied just below the prongs, a strand of three rudraksha beads hangs beside it",
    wear="ancient but perfectly maintained; slight wear on the cloth grip, faint scratches on the prongs, no rust"),
    ["पारंपरिक त्रिशूल: बीच वाला काँटा लंबा, नीचे डमरू बंधा और कांसे के कॉलर पर सर्प की नक्काशी।",
     "AI डमरू हटा सकता है या तीनों काँटे बराबर लंबाई के बना सकता है।",
     "बीच का काँटा लंबा हो, डमरू लाल डोरी से बंधा हो, और कोई हाथ या पात्र तस्वीर में न हो।"]))

ITEMS.append(("Props / Weapons", "SHIVA CHAKRA", prop(
    "SHIVA CHAKRA", "the blazing discus Shiva creates by drawing a line on water with his toe",
    prop="SHIVA CHAKRA, a divine spinning war discus made of pure energy and gold, shown hovering in the air",
    size="about 70 cm in diameter, 3 cm thick at the rim, with a 15 cm hollow center",
    materials="molten white-gold metal with a blazing core of white and pale-blue divine fire, the rim glowing hot gold, thin trails of water mist and sparks around it",
    engravings="108 small serrated teeth around the outer rim, an inner ring of engraved spinning lotus petals, a central ring engraved with a stylized third-eye symbol, faint flowing water patterns etched across the surface",
    wear="brand new and flawless, radiating light; slight motion-blur glow on the rim to suggest spin"),
    ["ये चक्र जल पर खींची रेखा से बना है, इसलिए इसमें जल की लहरों का पैटर्न और तीसरे नेत्र का चिह्न रखा, ताकि ये विष्णु के सुदर्शन से अलग लगे।",
     "AI इसे साधारण सोने का पहिया बना सकता है, या आग बहुत ज़्यादा कर सकता है।",
     "किनारे पर दाँते हों, बीच में तीसरे नेत्र का चिह्न हो, और चमक नियंत्रित हो, ताकि डिज़ाइन साफ़ दिखे।"]))

ITEMS.append(("Props / Weapons", "VAJRA", prop(
    "VAJRA", "the thunderbolt weapon of Indra",
    prop="VAJRA, Indra's divine thunderbolt weapon, a handheld double-ended ritual weapon",
    size="about 60 cm long, the central grip about 15 cm, each end with five curved prongs converging to a point, about 14 cm wide at the widest",
    materials="polished gold with inlaid white diamonds, faint electric-blue lightning arcs crackling between the prongs",
    engravings="a central spherical grip engraved with lotus petals on both sides, each prong emerging from the open mouth of a makara, a mythical sea creature, fine cloud patterns along the prongs",
    wear="pristine, mirror-polished, with a faint scorch mark near one tip from lightning"),
    ["पारंपरिक वज्र: दोनों सिरों पर मुड़े काँटे, बीच में कमल वाली पकड़, और उस पर हल्की बिजली।",
     "AI इसे तलवार या गदा जैसा बना सकता है।",
     "दोनों सिरे एक जैसे और सममित हों, और बिजली हल्की रहे ताकि आकार ढके नहीं।"]))

ITEMS.append(("Props / Weapons", "JALANDHARA MACE", prop(
    "JALANDHARA MACE", "the war mace of the Asura emperor Jalandhara",
    prop="JALANDHARA MACE, a huge traditional Indian gada war mace",
    size="about 1.6 meters long; a spherical head about 40 cm in diameter; a shaft about 6 cm thick",
    materials="dark gold and blackened bronze, a deep-blue sapphire set in the top finial and in the pommel",
    engravings="the spherical head is divided into vertical ribs, each engraved with coiling sea serpents and ocean waves, a lotus-shaped top finial, the shaft wrapped in spiral bands of gold wave patterns, a heavy gold pommel",
    wear="battle-used: small dents on the ribs, scratched gold, dark grime in the engravings, still majestic"),
    ["गदा पर समुद्री सर्प और लहरें खुदी हैं और नीलम जड़ा है, ताकि ये जलंधर के कवच से मेल खाए।",
     "AI सिर को गोल की जगह नुकीला या काँटेदार बना सकता है।",
     "सिर गोल और धारीदार हो, और नीलम ऊपर व नीचे दोनों जगह दिखे।"]))

ITEMS.append(("Props / Weapons", "JALANDHARA WAR CHARIOT", prop(
    "JALANDHARA WAR CHARIOT", "the battle chariot of the Asura emperor",
    prop="JALANDHARA WAR CHARIOT, a massive two-wheeled ancient Indian battle chariot, shown without horses or riders",
    size="about 4 meters long including the draft pole, 2.5 meters wide, wheels about 1.8 meters in diameter, platform rails about 1.2 meters high",
    materials="black lacquered wood with dark-gold metal plating, bronze wheel hubs, iron-rimmed wheels, crimson silk drapes",
    engravings="the front plate carries a large gold sea-serpent head, the rails are carved with ocean waves, the wheel spokes are shaped like serpents, a tall pole at the back flies the ASURA BANNER, a long blood-red flag with a black sea-serpent and crescent emblem",
    wear="war-worn: mud on the wheels, scratched lacquer, slightly torn drape edges"),
    ["रथ के सामने सुनहरा समुद्री सर्प और पीछे असुर ध्वज लगाया, ताकि ये तुरंत जलंधर का रथ लगे।",
     "AI घोड़े या सारथी जोड़ सकता है।",
     "तस्वीर में कोई पात्र या घोड़ा न हो, और ध्वज का चिह्न साफ़ दिखे।"]))

ITEMS.append(("Props / Weapons", "ASURA BANNER", prop(
    "ASURA BANNER", "the royal war standard of Jalandhara's Asura army",
    prop="ASURA BANNER, a tall war flag on a pole",
    size="pole about 4 meters tall; flag about 1.5 meters wide and 3 meters long with a forked swallow-tail end",
    materials="heavy blood-red silk with black and gold embroidery, a black iron pole topped with a gold crescent finial",
    engravings="a large black sea serpent coiled around a gold crescent moon embroidered in the center, a gold wave-pattern border, small black tassels along the edges",
    wear="battle-worn with a few frayed edges and smoke stains, the silk shown rippling in the wind"),
    ["ध्वज में लाल रेशम, काला समुद्री सर्प और सुनहरा अर्धचंद्र है, यही चिह्न असुर ढाल और रथ पर भी है।",
     "AI झंडे पर अक्षर या लिखावट डाल सकता है।",
     "झंडे पर कोई टेक्स्ट न हो, और सर्प व अर्धचंद्र साफ़ दिखें।"]))

# ---------------- LOCATIONS ----------------
ITEMS.append(("Locations", "MOUNT KAILASH", loc(
    "MOUNT KAILASH", "the sacred abode of Shiva",
    location="MOUNT KAILASH, the sacred snow-covered pyramid-shaped peak, vast, silent and divine, with a majestic meditative mood",
    terrain="a near-symmetrical four-faced pyramid peak with vertical snow-filled grooves on its south face, a wide flat rocky meditation ledge with a large flat stone seat and a tiger-skin rug near the base, surrounded by lower jagged Himalayan ridges and a sea of clouds below",
    materials="dark gray granite, deep fresh snow, blue glacial ice, wind-blown powder snow",
    atmosphere="early dawn, a sea of clouds below the peak, soft pink-gold sunlight on the summit, cold blue shadows, light snow drifting in the wind, a faint divine glow around the summit",
    palette="snow white, steel blue, granite gray, soft pink-gold"),
    ["कैलाश को उसके असली पिरामिड जैसे आकार, बादलों के समुद्र और ध्यान वाली शिला के साथ बनाया गया है।",
     "AI कोई साधारण पहाड़ बना सकता है, या शिव की आकृति जोड़ सकता है।",
     "चोटी का पिरामिड आकार और ध्यान-शिला साफ़ दिखे, और कोई पात्र न हो।"]))

ITEMS.append(("Locations", "GANGA SAGAR OCEAN", loc(
    "GANGA SAGAR OCEAN", "the vast ocean where the river Ganga meets the sea, birthplace of Jalandhara",
    location="GANGA SAGAR OCEAN, the vast stormy meeting point of the holy Ganga river and the ocean, mysterious and powerful",
    terrain="open sea with large rolling waves, a visible line where muddy golden river water meets deep blue sea water, a distant low sandy shore with palm trees on one side",
    materials="churning dark-blue sea water, white foam, golden-brown river water, wet sand",
    atmosphere="dramatic storm clouds with a single break of golden light falling on the water, sea spray, distant lightning, a mystical glow beneath the waves",
    palette="deep ocean blue, storm gray, river gold, white foam"),
    ["गंगा का सुनहरा पानी और समुद्र का नीला पानी मिलते दिखाए गए हैं, ताकि जगह की पहचान बने।",
     "AI दोनों पानी के रंगों का फ़र्क मिटा सकता है।",
     "दोनों पानी के बीच की रेखा और रोशनी की किरण तीनों पैनलों में एक जैसी हो।"]))

ITEMS.append(("Locations", "JALANDHARA PALACE", loc(
    "JALANDHARA PALACE", "the grand Asura capital palace of Jalandhara by the sea",
    location="JALANDHARA PALACE, a colossal dark asura fortress-palace on a sea cliff, intimidating and opulent",
    terrain="massive dark stone walls and towers in Indian temple-fortress style with shikhara-like spires, a grand courtyard for armies, a vast pillared throne hall inside with a high gold throne on a stepped platform and fire braziers along the pillars, the ocean crashing below the cliffs",
    materials="black basalt, dark-gold plating, red silk banners, polished black stone floors, bronze fire braziers",
    atmosphere="dusk with a blood-orange sky, firelight inside the hall, smoke and embers, red ASURA BANNERs moving in the wind",
    palette="black, dark gold, blood red, ember orange"),
    ["महल को भारतीय मंदिर-किले की शैली में काले पत्थर और सुनहरे काम से बनाया गया है; ऊपर लाल असुर ध्वज लहराते हैं।",
     "AI यूरोपीय या गॉथिक किला बना सकता है।",
     "शिखर भारतीय शैली के हों, सिंहासन कक्ष अलग पैनल में दिखे, और कोई पात्र न हो।"]))

ITEMS.append(("Locations", "SWARGA", loc(
    "SWARGA", "the golden celestial city of Amaravati, kingdom of Indra",
    location="SWARGA, the celestial golden city of Amaravati floating above the clouds, majestic, bright and sacred",
    terrain="white marble and gold palaces with tall shikhara towers and golden domes, a huge main gate, a vast polished white courtyard large enough for armies, wide steps and colonnades, all built on clouds",
    materials="white marble, polished gold, pearl inlays, crystal water channels",
    atmosphere="bright warm golden sunlight, soft clouds drifting through the streets, light haze, a heavenly glow",
    palette="ivory white, rich gold, sky blue, soft cream"),
    ["स्वर्ग को सफ़ेद संगमरमर और सोने से बना, बादलों पर तैरता शहर दिखाया गया है, जिसमें सेनाओं के लिए बड़ा आँगन है।",
     "AI इसे आधुनिक फ़ैंटेसी शहर या ताज महल जैसा बना सकता है।",
     "स्थापत्य भारतीय शिखर शैली का हो और बड़ा आँगन साफ़ दिखे।"]))

ITEMS.append(("Locations", "DRONA MOUNTAIN", loc(
    "DRONA MOUNTAIN", "the sacred mountain of divine healing herbs",
    location="DRONA MOUNTAIN, a lush sacred Himalayan mountain covered with glowing healing herbs, peaceful and mystical",
    terrain="steep green slopes with terraces of dense herbs, mossy rocks, small waterfalls and mist-filled valleys, the herbs glowing softly",
    materials="green moss, wet dark rock, dense herb plants with small leaves, flowing streams",
    atmosphere="early morning mist, soft diffused light, tiny green-gold glowing particles floating around the herbs",
    palette="emerald green, misty gray, soft gold glow"),
    ["औषधि वाले पहाड़ को हरी, हल्की चमकती जड़ी-बूटियों और धुंध के साथ बनाया गया है।",
     "AI चमक को बहुत ज़्यादा neon बना सकता है।",
     "चमक हल्की और प्राकृतिक हो, और पहाड़ का आकार तीनों पैनलों में एक ही हो।"]))

ITEMS.append(("Locations", "KAILASH BATTLEFIELD", loc(
    "KAILASH BATTLEFIELD", "the rocky Himalayan valley below Mount Kailash where the final war is fought",
    location="KAILASH BATTLEFIELD, a vast rocky Himalayan valley below Mount Kailash, epic and ominous",
    terrain="a wide flat valley floor of gravel and boulders, scattered broken spears, shields and banners, jagged rocky ridges on both sides, the snow-covered pyramid peak of Mount Kailash visible in the far background, a shallow mountain lake at one edge",
    materials="gray gravel, dark granite boulders, dust, patches of snow, still lake water",
    atmosphere="a stormy sky with heavy dark clouds and distant lightning, dust and smoke drifting low, a shaft of light on the far peak",
    palette="storm gray, dust brown, cold blue, snow white"),
    ["अंतिम युद्ध के लिए कैलाश के नीचे की चट्टानी घाटी चुनी; पीछे चोटी दिखती है और किनारे पर झील है, जहाँ चक्र वाला दृश्य होगा।",
     "AI झील छोड़ सकता है या कैलाश का आकार बदल सकता है।",
     "पीछे कैलाश की पिरामिड चोटी और किनारे की झील दिखें, और मैदान में कोई पात्र न हो।"]))

ITEMS.append(("Locations", "VRINDA CHAMBER", loc(
    "VRINDA CHAMBER", "the private prayer chamber of Vrinda inside Jalandhara's palace",
    location="VRINDA CHAMBER, a calm sacred prayer room inside the palace, intimate and devotional",
    terrain="carved stone pillars, a raised tulsi plant altar in a decorated stone pot at the center, rows of brass oil lamps, a small window overlooking the sea, flower rangoli on the floor",
    materials="carved sandstone, polished brass lamps, fresh marigold and jasmine flowers, silk curtains",
    atmosphere="night, warm golden lamp light, gentle smoke from incense, moonlight through the window",
    palette="warm amber, maroon, brass gold, soft moon blue"),
    ["वृंदा के कक्ष में तुलसी की वेदी और दीपक रखे, क्योंकि वृंदा का संबंध तुलसी से माना जाता है।",
     "AI तुलसी का पौधा छोड़ सकता है या कमरे को आधुनिक बना सकता है।",
     "तुलसी की वेदी बीच में हो, और दीपक व खिड़की तीनों पैनलों में एक जैसे दिखें।"]))


def main():
    out = ["# Reference Sheet Image Prompts: Lord Shiva vs Jalandhara",
           "",
           "Ye prompts video ke **Prompt 3 (CHARACTER, PROP or LOCATION)** ke template se bane hain. "
           "Har code block ko ChatGPT mein **Create image** chunkar paste karo. Har image 16:9 ki hogi, jismein 3 panel honge.",
           "",
           "**Order:** pehle Characters, phir Groups, Props aur Locations. Image ka naam bilkul wahi rakhna jo yahan "
           "CAPITAL mein likha hai (jaise `SHIVA.png`), kyunki Muse mein upload karte waqt yahi naam use honge.",
           ""]
    current = None
    n = 0
    for section, name, prompt, notes in ITEMS:
        if section != current:
            out += [f"## {section}", ""]
            current = section
        n += 1
        out += [f"### {n}. {name}", "", "```", prompt, "```", "",
                f"- **Design:** {notes[0]}", f"- **AI galti kar sakta hai:** {notes[1]}",
                f"- **Check karo:** {notes[2]}", ""]
    out += ["---", f"Kul {n} reference sheets."]
    Path(__file__).resolve().parent.parent.joinpath("03_REFERENCE_SHEET_PROMPTS.md").write_text("\n".join(out) + "\n")
    print(n)


if __name__ == "__main__":
    main()
