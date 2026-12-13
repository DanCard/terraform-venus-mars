# Video & Narration Script: **"GRAVITY IS FREE"** *(What If We Built a Too-Hot Mars?)*

> **Format:** `~92s` (`1080p 24fps`, `16:9`) off-topic hard-sci-fi comedy-explainer bonus episode for *THE LONG GARDEN*.
> **Source Episode:** [what-if-hot-mars-neon.md](what-if-hot-mars-neon.md) · **Physics:** [hot_mars_neon.py](../scripts/hot_mars_neon.py) & [hot-mars-analysis-neon.md](../hot-mars-analysis-neon.md).
> **Canon Compliance:** `YEAR +N` epoch banners, `20%`-opaque slowly drifting `"© Daniel Cardenas"` watermark on all clips (`"© 2026 Daniel Cardenas · All rights reserved"` on text cards), static `50%`-opaque copyright on closing card, timestamped output in `neon/out/` (never overwrite).

---

## Voice Cast (`edge-tts` Multi-Voice Setup)

| Character | `edge-tts` Voice | Rate / Pitch | Delivery |
| :--- | :--- | :---: | :--- |
| **THE STEWARD** | `en-US-EmmaMultilingualNeural` | `+0%` / `+8Hz` | Calm, warm, razor-dry deadpan AI (matches main trailer) |
| **SENATOR VANCE** | `en-US-AndrewMultilingualNeural` | `+6%` / `-3Hz` | Loud, overconfident budget-cutter → deflated squeak at the end |
| **@QUENCHKING** | `en-US-BrianMultilingualNeural` | `+12%` / `+4Hz` | Manic livestreaming billionaire speedrunner |

---

## Audio & Music Arc
- **0:00–0:13 (Setup):** Crisp chamber room tone + warm minimal synth pulse (curious, documentary feel).
- **0:13–0:58 (Escalation):** Deep rhythmic sci-fi percussion + comedic deadpan pauses on every "Problem 1 / 2 / 3" drop; harsh plasma detonation boom (`Shot 4`), bright solar shimmer & single confused owl hoot (`Shot 6`).
- **0:58–1:14 (Steam Disaster):** Rising kettle-whistle sub-bass → massive supersonic steam roar + rapid digital odometer clicks (`5,950 → 1,427,640 YR`).
- **1:14–1:32 (Resolution):** Sudden record-scratch silence back in Geneva → warm triumphant *Long Garden* D-minor chord swelling over **The Ring** hero shot → gentle single piano note on the punchline.

---

## Shot-by-Shot Script & Production Breakdown (13 Shots, ~92s)

