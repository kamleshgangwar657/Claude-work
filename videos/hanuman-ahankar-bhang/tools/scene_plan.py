"""Phase 3 scene plan: per scene -> (title, sfx/mood, elements, [clip1 visual, clip2 visual]).
Visual of each clip matches that clip's narration line in 02_SCRIPT (rule: 100% match).
Elements = reference sheet names (upload order). Items marked * are described in prompt only."""

S = {}
def sc(n, title, sfx, el, c1, c2):
    S[f"S{n:02d}"] = (title, sfx, el, [c1, c2])

# HOOK
sc(1, "THE BLAZING GATE", "fire roar, thunder, deep drums; tense", ["DWARKA GATE", "SUDARSHAN CHAKRA", "HANUMAN"],
 "Wide low-angle shot of the colossal DWARKA GATE; the blazing SUDARSHAN CHAKRA spins in the archway surrounded by rings of fire; in front stands HANUMAN calm with joined palms; the chakra flares and a wall of fire blocks his path.",
 "The SUDARSHAN CHAKRA screams forward spitting fire at HANUMAN; sparks and heat waves fill the courtyard; close-up of Hanuman's calm vanara face as he slowly closes his eyes, unmoved.")
sc(2, "JAI SHRI RAM", "deep chant echo, rumble, choir; awe", ["DWARKA GATE", "HANUMAN", "SUDARSHAN CHAKRA"],
 "Hanuman's lips move in a whisper; golden light bursts from his chest; his body grows into a mountain-sized giant towering over the DWARKA GATE; the SUDARSHAN CHAKRA now looks like a tiny spark before him.",
 "Slow-motion close-up alternating between the spinning SUDARSHAN CHAKRA and the giant HANUMAN's calm eyes; then the frame freezes on both, glowing; mysterious smoke rolls across the gate.")
sc(3, "THREE PRIDES", "soft drums, rising strings; mystery", ["DWARKA RAJSABHA", "KRISHNA", "GARUDA", "SATYABHAMA", "SUDARSHAN CHAKRA"],
 "Inside the golden DWARKA RAJSABHA, KRISHNA sits smiling on his throne; quick reveals around him: GARUDA spreading golden wings proudly, SATYABHAMA admiring her jewels, the SUDARSHAN CHAKRA spinning above his finger.",
 "Wide cinematic shot: HANUMAN walks humbly down the long red carpet toward KRISHNA's throne; courtiers bow; golden light streams in from high windows; the camera rises above the hall.")
# CH1
sc(4, "DWARKA IN THE SEA", "ocean waves, temple bells, flute; majestic", ["DWARKA CITY"],
 "Aerial shot over the deep blue western sea at sunrise; DWARKA CITY rises from the water with golden domes and marble palaces; a faint shimmer of divine light over it as if freshly created.",
 "Slow glide over the golden kalash domes, jewelled walls and turquoise water around the city; the first rays of sun turn the whole city bright gold.")
sc(5, "THE DWARKADHISH", "chanting, bells, crowd murmur, flute; peaceful", ["DWARKA CITY", "DWARKA RAJSABHA", "KRISHNA"],
 "Streets of DWARKA CITY: priests chanting at a temple, bells swinging, smiling citizens with flowers, saffron flags moving in the sea breeze.",
 "Inside the DWARKA RAJSABHA, push-in to KRISHNA on the jewelled throne with peacock-feather crown, a gentle flute-like smile, golden lamps glowing around him.")
sc(6, "THE SEED", "soft wind, heartbeat, low drone; ominous", ["DWARKA RAJSABHA"],
 "Symbolic shot: a golden throne hall bathed in glory, then the camera dives to a dark corner of the marble floor where a tiny dark seed glows faintly among flower petals.",
 "Time-lapse: the dark seed sprouts a black vine that slowly spreads like smoke across the marble floor and up a pillar, its shadow covering the gold; the word-less symbol of ahankar.")
sc(7, "THREE COMPANIONS", "strings, wing flaps, chimes; intrigue", ["DWARKA RAJSABHA", "GARUDA", "SATYABHAMA", "SUDARSHAN CHAKRA"],
 "The black vine's shadow drifts toward three figures standing near Krishna's throne, seen in silhouette against golden light: a winged eagle-man, a queen, and a spinning fiery disc.",
 "Three quick portrait shots: GARUDA's wings blur with speed, SATYABHAMA's jewels sparkle as she looks in a hand mirror, the SUDARSHAN CHAKRA flares with fire; each looks proud.")
