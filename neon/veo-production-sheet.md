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

## Shot-by-Shot Copy-Paste Prompts (10 Clips)

### Clip 01 — Cold Open & Finale: Wet Grass on Terraformed Mars
* **Save as:** `neon/clips/clip_01.mp4`
* **Mode:** **Text to Video** in Google Flow *(or generate the start frame inside Flow first—our local image-gen hit temporary quota after 7 stills!)*
* **Copy-Paste Prompt for Google Flow:**
  > Low-angle dawn coastal shot on newly terraformed Mars: slow, tender camera push-in toward a person seen from behind in simple windswept linen standing barefoot in dewy emerald-green coastal grass and young pine saplings on a dark-red sandy bluff, holding a weathered sealed paper envelope. Tall grass ripples gently in a cool morning sea breeze; sunlit sapphire waves roll onto the dark-red shore below; high in the crisp salmon-blue morning sky, the faint broken golden arc of a half-dismantled orbital mega-ring fades against dawn clouds. Photorealistic 70mm IMAX cinema like Interstellar and Terrence Malick. Natural audio only: soft coastal wind whispering through wet grass, gentle distant ocean surf, quiet footsteps in dew, no music.

---

### Clip 02 — Act I: Earth in Turmoil (Lagos Bio-Underground & Anti-AI Protests)
* **Save as:** `neon/clips/clip_02.mp4`
* **Upload Start Frame:** `neon/storyboard/01-earth-bio-turmoil.jpg`
* **Copy-Paste Prompt for Google Flow:**
  > Smooth cinematic slow dolly right across the glowing glass chambers of bioluminescent emerald seedlings in the foreground while the silhouetted scientist subtly adjusts an optical scanner. Heavy night rain streaks steadily down the tall windows; outside in the misty futuristic megacity, towering automated construction cranes swing slowly and distant crowds with warm amber torches surge along wet streets. Photorealistic anamorphic IMAX cinema. Natural audio only: steady rain tapping against thick glass, low sterile hum of lab machinery, muffled distant city sirens and crowd rumble, no music.

---

### Clip 03 — Act II: Snow on Venus (The Shade Unfolds)
* **Save as:** `neon/clips/clip_03.mp4`
* **Upload Start Frame:** `neon/storyboard/07-venus-co2-snow.jpg`
* **Copy-Paste Prompt for Google Flow:**
  > Majestic slow aerial camera glide forward over jagged dark basalt volcanic cliffs as thick, sparkling white dry-ice snow drifts heavily and silently downward through a deep indigo twilight sky. Soft snow swirls across the dark rock ridges while the faint silver orbital mirror grid glints high above the horizon and the tiny amber outpost beacon pulses steadily. Photorealistic 70mm IMAX cinema. Natural audio only: eerie, crystalline high-altitude wind whispering over frozen stone, hushed snowfall, no music.

---

### Clip 04 — Act II: The Forge & The Ice River (Mercury)
* **Save as:** `neon/clips/clip_04.mp4`
* **Upload Start Frame:** `neon/storyboard/04-mercury-ice-river.jpg`
* **Copy-Paste Prompt for Google Flow:**
  > Sweeping high-orbit tracking shot gliding along Mercury's cratered twilight terminator ridge. Intense electric blue-white electromagnetic railgun arcs pulse rhythmically along the track, launching a blistering, comet-bright glittering stream of shattered ice crystals and glowing vapor surging away across black space straight toward the colossal radiant Sun while golden solar-swarm mirrors shimmer gently in orbit. Photorealistic 70mm IMAX space cinema. Audio: deep rhythmic electromagnetic bass pulses and low resonant industrial hum, no music.

---

### Clip 05 — Act II: The Unmaking — Last View of Olympus Mons
* **Save as:** `neon/clips/clip_05.mp4`
* **Upload Start Frame:** `neon/storyboard/02-mars-ring-olympus.jpg`
* **Copy-Paste Prompt for Google Flow:**
  > Slow, reverent push-in over the shoulder of the lone explorer in the dusty spacesuit standing motionless at the rust-red cliff rim of Olympus Mons. Fine Martian red dust blows across the foreground rocks while the colossal molten-orange orbital Ring overhead glows fiercely at 1,500 Kelvin and drifts imperceptibly across the starry dusky sky, with hairline black carbon tethers glinting faintly as they hang toward the distant horizon. Photorealistic 70mm IMAX cinema. Natural audio only: thin lonely Martian wind whistling past a helmet, quiet steady astronaut breathing, faint deep ominous metallic hum from above, no music.

---