| # | Clip ID | Time | Banner / HUD Overlay | Narration & SFX | Visual & Asset Plan |
| :-: | :--- | :---: | :--- | :--- | :--- |
| **1** | `card_open` | `0:00–0:05` (`5.0s`) | Center card: `WHAT IF WE SKIPPED THE RING?` / *`THE LONG GARDEN · BONUS EPISODE`* | **STEWARD:** *"In our story, an orbital Ring catches every moon rock gently before lowering it to Mars. One question: what if we didn't?"* | Text card (`20%` drifting copyright). Subtle warm starfield fade-in. |
| **2** | `hm_01` *(new)* | `0:05–0:13` (`8.0s`) | `EARTH ASSEMBLY · YEAR +401` | **VANCE:** *"Mars is empty! Why build a ring thirty-one times the planet's size? Gravity is free — just drop the rocks!"*<br>**STEWARD:** *"Logged. Running simulation."*<br>*SFX: Holo-swipe delete chime, dome lights thump off.* | Vaulted Geneva Assembly chamber. Senator Vance swipes a glowing stylus through a holographic Mars, deleting its orange Ring. |
| **3** | `hm_02` *(new)* | `0:13–0:20` (`7.0s`) | `MARS APPROACH · YEAR +402`<br>HUD: `MERCURY ROCK: 45 KM/S · 62× MARS ESCAPE ENERGY` | **STEWARD:** *"Problem one. Mercury's iron rock arrives head-on at forty-five kilometers a second — sixty-two times Mars's escape energy."*<br>*SFX: Rising Doppler hypervelocity shriek.* | Bare, Ring-less red Mars in starry black space. Incandescent iron-rock needles scream straight toward Mars's nightside. |
| **4** | `hm_03` *(new)* | `0:20–0:28` (`8.0s`) | `ACIDALIA PLANITIA · YEAR +402`<br>HUD: `DELIVERED: +1.0 Mt  \|  EJECTA LOST: -1.4 Mt` | **STEWARD:** *"Instead of growing Mars, shockwaves blast molten crust straight back into space — shrinking the planet and flinging debris toward Earth."*<br>*SFX: Colossal silent-space sub-bass flash + sad trombone telemetry ping.* | Blinding blue-white hypervelocity impact on Mars's dark limb; a towering plume of molten rock explodes outward above escape speed, scattering glowing embers toward distant blue Earth. |
| **5** | `hm_04` *(new)* | `0:28–0:36` (`8.0s`) | `MARS · YEAR +550`<br>HUD: `SURFACE: 4,358 K  ·  BOILING ROCK: ~2,800 K` | **STEWARD:** *"Problem two. Ten billion tonnes a second dumps three point five sextillion watts into the ground. Mars hits four thousand three hundred and fifty-eight Kelvin — hotter than boiling rock."*<br>*SFX: Deep roaring solar furnace hum.* | Orbital pull-back revealing Mars transformed into a blazing orange-white dwarf star wrapped in churning glowing silicate-vapor clouds. |
| **6** | `hm_05` *(new)* | `0:36–0:44` (`8.0s`) | `EARTH (2:00 AM) · YEAR +550`<br>HUD: `NIGHT SKY: 90× BRIGHTER THAN THE FULL MOON` | **STEWARD:** *"From Earth, Mars shines ninety times brighter than the Full Moon. Midnight turns orange. Owls file complaints."*<br>**VANCE:** *"Hey — free street lighting!"*<br>*SFX: City midnight murmur, single bewildered owl hoot.* | Futuristic coastal rooftop café at 2:00 AM under an eerie bright apricot sky. A needle-bright orange star casts crisp shadows across diners wearing midnight UV sunglasses; a wide-eyed owl sits on the rail. |
| **7** | `hm_06` *(new)* | `0:44–0:51` (`7.0s`) | `MARS · YEAR +1,401`<br>HUD: `BARE MAGMA T⁴ FREEZE: ~360 YR` / `CALM CRUST (780 m): ~6,000 YR` | **STEWARD:** *"Problem three. Even after bare lava freezes, growing a calm crust thick enough to seal the magma takes up to six thousand years."*<br>*SFX: Low tectonic lava rumble.* | Bombardment over. Mars glows as a slow-churning global magma ocean laced with dark cooling tectonic veins. |
| **8** | `hm_07` *(new)* | `0:51–0:58` (`7.0s`) | `MARS ORBIT · YEAR +1,401`<br>HUD: `LIVE STREAM · @QUENCHKING · 4.1B VIEWERS` | **@QUENCHKING:** *"Six thousand years?! Too slow! Watch this, chat — speedrunning terraforming!"*<br>**STEWARD:** *"Please do not press the red button."*<br>*SFX: Yacht thruster whoosh, giant ice-bay doors clank open.* | Flashy chrome-and-gold billionaire ice-yacht swoops recklessly over molten Mars, dumping a colossal sparkling waterfall of Snowbank ice onto the lava. |
| **9** | `hm_08` *(new)* | `0:58–1:06` (`8.0s`) | `SIMPSON-NAKAJIMA LOCK · YEAR +1,401`<br>HUD counter: `5,950 YR → 1,427,640 YR` (`280 W/M² CAP`) | **STEWARD:** *"Water flashes into a runaway steam blanket that traps the planet's heat — stretching cool-down to one point four million years."*<br>*SFX: Massive steam eruption + rapid ticking odometer.* | Supersonic blinding-white superheated steam clouds explode across the glowing magma hemisphere, sealing Mars inside an opaque white sauna shroud. |
| **10** | `hm_09` *(new or `hm_01` alt)* | `1:06–1:12` (`6.0s`) | `EARTH ASSEMBLY · YEAR +401` | **VANCE (quiet, humbled):** *"…Approved. Build the Ring. Make the radiators big."*<br>*SFX: Lights snap on, dead silence, crisp green approval chime.* | Back in Geneva. Pale-faced Senator Vance stares at the hologram, taps a glowing green vote button, and the orange Ring snaps proudly back around Mars. |
| **11** | `clip_05_h3.mp4` *(REUSE!)* | `1:12–1:20` (`8.0s`) | `THE RING · YEAR +980` | **STEWARD:** *"And that is why the Ring catches every stone in orbit — keeping Mars cool, whole, and ready for oceans by Year fifteen hundred."*<br>*SFX: Warm triumphant *Long Garden* chord + clean electromagnetic catcher thumps.* | **Existing hero clip** (`neon/clips/clip_05_h3.mp4`): Mars's orbital reverse-railgun catching slugs cleanly in blue plasma arcs as `1,500 K` radiators glow and space elevators lower rock cold. |
| **12** | `card_punch` | `1:20–1:26` (`6.0s`) | Center card: `GRAVITY IS RARELY FREE.` / `THE LONG GARDEN` | **STEWARD:** *"In orbital mechanics — as in politics — gravity is rarely free."*<br>*SFX: Single warm piano note fading into quiet space.* | Minimal cinema end card (`20%` drifting copyright). |
| **13** | `card_credit` | `1:26–1:31` (`5.0s`) | `THE LONG GARDEN · BONUS EPISODE`<br>`Created with Gemini Neon`<br>`Physics: hot_mars_neon.py`<br>`© 2026 Daniel Cardenas · All rights reserved` (`50%`) | *(Gentle piano decay)* | Closing credit card (`50%` static copyright line, no duplicate watermark). |