# CH2
sc(8, "PAKSHIRAJ", "court ambience, wing rustle; regal", ["DWARKA RAJSABHA", "KRISHNA", "GARUDA"],
 "Morning in the DWARKA RAJSABHA: KRISHNA seated on the throne; beside him stands GARUDA, golden wings folded, sharp beak, crown gleaming.",
 "GARUDA half-opens his huge golden wings, chest puffed out, speaking proudly to Krishna; courtiers glance at each other.")
sc(9, "FASTEST IN THREE WORLDS", "whoosh, wind, sitar; boastful", ["DWARKA RAJSABHA", "GARUDA", "KRISHNA", "SWARGA"],
 "As Garuda boasts, a vision shows GARUDA streaking across heaven, underworld caves and earth's oceans in a blink, leaving trails of golden light.",
 "Back in the hall, KRISHNA looks at Garuda with a soft amused smile and gently tilts his head, asking.")
sc(10, "NO EQUAL", "proud brass, then soft flute; irony", ["DWARKA RAJSABHA", "GARUDA", "KRISHNA"],
 "Low-angle shot: GARUDA spreads his wings wide, beak raised proudly, declaring no one in creation equals his speed.",
 "Close-up of KRISHNA silently smiling, his eyes shining with deep affection like a mother amused by her child's stubbornness.")
sc(11, "A LONG STORY", "wind, rewind whoosh; mystery", ["DWARKA RAJSABHA", "GARUDA"],
 "Close-up of GARUDA's golden eye; flashes of his past reflect in it: a giant egg, fire walls, a golden pot.",
 "The camera dives into Garuda's eye; the image dissolves into swirling cosmic clouds of the dawn of creation.")
# CH3
sc(12, "VINATA AND KADRU", "ashram birds, soft veena; ancient", ["*KASHYAPA ASHRAM", "*VINATA", "*KADRU"],
 "An ancient forest ashram: sage Kashyapa with his two wives, kind Vinata in pale yellow and cunning Kadru in dark green; behind Kadru coil many black serpents.",
 "On a cliff by the ocean, both queens point at a radiant white seven-headed horse, Uchchaihshravas, galloping on the waves; they argue about the colour of its tail.")
sc(13, "THE DECEPTION", "hiss, sinister drone; betrayal", ["*KADRU", "*NAGA SONS", "*VINATA"],
 "Kadru whispers to her black serpent sons; they slither onto the white horse's tail and wrap around it.",
 "From a distance the tail looks black; Vinata lowers her head in defeat and Kadru laughs; nearby a huge glowing golden egg cracks open and a radiant young GARUDA rises in blinding light; gods in the sky shield their eyes.")
sc(14, "THE PRICE OF FREEDOM", "sad flute, then tense drums", ["GARUDA", "*VINATA", "*NAGA SONS"],
 "GARUDA sees his mother Vinata carrying heavy water pots as a servant while serpents mock her; his eyes fill with anger and sorrow.",
 "Garuda faces the giant serpents; they laugh and point to the sky where a golden AMRIT KALASH glows, guarded by gods and ringed by walls of fire.")
sc(15, "STORMING HEAVEN", "storm wind, battle cries, fire; epic", ["GARUDA", "SWARGA", "DEVA ARMY"],
 "GARUDA flies so fast that storms trail behind; at SWARGA the DEVA ARMY raises shields; one beat of his wings blows the soldiers away like leaves.",
 "Garuda drinks a river in a great gulp and sprays it on the fire walls, flies through a spinning iron blade wheel, and grabs the golden amrit kalash.")
sc(16, "SUPARNA", "thunder, single feather fall; reverent", ["GARUDA", "INDRA", "VAJRA", "VISHNU"],
 "INDRA hurls his VAJRA; lightning strikes GARUDA without a scratch; Garuda calmly lets one golden feather fall; it drifts down in slow motion.",
 "VISHNU appears in golden light; GARUDA bows; Vishnu blesses him and Garuda becomes his mount, flying with Vishnu on his back above the clouds.")
# CH4
sc(17, "SATYABHAMA ARRIVES", "anklet bells, shehnai; grace", ["DWARKA RAJSABHA", "SATYABHAMA", "KRISHNA"],
 "Back in the DWARKA RAJSABHA: ankle bells ring; SATYABHAMA enters in full solah shringar, courtiers turning to look.",
 "SATYABHAMA glides up to the throne, smiling at KRISHNA, glancing teasingly at GARUDA.")