### Clip 06 — Act II: The Filling (Waterfalls From Space)
* **Save as:** `neon/clips/clip_06.mp4`
* **Upload Start Frame:** `neon/storyboard/03-mars-filling-waterfalls.jpg`
* **Copy-Paste Prompt for Google Flow:**
  > Sweeping epic wide aerial drone push forward over newly carved red-rock Martian canyons. Colossal, miles-high silver waterfalls plunge continuously downward from the shimmering orbital ice ring high in the pale-blue sky, billowing through sunlit clouds with radiant god-rays and crashing into foaming white rivers that rush outward into a vast gleaming sapphire ocean. Photorealistic 70mm IMAX cinema. Natural audio only: thunderous, awe-inspiring roar of colossal waterfalls, rushing wind, churning rapids, no music.

---

### Clip 07 — Act III: The Europa Question (Alien Seafloor)
* **Save as:** `neon/clips/clip_07.mp4`
* **Mode:** **Text to Video** in Google Flow *(or generate the start frame inside Flow first)*
* **Copy-Paste Prompt for Google Flow:**
  > Ultra-slow, hushed underwater camera push-in deep beneath Europa's miles-thick fractured ice shell in a pitch-black alien abyssal ocean. A tiny white deep-sea research submersible hovers near a jagged dark hydrothermal vent chimney; twin warm-white volumetric floodlight beams pierce drifting marine snow to reveal delicate, hauntingly beautiful translucent bioluminescent cyan-and-gold filamentous alien organisms pulsing and undulating upward in the warm thermal plume beneath looming blue-white ice keels. Photorealistic 70mm IMAX underwater cinema like The Abyss. Natural audio only: eerie deep-ocean stillness, faint distant creak of miles-thick shifting ice, soft bubble rumble, and two slow, haunting submarine sonar pings, no music.

---

### Clip 08 — Act III: The Bare King (Jupiter Stripped of Its Moons)
* **Save as:** `neon/clips/clip_08.mp4`
* **Mode:** **Text to Video** in Google Flow *(or generate the start frame inside Flow first)*
* **Copy-Paste Prompt for Google Flow:**
  > Solemn, ultra-slow deep-space orbital pull-back from colossal Jupiter hanging massive and completely moonless in pitch-black space. Its immense ochre, cream, and crimson swirling cloud bands churn imperceptibly in harsh directional sunlight while only a faint, ghostly shimmering ribbon of pulverized moon-rock dust and tiny distant railgun sparks arcs silently away into the dark void toward the inner Solar System. Photorealistic 70mm IMAX space cinema like 2001: A Space Odyssey and Interstellar. Audio: ultra-deep, lonely, hollow sub-bass atmospheric resonance, near silence, no music.

---

### Clip 09 — Act III: The Wedding — Total Solar Eclipse on Black-Sand Venus
* **Save as:** `neon/clips/clip_09.mp4`
* **Upload Start Frame:** `neon/storyboard/05-venus-mercury-eclipse.jpg`
* **Copy-Paste Prompt for Google Flow:**
  > Smooth slow low tracking shot gliding sideways along the wet gleaming black-sand graphite beach on terraformed Venus. Translucent turquoise waves roll gently onto dark volcanic sand, lush emerald coastal foliage sways in a sudden cool eclipse breeze, and high over the sea huge scarred grey Mercury holds total solar eclipse as a dazzling silver-gold diamond solar corona shimmers and flares across the dark twilight water. Photorealistic 70mm IMAX cinema. Natural audio only: hushed rhythmic ocean waves on wet sand, soft rustling rainforest leaves, sudden eerie hush of an eclipse breeze, no music.

---

### Clip 10 — Act III Climax: The Great Shepherd (Shepherd Tides & Titan-Night Lovers)
* **Save as:** `neon/clips/clip_10.mp4`
* **Upload Start Frame:** `neon/storyboard/06-titan-shepherd-tides.jpg`
* **Copy-Paste Prompt for Google Flow:**
  > Intense, emotional slow cinematic push-in along the rain-slicked black-stone harbor pier on Venus at stormy twilight. Overhead, gigantic amber-orange hazy Titan looms across bruised fast-moving storm clouds while a colossal, towering wall of dark turquoise Shepherd Tides crashes explosively over the outer seawall breakwater, throwing dramatic sheets of white spray into the air. In the midground, the pilot and harbor engineer hold each other fiercely as wind whips their coats and rain mist swirls around them. Photorealistic 70mm IMAX cinema. Natural audio only: thunderous crashing mega-surf, howling gale wind, rain and ocean spray hitting wet stone, no music.

---

## Optional Quick Workflow Tip
1. Render **Clip 05 (Olympus Mons & The Ring)** or **Clip 09 (Venus Eclipse)** first as a 1-clip test in Google Flow so you can check the motion quality and credit cost on your Pro plan.
2. Drop any rendered MP4 into `neon/clips/` with the matching filename (`clip_05.mp4`, etc.).
3. Run `python3 neon/scripts/assemble_trailer.py` anytime to build an instant `1080p 24fps` trailer MP4 in `neon/out/the-long-garden-trailer.mp4`!
