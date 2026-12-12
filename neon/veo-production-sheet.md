# THE LONG GARDEN — Google Flow (Veo 3.1) Production Sheet

> **Workflow:** Use your **Google AI Pro** monthly credits inside **Google Flow** (`flow.google.com`) with **Frames to Video (Image-to-Video)** and **Veo 3.1** (native audio enabled!).
> **Output folder:** Save each rendered `.mp4` clip into **`neon/clips/`** using the exact filenames below (`clip_01.mp4` → `clip_10.mp4`).
> **Auto-Assembly:** Once any or all clips are in `neon/clips/`, run:
> ```bash
> python3 neon/scripts/assemble_trailer.py
> ```
> *(Missing clips automatically fall back to their storyboard still so you can preview your trailer at any stage—even after rendering just 1 or 2 clips!)*

---

## Recommended Google Flow Settings
* **Tool:** `flow.google.com` → New Project → **Frames to Video**
* **Model:** **Veo 3.1** (or *Veo 3.1 Quality* for hero shots like 05, 06, 09, 10; *Veo 3.1 Fast / Lite* if conserving credits)
* **Aspect Ratio:** **16:9 Landscape** (`1080p` if available, or `720p`)
* **Clip Length:** **8 seconds** (our assembly script trims each clip to exact theatrical pacing)
* **Audio:** **ON** (every prompt below includes native cinema sound design cues—*no background music*, so you can cleanly layer a unified trailer score later if desired!)

---

## Shot-by-Shot Copy-Paste Prompts (9 Active Clips)

### Clip 01 — Cold Open & Finale: Wet Grass on Terraformed Mars
* **Save as:** `neon/clips/clip_01.mp4`
* **Upload Start Frame:** `neon/storyboard/01-mars-grass-opening.jpg` *(rendered locally via Qwen-Image-2.1 Turbo!)*
* **Copy-Paste Prompt for Google Flow:**
  > Slow, tender low-angle camera push-in behind the barefoot person in the windswept linen cloak holding the wax-sealed paper envelope on the red-rock Martian bluff at dawn. Dewy emerald coastal grass and young pine needles ripple gently in a cool morning sea breeze; alien iron-crimson and smoky burnished-copper waves with pale cream surf roll steadily onto the red shore below; thin golden dawn clouds drift softly across the colossal half-dismantled broken Ring looming over the horizon. Photorealistic 70mm IMAX cinema. Natural audio only: soft coastal wind whispering through wet grass, gentle distant ocean surf, quiet flutter of cloth and paper, no music.

---

### Clip 02a — Act I: Tight-Bore Underground Maglev Launch Tube (Mountain Cutaway)
* **Save as:** `neon/clips/clip_02a.mp4`
* **Upload Start Frame:** `neon/storyboard/02a-earth-maglev-cutaway.jpg` *(rendered locally via Qwen-Image-2.1 Turbo on ROCm!)*
* **Copy-Paste Prompt for Google Flow (Frames to Video, `720p`, Audio ON):**
  > Slow, steady cinema camera tilting upward along the dark snow-capped mountain cross-section cutaway at stormy twilight. Inside the narrow, tight-fitting near-vertical superconducting maglev barrel, sequential electric cyan-blue and molten-gold electromagnetic stator coils flash rapidly upward in tight induction waves, accelerating the sleek dark-titanium rocket, its four small stabilizer fins folded flat and flush against the lower hull straight up the steep shaft with zero flame inside the vacuum tube. Near the mountain summit, the rocket blasts straight out through the glowing cyan plasma-window airlock into swirling dark storm clouds—and the split-second it clears the mountain peak, four small, short, stubby stabilizer fins (not wings) hinge crisply outward from the lower hull and lock open as blinding blue-white main engines ignite, driving it straight upward into the starry night sky. Photorealistic 70mm IMAX hard-sci-fi VFX cinematography. Audio: rising electric superconducting maglev induction whine accelerating sharply in pitch inside solid rock, crisp metallic clank as stabilizer fins snap open, explosive supersonic crack and roaring rocket ignition above the summit, no music.

---