sc(18, "PRAISE AND PRIDE", "soft sitar, chime; vanity", ["DWARKA RAJSABHA", "GARUDA", "SATYABHAMA"],
 "GARUDA bows his head and gestures toward SATYABHAMA, praising her beauty.",
 "Close-up of SATYABHAMA: her eyes glow with pride, she touches her diamond necklace and lifts her chin, smiling.")
sc(19, "THE SYAMANTAK GEM", "divine hum, cave echo, fight; wonder", ["*SATRAJIT", "KRISHNA", "*JAMBAVAN"],
 "A royal palace: King Satrajit, Satyabhama's father, holds up the radiant red-gold Syamantak gem given by the Sun god; it shines like a small sun and golden coins pour from its light into a chest.",
 "The gem's pedestal stands empty and people point toward Krishna's palace; then in a dark forest cave KRISHNA wrestles the giant bear-king Jambavan and walks out holding the glowing gem.")
sc(20, "THE PROUD QUEEN", "shehnai, then soft drum; pride", ["*SATRAJIT", "KRISHNA", "SATYABHAMA"],
 "Ashamed Satrajit bows with joined hands and offers his daughter SATYABHAMA; wedding garlands are exchanged with KRISHNA in a golden palace.",
 "SATYABHAMA, now queen of Dwarka, stands on a palace balcony; she lifts a golden bow from a stand, her eyes fierce, hinting at a warrior side.")
# CH5
sc(21, "NARAKASURA", "dark drums, chains, conch; menace", ["*NARAKASURA", "ASURA ARMY", "KRISHNA", "SATYABHAMA", "GARUDA"],
 "A dark fortress city: the demon king Narakasura on an iron throne with ASURA ARMY guards, holding the stolen divine earrings of Aditi; thousands of captive princesses behind bars.",
 "KRISHNA rides out on GARUDA, and SATYABHAMA sits beside him holding a golden bow, determined; they soar into the sky.")
sc(22, "VICTORY", "arrows, battle, then bells and diyas; triumph", ["KRISHNA", "SATYABHAMA", "GARUDA", "ASURA ARMY", "*NARAKASURA"],
 "Aerial battle over Pragjyotishpur: SATYABHAMA's arrows rain on the ASURA ARMY, pushing them back; KRISHNA fights beside her on GARUDA.",
 "A flash of light ends Narakasura; prison gates open and the freed princesses walk out; then rows of diyas glow on temple steps for Narak Chaturdashi.")
sc(23, "THE PARIJAT TREE", "heavenly chimes, wind, clash; enchanting", ["NANDAN VAN", "SATYABHAMA", "KRISHNA", "INDRA", "DEVA ARMY"],
 "In NANDAN VAN, SATYABHAMA gasps at the glowing Parijat tree with golden-orange flowers, petals floating around her; KRISHNA beside her.",
 "She points at the tree; INDRA raises his hand to refuse; DEVA ARMY guards step forward; KRISHNA lifts the whole tree in a sphere of divine light and carries it away.")
sc(24, "PARIJAT IN DWARKA", "soft strings, birdsong; pride", ["SATYABHAMA CHAMBER", "SATYABHAMA"],
 "The Parijat tree now glows in the courtyard outside SATYABHAMA CHAMBER; maids gather its golden flowers.",
 "SATYABHAMA stands beneath the tree, golden petals falling on her jewels; she admires her reflection with a proud smile.")
# CH6
sc(25, "THE BLAZE", "rising hum, crackle; power", ["DWARKA RAJSABHA", "SUDARSHAN CHAKRA", "KRISHNA"],
 "Back in the DWARKA RAJSABHA a sudden blinding light fills the hall; a deep spinning hum echoes off the pillars.",
 "The blazing SUDARSHAN CHAKRA appears beside KRISHNA's finger, its thousand spokes flashing like lightning, rings of fire circling it.")
sc(26, "THE CHAKRA SPEAKS", "deep resonant hum, fire; arrogance", ["DWARKA RAJSABHA", "SUDARSHAN CHAKRA", "KRISHNA", "GARUDA", "SATYABHAMA"],
 "The SUDARSHAN CHAKRA spins faster as it speaks; the oil lamps in the hall tremble and bend toward it.",
 "The chakra flares proudly before KRISHNA's throne, as if no other weapon is needed; GARUDA and SATYABHAMA look on.")
