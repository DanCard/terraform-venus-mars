# Clip Backlog: clips to add or upgrade (Neon)

> **STATUS: TRAILER COMPLETE / DONE (2026-12-12, signed off 2026-12-13).** Final render: [the-long-garden-trailer-20261212-170821.mp4](out/the-long-garden-trailer-20261212-170821.mp4) (`99.1s`, `16` shots, `11/11` animated video clips, zero placeholder stills).

*Last updated 2026-12-13. Prompts archived in [veo-production-sheet.md](veo-production-sheet.md); storyboard frames in `neon/storyboard/`.*

New renders go in `neon/clips/` (move superseded clips to `neon/clips/archive/`, never delete). Run `python3 neon/scripts/assemble_trailer.py` to build a new timestamped trailer (older renders move to `neon/out/archive/`).

## 1. Done (2026-12-12, local MiniMax-H3, 896x512 + Flow)

- `clip_02a_finless_h3.mp4` (5.2s) + `clip_02b_fins_flow.mp4` (4.0s Flow): Earth Year +12 maglev launch. Strictly finless small dart ascending glowing cyan/gold mountain tube (narrated), cutting to exterior summit breakout where small tail fins unfold only in open air. Old big-rocket and early-fins takes archived in `clips/archive/`.
- `clip_03_h3.mp4` Snow on Venus (v2 alien, 8.0s): rendered from `03b-venus-co2-snow-alien.jpg` (sulfur haze, hexagonal shade lattice, lava cracks, pink CO₂ snow drifts, smooth forward glide). Old Earth-like v1 archived in `clips/archive/`.
- `clip_04_rock_h3.mp4` Mercury Mass Drivers (Rock to Mars, 8.0s): rendered from `04b-mercury-mass-driver-rock-mars.jpg` (new 2026-12-12 canon: mass drivers on Mercury fire iron-rock slugs retrograde toward Mars, pushing Mercury to Venus while saving Jovian ice). Old iceberg railgun clip archived in `clips/archive/`.
- `clip_05_h3.mp4` (Ring, 8.0s) and `clip_06_h3.mp4` (Filling, 8.0s): replaced the stretched 4.0s takes; old takes archived in `clips/archive/`.
- `clip_09-Waves…9e3b7347.mp4` (Venus Total Eclipse): seamless copper/amber-gold mineral ocean recolor (`ocean_tint`), copper-tinted egg-warped `MERCURY`, `YEAR +1,550` / `2026 + 1,550 = 3,576` in `assemble_trailer.py`.
- `clip_10_h3.mp4` The Great Shepherd (v2 Venus basalt cliffs, 8.0s): rendered from `10c-titan-shepherd-tides-venus-cliffs.jpg` (seawall removed, natural black basalt cliffs, 30m copper-amber waves, tech-suits, faint shade lattice, `MERCURY` & `TITAN` labels, narrated). Old Earth-pier v1 archived in `clips/archive/`.

## 2. Optional future polish / next up

- Everything in the current 16-shot trailer is full animated video. Future upgrades only if desired:
  - Higher-res Flow passes on any H3 shots if desired.
  - New bonus scenes below if expanding the trailer.

## 3. New scenes (need keyframes first)

- **Jupiter Dippers:** fusion scoops skimming amber lightning clouds to collect hydrogen.
- **Three Living Worlds:** orbital pull-back of green Venus (with Mercury), Earth and Mars, before the title card.

## 4. Retired assets (left on disk, unreferenced)

- `neon/clips/clip_07_h3.mp4` and `neon/storyboard/07-europa-alien-seafloor.jpg` (the Europa Question was removed 2026-12-11).
- `neon/clips/clip-02a-*` and `clip_02a_h3.mp4` (winged-rocket cutaway).

## Notes

- **Local MiniMax-H3 timing:** 896x512 is ~13-16 min for 5s and ~39 min for 8s. The old "hung at 0/4 steps" was just slow. Don't kill the server mid-render; jobs can't resume.
- **Credits card** names Gemini Flow and MiniMax-H3. If a different tool is used, update `assemble_trailer.py`.