---

## Keyframe & Video Generation Prompts (8 New Shots)

Save keyframes to `neon/storyboard/hot-mars/` (`hm_01.jpg` … `hm_08.jpg`, `16:9` via local Qwen-Image-2.1 Turbo) and rendered clips to `neon/clips/hot-mars/` (`hm_01_h3.mp4` … `hm_08_h3.mp4`, `896×512`, `8.0s` via local MiniMax-H3 or Google Flow):

### `hm_01` — Earth Assembly Budget Chamber (`YEAR +401`)
- **Keyframe (`hm_01.jpg`):** Wide cinematic 70mm IMAX still inside a grand near-future circular glass-and-limestone legislative chamber in Geneva. In the center floats a luminous 3D hologram of rust-red Mars surrounded by a glowing orange orbital Ring megastructure. A confident silver-haired male senator in a sharp tailored navy suit stands at the podium reaching forward with a glowing stylus to swipe the holographic Ring away; rows of stunned delegates sit in sleek curved tiers beneath a soaring dome. Crisp architectural lighting, hard sci-fi realism like *The Expanse* and *Arrival*.
- **Motion (MiniMax-H3 / Flow):** Slow push-in toward the holographic Mars as the senator gestures across it with his stylus; the glowing orange orbital Ring flickers and vanishes into sparks while the chamber overhead lights smoothly dim to dramatic dark blue.

### `hm_02` — Bare Mars Under Hypervelocity Approach (`YEAR +402`)
- **Keyframe (`hm_02.jpg`):** High-orbit 70mm IMAX deep-space view of bare, cratered rust-red Mars with NO orbital ring against pitch-black starry space. Streaking straight toward Mars's dark nightside limb are gleaming white-hot needle-like iron-rock slugs leaving razor-thin incandescent plasma trails across the void. Hard sci-fi cinematography.
- **Motion:** Steady orbital tracking glide as blazing iron-rock streaks accelerate violently straight into Mars's dark horizon, casting sudden bright flashes across the craters below.

### `hm_03` — Hypervelocity Detonation & Impact Erosion (`YEAR +402`)
- **Keyframe (`hm_03.jpg`):** Dramatic 70mm IMAX orbital view of a colossal hypervelocity impact exploding on Mars's dark hemisphere. A blinding blue-white flash illuminates hundreds of kilometers of cratered terrain while an immense mushroom-shaped plume of incandescent molten orange rock and glowing embers rockets straight up into space above the planet's horizon toward a tiny bright blue Earth dot in the distant starfield.
- **Motion:** Slow awe-inspiring orbital pull-back as the blinding flash blooms outward and a massive geyser of glowing molten lava droplets and fiery rock ejecta shoots straight into black space, escaping Mars's gravity.

### `hm_04` — Mars as a `4,358 K` Rock-Vapor Mini-Star (`YEAR +550`)
- **Keyframe (`hm_04.jpg`):** Jaw-dropping 70mm IMAX space shot of Mars transformed into an incandescent `4,358 K` mini-star hanging in pitch-black space. Its entire globe blazes ferocious molten orange-white and yellow like an orange dwarf star, shrouded in billowing luminous clouds of glowing vaporized silicate rock and flaring convective magma eddies with intense lens flare.
- **Motion:** Slow majestic orbital drift around the blazing orange-white planet as glowing silicate-vapor cloud bands churn violently across its star-bright surface and solar-like heat shimmer radiates into space.