### Clip 02b — Act I: Underground Maglev Rocket Eruption (Live-Action Cliff-Shaft, Single-Core Dart)
* **Save as:** `neon/clips/clip_02b.mp4`
* **Upload Start Frame:** `neon/storyboard/02b-earth-maglev-eruption.jpg`
* **Copy-Paste Prompt for Google Flow (Frames to Video, `720p`, Audio ON):**
  > Dramatic high-energy IMAX aerial camera tilting upward and tracking backward through heavy driving storm rain as the sleek single-core dark-titanium rocket, its four small stabilizer fins folded flat and flush against the lower hull blasts violently upward out of the colossal armored underground magnetic launch shaft carved into the coastal mountain. Receding concentric cyan-blue and amber superconducting maglev rings flash intensely deep inside the glowing shaft while electric blue induction coils shimmer along the rocket's lower hull and crackling plasma lightning arcs around the tunnel rim. A crisp white supersonic Mach vapor cone snaps around the needle nose as the single blinding blue-white main engine plume roars at full fury, tearing straight upward through turbulent dark storm clouds toward the faint glowing orbital megastructure high above while misty coastal arcology spires gleam far below. Photorealistic 70mm IMAX live-action VFX cinematography like Interstellar and Dune. Audio: earth-shattering supersonic Mach boom, crackling high-voltage plasma arcs, deafening roaring rocket thruster shaking the rain-swept air, no music.

---

### Clip 02 (Alternate Legacy) — Act I: Earth Bio-Underground (Lagos)
* **Save as:** `neon/clips/clip_02.mp4`
* **Upload Start Frame:** `neon/storyboard/02-earth-bio-turmoil.jpg`
* **Copy-Paste Prompt for Google Flow:**
  > Smooth cinematic slow dolly right across the glowing glass chambers of bioluminescent emerald seedlings in the foreground while the silhouetted scientist subtly adjusts an optical scanner. Heavy night rain streaks steadily down the tall windows; outside in the misty futuristic megacity, towering automated construction cranes swing slowly and distant crowds with warm amber torches surge along wet streets. Photorealistic anamorphic IMAX cinema. Natural audio only: steady rain tapping against thick glass, low sterile hum of lab machinery, muffled distant city sirens and crowd rumble, no music.

---

### Clip 03 — Act II: Snow on Venus (The Shade Unfolds)
* **Save as:** `neon/clips/clip_03.mp4`
* **Upload Start Frame:** `neon/storyboard/03-venus-co2-snow.jpg`
* **Copy-Paste Prompt for Google Flow:**
  > Majestic slow aerial camera glide forward over jagged dark basalt volcanic cliffs as thick, sparkling white dry-ice snow drifts heavily and silently downward through a deep indigo twilight sky. Soft snow swirls across the dark rock ridges while the faint silver orbital mirror grid glints high above the horizon and the tiny amber outpost beacon pulses steadily. Photorealistic 70mm IMAX cinema. Natural audio only: eerie, crystalline high-altitude wind whispering over frozen stone, hushed snowfall, no music.

---

### Clip 04 — Act II: The Forge & The Ice River (Mercury)
* **Save as:** `neon/clips/clip_04.mp4`
* **Upload Start Frame:** `neon/storyboard/04-mercury-ice-river.jpg`
* **Copy-Paste Prompt for Google Flow:**
  > Sweeping high-orbit cinema camera pushing slowly sideways and forward past the colossal dark-steel electromagnetic railgun megastructure anchored on Mercury's cratered ridge. Warm amber industrial warning beacons blink along the steel scaffolding and circular muzzle accelerator ring as intense pulses of frosty cryo-vapor burst from the barrel, launching a continuous, rapid-fire stream of huge faceted translucent blue-white icebergs tumbling end-over-end across starry black space. As the glittering crystalline ice river rushes straight toward the blazing Sun, fierce solar heat boils sparkling white comet-vapor halos off every chunk while sleek concentric golden Dyson-swarm rings rotate silently around the star. Photorealistic 70mm IMAX hard-sci-fi VFX cinematography like The Expanse and Interstellar. Audio: heavy rhythmic electromagnetic railgun discharge thumps, deep mechanical recoil rumble vibrating through metal trusses, crisp crackling burst of venting cryo-vapor, no music.

---