sc(27, "THE FEARED POWER", "explosion, crowd gasp; awe", ["SUDARSHAN CHAKRA", "ASURA ARMY", "*SHISHUPALA"],
 "A vision: on a dark battlefield the SUDARSHAN CHAKRA cuts through the glowing divine weapons of the ASURA ARMY and they crumble into ash.",
 "A vision of a royal assembly: proud King Shishupala shouting insults; the SUDARSHAN CHAKRA flies across the sabha in a blinding flash, no gore; the assembly freezes in awe.")
sc(28, "NEVER RETURNS EMPTY", "low drone, dive whoosh; mystery", ["SUDARSHAN CHAKRA", "SWARGA"],
 "The SUDARSHAN CHAKRA spinning above the clouds of SWARGA; radiant gods lower their eyes before its brilliance.",
 "Close-up of the chakra's fiery core; the camera dives into its centre and the light dissolves into a snowy mountain dawn.")
# CH7
sc(29, "VISHNU AT KAILASH", "Om chant, wind; devotion", ["VISHNU", "MOUNT KAILASH"],
 "At MOUNT KAILASH, VISHNU sits in deep meditation before a Shiva lingam in the snow.",
 "Vishnu offers lotus after lotus from a basket heaped with a thousand pink lotuses onto the lingam, chanting with each.")
sc(30, "ONE LOTUS MISSING", "single bell, silence; suspense", ["VISHNU", "SHIVA", "MOUNT KAILASH"],
 "SHIVA, unseen behind a rock, smiles and lifts one lotus away; VISHNU reaches into the basket and finds it empty, pausing.",
 "Close-up of VISHNU's calm face; he touches near his lotus-like eye and slowly raises his hand toward it, ready to offer it.")
sc(31, "SHIVA'S GIFT", "choir swell, chakra hum; blessing", ["VISHNU", "SHIVA", "SUDARSHAN CHAKRA", "MOUNT KAILASH"],
 "SHIVA appears in a burst of light and holds Vishnu's hand, stopping him; Shiva's eyes are moist with emotion.",
 "SHIVA raises his palm and the blazing SUDARSHAN CHAKRA appears spinning above it; he gives it to VISHNU, who receives it on his finger.")
sc(32, "BORN OF DEVOTION", "soft strings; reflective", ["VISHNU", "SUDARSHAN CHAKRA", "DWARKA RAJSABHA", "KRISHNA"],
 "The SUDARSHAN CHAKRA spins on VISHNU's finger, glowing with pure light, as divine forms of his avatars flicker behind him.",
 "Dissolve back to the DWARKA RAJSABHA: the chakra flaring proudly beside KRISHNA, who silently watches.")
# CH8
sc(33, "KRISHNA SEES", "flute, heartbeat; insight", ["DWARKA RAJSABHA", "KRISHNA", "GARUDA", "SATYABHAMA", "SUDARSHAN CHAKRA"],
 "KRISHNA looks slowly from GARUDA, to SATYABHAMA, to the SUDARSHAN CHAKRA; each glows with a faint dark aura of pride.",
 "Close-up of KRISHNA: a knowing, compassionate look; a faint golden light glows in his palm.")
sc(34, "THE LEELA", "flute melody, chimes; playful", ["DWARKA RAJSABHA", "KRISHNA"],
 "KRISHNA leans back with a gentle smile, saying nothing to the three, his fingers playing with his flute.",
 "He looks out of a high window toward the far north; the clouds outside swirl into a golden spiral, as if time from another age is opening.")
sc(35, "THE TRETA DEVOTEE", "conch, epic choir; purpose", ["HANUMAN", "DWARKA RAJSABHA", "KRISHNA", "GARUDA"],
 "Vision: HANUMAN leaping across the ocean, a city burning far below, then lifting a whole mountain into the sky, always humble.",
 "In the hall KRISHNA calls GARUDA close and gives a command, pointing north toward the Himalayas.")
sc(36, "GARUDA'S DOUBT", "sitar, wing spread; ego", ["DWARKA RAJSABHA", "KRISHNA", "GARUDA"],
 "GARUDA listens; a flicker of disbelief crosses his eagle face as he imagines a mere monkey.",
 "Garuda bows with a proud smile, spreads his wings in the hall and promises to bring him back in a blink.")
# CH9
sc(37, "THE FLIGHT", "huge whoosh, wind; speed", ["DWARKA CITY", "GARUDA"],
 "GARUDA bursts out of the palace over the golden domes of DWARKA CITY and shoots into the sky like a golden arrow.",
 "Hyper-speed flight: rivers, forests and plains streak past below; air ripples around his wings.")