### `hm_05` — Earth at 2:00 AM: The Night Nobody Slept (`YEAR +550`)
- **Keyframe (`hm_05.jpg`):** Cinematic 70mm anamorphic still of a stylish futuristic rooftop café overlooking a coastal skyline at 2:00 AM under an eerie glowing bright apricot-orange night sky. Hanging above the distant ocean horizon is a blindingly bright orange-white star (Mars) casting crisp orange daytime-like shadows across stylish diners wearing dark mirrored UV sunglasses at midnight. In the foreground on a glass balcony railing sits a large wide-eyed owl staring directly at the glowing sky in utter confusion. Warm neon café lamps, photorealistic sci-fi comedy tone.
- **Motion:** Subtle slow dolly sideways along the rooftop railing; the wide-eyed owl blinks twice and tilts its head in confusion while diners casually raise espresso cups wearing dark sunglasses beneath the blinding orange starlight.

### `hm_06` — Global Magma Ocean After Last Impact (`YEAR +1,401`)
- **Keyframe (`hm_06.jpg`):** Sweeping high-orbit 70mm IMAX view of Mars right after bombardment ends: a dark-crusted glowing magma globe laced with vast, glowing yellow-orange tectonic lava rifts and swirling molten seas slowly pulsing beneath a thin smoky haze against starry black space.
- **Motion:** Slow solemn orbital glide above the glowing magma planet as brilliant molten lava fractures shift slowly beneath dark cooling basalt plates.

### `hm_07` — Billionaire Ice-Yacht Dumping Water (`YEAR +1,401`)
- **Keyframe (`hm_07.jpg`):** High-orbit 70mm IMAX hard-sci-fi shot of a sleek, absurdly ostentatious polished gold-and-chrome luxury space yacht hovering recklessly low above Mars's glowing molten-lava surface. Wide open cargo bay doors along its belly pour a colossal shimmering waterfall of sparkling blue-white orbital ice chunks straight down toward the incandescent orange lava below.
- **Motion:** Dynamic camera swoop past the flashy gold-chrome yacht as torrents of glittering white ice tumble out of its open belly bays and plunge downward into glowing magma clouds below.

### `hm_08` — Runaway Steam Blanket Lock (`YEAR +1,401`)
- **Keyframe (`hm_08.jpg`):** Colossal 70mm IMAX orbital view of molten Mars being violently swallowed by an expanding, towering supersonic shockwave of blinding-white superheated steam clouds. Half the planet is still glowing angry orange magma while the other half erupts into dense, billowing ivory-white storm clouds sealing the globe in an opaque sauna shroud.
- **Motion:** Sweeping orbital pull-back as the blinding white wall of superheated steam surges rapidly across the glowing lava hemisphere, swallowing the orange glow beneath an impenetrable swirling white cloud deck.

### `hm_09` — Back in Geneva: Approving the Ring (`YEAR +401`)
- **Keyframe (`hm_09.jpg`):** Medium cinematic close-up inside the bright sunlit Geneva Earth Assembly chamber. The same silver-haired senator from `hm_01` looks pale, wide-eyed, and thoroughly humbled as his finger presses a glowing green approval button on the glass podium; behind him in soft focus, the luminous orange orbital Ring snaps cleanly back into place around holographic Mars.
- **Motion:** Gentle static-to-push-in shot; the senator swallows nervously, lowers his hand onto the green illuminated vote button, and the holographic orange Ring brightens steadily around Mars behind him.

---

## Fast Next Production Steps
1. **Audition all audio first (~20s):** Write `neon/scripts/generate_hot_mars_audio_neon.py` to synthesize all 3 voices (`Emma`, `Andrew`, `Brian`) + comedy/sci-fi score bed into `neon/audio/hot-mars/` so we can verify exact timings before rendering a single frame.
2. **Generate all 9 keyframes locally (~3–4 min total):** Batch-generate `hm_01.jpg`–`hm_09.jpg` via local Qwen-Image-2.1 Turbo and build a quick **animatic preview** (stills + full multi-voice audio + HUD overlays + `clip_05_h3.mp4`) right away!
3. **Animate shots selectively or in full:** Render local MiniMax-H3 / Flow clips for the hero moments (`hm_03` impact, `hm_04` 4,358 K star, `hm_05` owl & sunglasses café, `hm_08` steam explosion, etc.) and assemble with `neon/scripts/assemble_hot_mars_neon.py`.
