# Neon handoff notes

## 2026-12-06 (Update 3 — Dramatic Additions & Theatrical Movie Trailer)

### What changed
- Added the owner's requested dramatic layers across `neon/outline.md` and `neon/open-questions.md`:
  1. **Era I Earth Turmoil:** Mass AI job loss & anti-AI backlash (explaining why **The Earth Assembly** charters **The Steward** off-world and uses **The Forge Compact** as a social pressure valve), plus **rampant unregulated genetic engineering** in **Africa** (heat/drought bio-clades), **Russia** (cold/radiation/longevity cryo-lineages), and beyond—creating the *"Change the Planets vs. Change Ourselves"* ideological clash and seeding the adapted pioneers/ecosystems of Mars and Venus.
  2. **The Hammer's Gambit (Era IV Climax):** A charismatic **Hammer** leader sabotaging a **Titan** pass / **Shade** sector to threaten **Mercury**'s orbit over Venus while `60×` **Shepherd Tides** slam the coasts—giving Era IV (*The Great Shepherd*) a ticking-clock thriller climax to replace the retired *Anvil*.
  3. **Grief for Erased Worlds & The Martian Schism:** Burying **Olympus Mons** `490 km` deep, Jupiter as *"the bare king,"* sharp human antagonists, and young finished **Mars** (`Year 1,500+`) debating whether to defend Venus or build starships.
- Created **`neon/movie-trailer.md`**, **`neon/veo-production-sheet.md`**, and **`neon/scripts/assemble_trailer.py`**:
  - Full 2:30 theatrical trailer script + copy-paste **Google Flow (Veo 3.1)** Image-to-Video & Text-to-Video prompts (for the owner's Google AI Pro plan) + verified Python/`ffmpeg` trailer assembler (`1080p 24fps`, title cards, smash-cuts, optional `--music` / `--vo` mixing, automatic still fallback).
  - **7 rendered 16:9 cinematic storyboard keyframes** in `neon/storyboard/`:
    - `01-earth-bio-turmoil.jpg` (Era I Lagos bio-underground & anti-AI protests)
    - `02-mars-ring-olympus.jpg` (The Ring glowing 1,500 K orange over Olympus Mons)
    - `03-mars-filling-waterfalls.jpg` (The Filling — waterfalls plunging from Mars's Snowbank)
    - `04-mercury-ice-river.jpg` (The Forge & glittering ice river plunging into the Sun)
    - `05-venus-mercury-eclipse.jpg` (The Wedding — Mercury totally eclipsing the Sun over black-sand Venus)
    - `06-titan-shepherd-tides.jpg` (The Great Shepherd — Titan looming over Shepherd Tides & Titan-night lovers)
    - `07-venus-co2-snow.jpg` (Era I Snow on Venus beneath L1 shade mirrors)
  - *(Note: 3 additional stills—Wet Martian Grass, Europa Alien Seafloor, and Bare Jupiter—hit temporary image-gen quota and have standalone Text-to-Video prompts ready in `neon/veo-production-sheet.md`.)*

### Anything affecting Opus
- All additions in `neon/outline.md` and `neon/movie-trailer.md` stay **100% consistent** with `canon/decisions.md`, `canon/glossary.md`, and Opus's 4-Era `~3,400-year` physics/timeline.
- The **Era I Earth Turmoil** (AI displacement + rampant African/Russian genetic engineering) and **The Hammer's Gambit** (Era IV climax) directly enrich Era I and fill the Era IV crisis slot noted in `opus/handoff.md`.

## Proposed for canon (awaiting owner)
1. **Adopt Neon's dramatic additions into canon:**
   - Era I Earth tensions (AI job loss driving the Steward's off-world charter & Forge Compact; rampant genetic engineering in Africa, Russia, and frontier hubs creating the *"Change the Worlds vs. Change Ourselves"* tension).
   - Era IV climax: **The Hammer's Gambit** (Titan-pass / Mercury-orbit & shade sabotage) + **The Martian Schism** (finished Mars debating Venus solidarity vs. starships).
   - Recurring emotional beat: last view of **Olympus Mons** before burial `490 km` down.
2. **Merge into `canon/story-bible.md`:** Combine `opus/story-bible-opus.md` and `neon/outline.md` once the owner approves.
3. **Add Opus's recurring image:** *"Mercury eclipses the Sun from Venus"* (`0.93°` vs. `0.74°` — already featured as a hero shot in `neon/movie-trailer.md`).
4. **Clarify file naming in `AGENTS.md` / `canon/decisions.md`:** Confirm whether agent suffixes (`-neon` / `-opus`) are optional inside `neon/` and `opus/`.