sc(38, "THE HIMALAYAS", "wind, distant chant; awe", ["GARUDA", "GANDHAMADAN PARVAT"],
 "Above the clouds GARUDA smirks proudly as he flies.",
 "Snowy Himalayan peaks appear, and between them the green, mist-wrapped GANDHAMADAN PARVAT rises, calm and sacred.")
sc(39, "THE SACRED MOUNTAIN", "birdsong, soft Ram chant; peace", ["GANDHAMADAN PARVAT", "*BHIMA"],
 "Slow drift over the deodar forests of GANDHAMADAN PARVAT in morning mist; golden sunrays through clouds.",
 "A memory-vision on a forest path: mighty Bhima straining with both hands to lift an old monkey's tail lying across the path, unable to move it.")
sc(40, "HANUMAN IN DHYANA", "Ram chant echo, wind; divine", ["GANDHAMADAN PARVAT", "HANUMAN"],
 "On the summit rock HANUMAN sits in meditation, eyes closed, his golden gada resting beside him.",
 "Close-up: his lips gently move; soft golden light around him; mist and leaves seem to move with the chant of Ram.")
# CH10
sc(41, "GARUDA LANDS", "wing gust, leaves; impact", ["GANDHAMADAN PARVAT", "GARUDA", "HANUMAN"],
 "GARUDA swoops down and lands near the rock; the gust bends trees and sends leaves flying.",
 "HANUMAN remains still in meditation; GARUDA calls out loudly, wings half-spread.")
sc(42, "RAM HAS CALLED", "joyful flute; devotion", ["GANDHAMADAN PARVAT", "HANUMAN", "GARUDA"],
 "Hearing Ram's name, HANUMAN's eyes open and his face blooms with joy; he joins his palms and agrees.",
 "GARUDA looks Hanuman up and down, noticing grey in his fur; a doubtful, pitying look.")
sc(43, "THE OFFER", "soft sitar; ego vs humility", ["GANDHAMADAN PARVAT", "GARUDA", "HANUMAN"],
 "GARUDA turns and lowers his back and wings, offering a ride with a condescending smile.",
 "HANUMAN smiles humbly and politely declines, gesturing for Garuda to go ahead.")
sc(44, "DO YOU KNOW WHO I AM", "tense strings; pride", ["GANDHAMADAN PARVAT", "GARUDA", "HANUMAN"],
 "GARUDA's brows tighten; he leans in, feathers bristling, offended.",
 "HANUMAN bows respectfully, perfectly calm.")
sc(45, "THE EMPTY ROCK", "thunderclap whoosh, silence; twist", ["GANDHAMADAN PARVAT", "GARUDA"],
 "GARUDA laughs and launches into the sky like lightning, a blur of gold.",
 "High above, Garuda glances back: the meditation rock on GANDHAMADAN PARVAT is empty; he smiles smugly.")
# CH11
sc(46, "ONE PRAYER", "soft chant, hush; divine", ["GANDHAMADAN PARVAT", "HANUMAN"],
 "Moments earlier on the rock: HANUMAN closes his eyes, joins his palms and remembers his Lord.",
 "A golden glow surrounds him and he vanishes in a streak of light; the air bends in a ripple as if time and distance shrink.")
sc(47, "GARUDA ARRIVES", "heavy breathing, wing flaps; shock", ["DWARKA CITY", "DWARKA RAJSABHA", "GARUDA"],
 "GARUDA, drenched in sweat, lands at the palace in DWARKA CITY and strides proudly toward the hall.",
 "He enters the DWARKA RAJSABHA; his eyes turn to the throne and he freezes in shock.")
sc(48, "ALREADY THERE", "flute, gentle laugh; irony", ["DWARKA RAJSABHA", "HANUMAN", "KRISHNA", "GARUDA"],
 "HANUMAN sits peacefully at KRISHNA's feet near the throne, as if he had been there for a long time.",
 "Close-up of GARUDA: eyes wide, beak half-open, stammering, utterly confused.")
sc(49, "THE QUESTION", "soft flute, then suspense drone", ["DWARKA RAJSABHA", "KRISHNA", "GARUDA", "DWARKA GATE"],
 "KRISHNA smiles sweetly and asks Garuda why he is late; Garuda lowers his head in silence.",
 "Garuda looks toward the hall's entrance; a vision of the DWARKA GATE with a fiery chakra-light guarding it; question in his eyes.")