### Clip 05 — Act II: The Ring — Orbital Reverse-Railgun Catcher & Space Elevator
* **Save as:** `neon/clips/clip_05.mp4`
* **Upload Start Frame:** `neon/storyboard/05-mars-ring-catcher.jpg` *(alternate astronaut cliff shot saved at `05b-mars-ring-olympus.jpg`)*
* **Copy-Paste Prompt for Google Flow:**
  > Sweeping high-orbit cinema shot in pitch-black starry space above curved, cratered rust-red Mars. In the first half, rapid-fire jagged moon-rock slugs roar straight into the colossal orbital reverse-railgun catcher barrel at upper right, triggering brilliant pulsing electric blue-white electromagnetic braking rings as each slug decelerates violently; immediately, the giant flanking thermal radiator wings flare dramatically brighter—glowing intense incandescent molten orange, gold, and white-hot crimson as massive waves of 1,500-Kelvin waste heat radiation pulse outward into cold space. In the second half, the camera tilts smoothly downward and zooms directly in toward the giant space elevator hanging beneath the Ring's central hub, closely tracking the massive, heavy industrial amber-lit space-elevator cars smoothly descending along the vertical shaft toward the vast dusty red craters of Mars far below. Ultra-crisp 70mm IMAX hard-sci-fi VFX cinematography like The Expanse and Interstellar. Audio: heavy rhythmic electromagnetic magnetic-braking thumps, deep crackling high-voltage hum, intense thermal radiator heat shimmer resonance, transitioning into steady industrial mechanical whirring of the descending space elevator, no music.

---

### Clip 06 — Act II: The Filling (Orbital Ring Pouring Iron-Red Oceans Onto Mars)
* **Save as:** `neon/clips/clip_06.mp4`
* **Upload Start Frame:** `neon/storyboard/06-mars-filling-waterfalls.jpg`
* **Copy-Paste Prompt for Google Flow:**
  > Sweeping high-orbit cinema camera gliding smoothly sideways and slightly downward past the colossal metallic orbital Ring megastructure spanning pitch-black starry space above curved, cratered rust-red Mars. The Ring's massive amber-orange thermal radiator panels pulse gently with heat while tiny navigation lights blink along the steel trusses and gleaming crystalline ice vaults. From the fiery drop nozzles and twin black carbon tethers, colossal roaring silver-white torrents of water and ice vapor blast continuously downward through Mars's thin salmon-amber atmosphere—whipping up a violent swirling vortex of rusty foam and silt inside the giant impact crater on the left, while dark glossy iron-crimson and burnished-copper mega-floods surge rapidly outward across the barren red lowlands, visibly expanding Mars's alien newborn red-iron sea with shimmering silver surface reflections. Ultra-crisp 70mm IMAX hard sci-fi VFX cinematography like The Expanse and Interstellar. Audio: deep resonant orbital rumble, colossal muffled planetary roar of space-waterfalls churning rust-choked rapids and crashing into craters, crisp metallic creaks from the Ring, no music.

---

### Clip 08 — Act III: The Bare King (Jupiter Stripped of Its Moons)
* **Save as:** `neon/clips/clip_08.mp4`
* **Upload Start Frame:** `neon/storyboard/08-jupiter-bare-king.jpg` *(rendered locally via Qwen-Image-2.1 Turbo!)*
* **Copy-Paste Prompt for Google Flow:**
  > Solemn, ultra-slow deep-space orbital pull-back from colossal Jupiter hanging massive and utterly moonless in pitch-black space. Its immense ochre, cream, and crimson cloud bands and Great Red Spot churn imperceptibly in harsh directional sunlight while the ghostly shimmering curved ribbon of pulverized moon-rock dust and tiny glowing golden railgun embers drifts slowly outward into the dark void. Photorealistic 70mm IMAX space cinema like 2001: A Space Odyssey and Interstellar. Audio: ultra-deep, lonely, hollow sub-bass atmospheric resonance, near silence, no music.

---

### Clip 09 — Act III: The Wedding — Total Solar Eclipse on Black-Sand Venus
* **Save as:** `neon/clips/clip_09.mp4`
* **Upload Start Frame:** `neon/storyboard/09-venus-mercury-eclipse.jpg`
* **Copy-Paste Prompt for Google Flow:**
  > Smooth slow low tracking shot gliding sideways along the wet gleaming black-sand graphite beach on terraformed Venus. Translucent turquoise waves roll gently onto dark volcanic sand, lush emerald coastal foliage sways in a sudden cool eclipse breeze, and high over the sea huge scarred grey Mercury holds total solar eclipse as a dazzling silver-gold diamond solar corona shimmers and flares across the dark twilight water. Photorealistic 70mm IMAX cinema. Natural audio only: hushed rhythmic ocean waves on wet sand, soft rustling rainforest leaves, sudden eerie hush of an eclipse breeze, no music.

---