# CH12
sc(50, "REWIND", "rewind whoosh, ticking; flashback", ["DWARKA GATE", "HANUMAN", "GARUDA"],
 "A time-rewind effect: clouds and light flow backward; GARUDA is seen still flying far in the sky.",
 "A golden streak lands in front of the colossal DWARKA GATE; HANUMAN stands there in normal size.")
sc(51, "STOPPED AT THE GATE", "waves, flash; confrontation", ["DWARKA GATE", "HANUMAN", "SUDARSHAN DVARPAL"],
 "HANUMAN bows to the gate and steps forward; a blinding light bursts in the middle of the gateway.",
 "From the light emerges the SUDARSHAN DVARPAL in golden armour with fiery eyes and a spinning disc of light behind his head, spear raised, blocking the way.")
sc(52, "THE GUARD", "deep hum; pride", ["DWARKA GATE", "HANUMAN", "SUDARSHAN DVARPAL"],
 "Close-up of the SUDARSHAN DVARPAL, the disc of light spinning behind him; HANUMAN calmly asks with an open palm.",
 "The SUDARSHAN DVARPAL lifts his chin arrogantly and plants his spear, gesturing at the palace behind him.")
sc(53, "HUMBLE REQUEST", "soft flute vs harsh drum; contrast", ["DWARKA GATE", "HANUMAN", "SUDARSHAN DVARPAL"],
 "HANUMAN joins his hands humbly, explaining he has come only for darshan.",
 "The SUDARSHAN DVARPAL sneers and waves him away dismissively; the disc behind his head spins faster.")
sc(54, "THE MISTAKE", "low rumble; foreboding", ["DWARKA GATE", "HANUMAN", "SUDARSHAN DVARPAL"],
 "Close-up: a deep calm smile appears on HANUMAN's face.",
 "The guard's eyes flare; storm clouds gather above the DWARKA GATE; tension builds.")
# CH13
sc(55, "TRUE FORM", "fire roar, thunder; terror", ["DWARKA GATE", "SUDARSHAN CHAKRA", "HANUMAN"],
 "The guard dissolves into light and the giant SUDARSHAN CHAKRA appears in its true form, surrounded by a thousand rings of fire.",
 "It spins so fast that thunder cracks the sky; the gate's stones glow red-hot and the ground cracks.")
sc(56, "RAIN OF FIRE", "explosions, roar; climax", ["DWARKA GATE", "SUDARSHAN CHAKRA", "HANUMAN"],
 "The chakra unleashes torrents of fire at HANUMAN, like countless suns falling on his chest.",
 "Through the flames HANUMAN stands unharmed and calm; a faint glowing image of Rudra appears behind him.")
sc(57, "JAI SHRI RAM", "deep chant, rumble, choir; awe", ["DWARKA GATE", "HANUMAN"],
 "Close-up: HANUMAN closes his eyes and whispers; golden light bursts from his heart.",
 "HANUMAN grows enormous, as big as a mountain, towering over the DWARKA GATE, arms like iron pillars.")
sc(58, "A SPARK BEFORE A MOUNTAIN", "massive impact, earth shake", ["DWARKA GATE", "HANUMAN", "SUDARSHAN CHAKRA"],
 "Wide shot: the SUDARSHAN CHAKRA is now a tiny spark in front of the giant HANUMAN's chest.",
 "The chakra makes a final terrible strike at Hanuman's heart; the ground quakes and the sky trembles.")
sc(59, "SWALLOWED", "whoosh, gulp, silence, flute; wonder", ["DWARKA GATE", "HANUMAN", "SUDARSHAN CHAKRA"],
 "The giant HANUMAN gently catches the spinning chakra with one hand, stopping it in mid-air.",
 "He opens his mouth and places the blazing chakra inside; the fire vanishes; he shrinks back to normal size and walks calmly through the gate.")
# CH14
sc(60, "THE NEWS", "maids chatter, anklets; anticipation", ["SATYABHAMA CHAMBER", "SATYABHAMA"],
 "In SATYABHAMA CHAMBER a maid bows and gives the news; SATYABHAMA looks up, interested.",
 "Satyabhama turns to her mirror with a proud, determined smile.")
sc(61, "THE SHRINGAR", "jewellery clinks, shehnai; vanity", ["SATYABHAMA CHAMBER", "SATYABHAMA"],
 "Maids hurry with chests of diamonds, pearls and gold; they adorn SATYABHAMA from head to toe and tuck golden Parijat flowers in her braid.",
 "Before the gold mirror SATYABHAMA admires herself, turning her face, her pride growing with each ornament.")