### Clip 10 — Act III Climax: The Great Shepherd (Shepherd Tides & Titan-Night Lovers)
* **Save as:** `neon/clips/clip_10.mp4`
* **Upload Start Frame:** `neon/storyboard/10-titan-shepherd-tides.jpg`
* **Copy-Paste Prompt for Google Flow:**
  > Intense, emotional slow cinematic push-in along the rain-slicked black-stone harbor pier on Venus at stormy twilight. Overhead, gigantic amber-orange hazy Titan looms across bruised fast-moving storm clouds while a colossal, towering wall of dark turquoise Shepherd Tides crashes explosively over the outer seawall breakwater, throwing dramatic sheets of white spray into the air. In the midground, the pilot and harbor engineer hold each other fiercely as wind whips their coats and rain mist swirls around them. Photorealistic 70mm IMAX cinema. Natural audio only: thunderous crashing mega-surf, howling gale wind, rain and ocean spray hitting wet stone, no music.

---

## Optional Quick Workflow Tip
1. Render **Clip 05 (Olympus Mons & The Ring)** or **Clip 09 (Venus Eclipse)** first as a 1-clip test in Google Flow so you can check the motion quality and credit cost on your Pro plan.
2. Drop any rendered MP4 into `neon/clips/` with the matching filename (`clip_05.mp4`, etc.).
3. Run `python3 neon/scripts/assemble_trailer.py` anytime to build an instant `1080p 24fps` trailer MP4 in `neon/out/the-long-garden-trailer.mp4`!

### Clip 02b-fins — Earth launch with unfolding stabilizer fins (Flow retry, 2026-12-11)
Start frame: `storyboard/02b-earth-maglev-eruption.jpg`. Length 8s.

> Cinematic 70mm hard-sci-fi shot, tracking upward. A sleek smooth dark-titanium single-core rocket erupts straight up out of a glowing cyan plasma-window airlock in a coastal mountain peak into stormy twilight clouds, Mach shockwave ring rippling outward. At the moment it clears the summit, clearly visible in a close side-on view: FOUR small rectangular stabilizer fins, each folded flat against the lower hull, hinge outward and lock into place around the base of the rocket, like landing legs deploying in reverse. The fins are short, stubby, and swept slightly back, about one rocket-width long, mounted only at the very bottom just above the engine, NOT wings, no large delta wings anywhere. Then the blinding blue-white main engine ignites and the rocket accelerates up out of frame. Audio: rising electric maglev whine, a sharp metallic clunk-click as the four fins lock open, explosive supersonic crack, roaring ignition, no music.

Negative/avoid: large wings, delta wings, wing-body shuttle, side boosters, flames inside the tube.

### Clip 02-two-part — Earth launch as Flow clip + Extend (2026-12-12)
Plan: generate Part 1 (no fins anywhere), then use Flow's **Extend** on it for Part 2 (fins unfold only after leaving the mountain). Start frame for Part 1: `storyboard/02a-earth-maglev-cutaway.jpg`. Do not mention fins in Part 1 at all.

**Part 1 (generate, ~8s)**
> Cinematic 70mm hard-sci-fi shot of a dark snow-capped mountain cross-section cutaway at stormy twilight. Inside the narrow vertical superconducting maglev shaft, electric cyan and molten-gold electromagnetic coils flash upward in tight induction waves, accelerating a sleek, smooth, seamless dark-titanium single-core rocket, a plain needle-nosed cylinder with a perfectly smooth hull, straight up the shaft, large and close in frame, zero flame inside the tube. The camera follows the rocket upward. As it reaches the summit, the rocket approaches a glowing cyan plasma-window airlock at the top of the mountain, which begins to open. End the shot with the nose just reaching the airlock. Audio: rising electric maglev induction whine accelerating sharply in pitch inside solid rock, no music.

**Part 2 (Extend prompt, ~8s)**
> Continue the same shot without a cut. The rocket blasts straight out through the glowing cyan plasma-window airlock at the mountain summit into swirling dark storm clouds, a white Mach shockwave ring rippling outward. The instant it clears the peak, in a clear close side-on view, four small short stubby stabilizer fins, previously folded flat and invisible against the lower hull, hinge outward and lock open around the base of the rocket just above the engine. They are small stabilizers, NOT wings, no large delta wings. Then the blinding blue-white main engine ignites and the rocket accelerates up into the starry night sky. Audio: explosive supersonic crack, a crisp metallic clunk-click as the four fins lock open, roaring ignition, no music.