sc(62, "BESIDE THE THRONE", "court ambience; pride", ["DWARKA RAJSABHA", "SATYABHAMA", "KRISHNA"],
 "SATYABHAMA enters the DWARKA RAJSABHA dazzling and sits on the ornate throne right beside KRISHNA.",
 "She leans toward Krishna proudly, asking about her beauty; he simply listens.")
sc(63, "HE ENTERS", "flute, distant Ram chant; anticipation", ["DWARKA RAJSABHA", "KRISHNA", "HANUMAN"],
 "Close-up of KRISHNA smiling to himself, a playful sparkle in his eyes.",
 "At the great doors of the hall a radiant figure appears: HANUMAN steps in; courtiers turn.")
# CH15
sc(64, "HE SEES RAM", "choir swell, bells; divine", ["DWARKA RAJSABHA", "HANUMAN", "KRISHNA", "RAMA"],
 "HANUMAN stops mid-step, eyes wide, staring at the throne.",
 "On the throne Krishna's form shimmers and becomes RAMA holding his golden bow, as seen through Hanuman's eyes.")
sc(65, "THE EMBRACE", "emotional strings; love", ["DWARKA RAJSABHA", "HANUMAN", "KRISHNA"],
 "Tears stream down HANUMAN's face; he runs to the throne and falls at his Lord's feet.",
 "KRISHNA lifts him and embraces him lovingly; soft golden light wraps both of them.")
sc(66, "WHAT DID YOU BRING", "playful flute; tease", ["DWARKA RAJSABHA", "KRISHNA", "HANUMAN", "SUDARSHAN CHAKRA"],
 "KRISHNA notices Hanuman's puffed cheeks and smiles playfully, asking about the gate.",
 "HANUMAN bows, opens his mouth and gently takes out the glowing SUDARSHAN CHAKRA, placing it on his palm.")
sc(67, "THE CHAKRA RETURNED", "gasps, soft hum; humbled", ["DWARKA RAJSABHA", "HANUMAN", "KRISHNA", "SUDARSHAN CHAKRA"],
 "HANUMAN places the chakra respectfully at KRISHNA's feet with joined hands, apologizing.",
 "The whole hall is stunned; the chakra, now dim and quiet, floats up and settles on Krishna's finger.")
sc(68, "TWO PRIDES FALL", "soft drum; turning point", ["DWARKA RAJSABHA", "GARUDA", "SATYABHAMA"],
 "In a corner GARUDA watches, understanding dawning on his face.",
 "All eyes slowly turn toward the throne where SATYABHAMA sits.")
# CH16
sc(69, "WAITING FOR PRAISE", "anklet, silence; tension", ["DWARKA RAJSABHA", "SATYABHAMA", "HANUMAN", "KRISHNA"],
 "SATYABHAMA sits upright, eagerly waiting for Hanuman's praise.",
 "HANUMAN looks at her, glances around in confusion, then turns innocently to KRISHNA.")
sc(70, "WHERE IS SITA", "single sitar note; shock", ["DWARKA RAJSABHA", "HANUMAN", "KRISHNA", "SATYABHAMA"],
 "HANUMAN, palms joined, asks KRISHNA where Mother Sita is.",
 "Hanuman gestures innocently toward SATYABHAMA, asking who this maid is; courtiers gasp.")
sc(71, "SHATTERED", "crack sound, silence; humiliation", ["DWARKA RAJSABHA", "SATYABHAMA"],
 "Close-up: SATYABHAMA's smile vanishes; her face goes pale as if lightning struck her pride.",
 "She looks down at her heavy jewels and gripping hands; her reflection in a gold pillar looks small.")
sc(72, "RUKMINI", "soft flute; grace", ["DWARKA RAJSABHA", "KRISHNA", "RUKMINI"],
 "KRISHNA smiles and looks across the hall to where RUKMINI sits simply, without ornaments.",
 "At Krishna's sign RUKMINI walks forward; she glows softly and appears as Mother Sita, serene and compassionate.")
sc(73, "MATA", "choir, emotional strings; reverence", ["DWARKA RAJSABHA", "HANUMAN", "RUKMINI", "SATYABHAMA"],
 "HANUMAN bows at RUKMINI's feet calling her mother; SATYABHAMA watches, realizing the truth.",
 "Wide shot of the silent hall: everyone still, golden light streaming down.")
# CH17
sc(74, "GARUDA BOWS", "soft strings; repentance", ["DWARKA RAJSABHA", "GARUDA", "HANUMAN"],
 "GARUDA steps forward with tears in his eyes, folds his wings and bows his head before HANUMAN.",
 "Close-up of GARUDA confessing, ashamed; the hall listens.")
sc(75, "HANUMAN'S HUMILITY", "warm flute; love", ["DWARKA RAJSABHA", "HANUMAN", "GARUDA"],
 "HANUMAN quickly steps forward and lifts GARUDA up by his shoulders with respect.",
 "Hanuman points upward to the Lord with a humble smile; Garuda's eyes fill with tears again.")
sc(76, "THE CHAKRA'S LESSON", "calm hum; peace", ["DWARKA RAJSABHA", "SUDARSHAN CHAKRA", "HANUMAN", "KRISHNA"],
 "The SUDARSHAN CHAKRA floats forward, its fire now soft and calm, dipping like a bow before HANUMAN.",
 "The chakra glows gently and circles protectively around KRISHNA, power now in service of dharma.")
sc(77, "SATYABHAMA'S APOLOGY", "soft tanpura; repentance", ["DWARKA RAJSABHA", "SATYABHAMA", "HANUMAN", "RUKMINI"],
 "SATYABHAMA rises, eyes lowered, and joins her hands before HANUMAN.",
 "She removes one heavy necklace and holds it, looking at RUKMINI with new respect.")
sc(78, "THE TEACHING", "tanpura, flute; wisdom", ["DWARKA RAJSABHA", "HANUMAN", "GARUDA", "SATYABHAMA"],
 "HANUMAN speaks gently to all three, his hand on his heart.",
 "Three golden lights glow above GARUDA, SATYABHAMA and the chakra; dark smoke of pride rises from them and fades away.")
# CH18
sc(79, "KRISHNA RISES", "flute theme; fulfilment", ["DWARKA RAJSABHA", "KRISHNA", "HANUMAN"],
 "KRISHNA rises from his throne smiling and places a hand on HANUMAN's shoulder.",
 "Close two-shot: Krishna asks Hanuman his greatest strength, eyes full of love.")
sc(80, "THE ANSWER", "Ram chant, choir; profound", ["DWARKA RAJSABHA", "HANUMAN", "RAMA"],
 "HANUMAN closes his eyes, hands on his heart, answering calmly.",
 "Inside Hanuman's heart a glowing image of RAMA appears; golden light spreads from his chest.")
sc(81, "THE BLESSING", "choir swell; blessing", ["DWARKA RAJSABHA", "KRISHNA", "HANUMAN"],
 "KRISHNA's eyes shine with love as he speaks; everyone in the hall bows.",
 "Krishna raises his hand in blessing over HANUMAN; flower petals fall from the ceiling.")
sc(82, "RETURN TO GANDHAMADAN", "Jai Shri Ram chants, wind; joy", ["DWARKA CITY", "HANUMAN", "GARUDA", "SATYABHAMA"],
 "HANUMAN bows a final time and flies off over DWARKA CITY toward the Himalayas; the sky glows.",
 "GARUDA and SATYABHAMA stand on the palace balcony with the glowing chakra above, watching him disappear.")
sc(83, "OUR LIVES", "soft santoor; reflection", ["*SYMBOLIC FIGURES"],
 "Symbolic visuals in ancient Indian style: a merchant counting gold coins with pride, a scholar puffed up among scrolls, a woman admiring herself in a mirror.",
 "Their proud reflections slowly morph into the images of GARUDA, SATYABHAMA and the SUDARSHAN CHAKRA, then fade into smoke.")
sc(84, "SURRENDER", "bells, soft chant; peace", ["HANUMAN", "*DEVOTEE"],
 "A devotee in a temple offers flowers and a diya before an idol of HANUMAN, bowing humbly.",
 "Symbolic: dark smoke leaves the devotee's chest and golden light enters it; the diya flame grows bright.")
sc(85, "JAI SHRI RAM", "devotional chant, bells; closing", ["HANUMAN", "KRISHNA", "GARUDA", "SATYABHAMA", "SUDARSHAN CHAKRA"],
 "Three glowing panels in the sky: GARUDA's wings, SATYABHAMA's jewels and the SUDARSHAN CHAKRA's fire, side by side, inviting a choice.",
 "Final wide shot: KRISHNA's blessing hand and HANUMAN's folded hands in a golden sky over Dwarka and the Himalayas; slow fade.")
