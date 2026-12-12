# Clip Backlog: clips to add or upgrade (Neon)

*Last updated 2026-12-12 (afternoon). Current trailer: `neon/out/the-long-garden-trailer-20261212-150939.mp4` (95.2s). Prompts live in [veo-production-sheet.md](veo-production-sheet.md); storyboard frames in `neon/storyboard/`.*

New renders go in `neon/clips/` (move superseded clips to `neon/clips/archive/`, never delete). Run `python3 neon/scripts/assemble_trailer.py` to build a new timestamped trailer (older renders move to `neon/out/archive/`).

## 1. Done (2026-12-12, local MiniMax-H3, 896x512)

- `clip_03_h3.mp4` Snow on Venus (v2 alien): 8.0s render from `03b-venus-co2-snow-alien.jpg` (sulfur haze, hexagonal shade lattice, lava cracks, pink CO₂ snow drifts, smooth forward glide). Old Earth-like v1 archived to `clips/archive/clip_03_h3_v1_earthlike.mp4`.
- `clip_05_h3.mp4` (Ring, 8.0s) and `clip_06_h3.mp4` (Filling, 8.0s): replaced the stretched 4.0s takes; old takes archived in `clips/archive/`.
- `clip_09-Waves…9e3b7347.mp4` (Venus Total Eclipse): copper-tinted, egg-warped, labelled `MERCURY`, with `YEAR +1,550` and `2026 + 1,550 = 3,576` in `assemble_trailer.py`.
- `clip_10_h3.mp4` The Great Shepherd: in the trailer (4.5s). **Needs Venusian remake** (see below).
- `clip_02_continuous_h3.mp4` Earth launch: 8s cutaway -> breakout -> fins unfold. **Re-rendering now** from smaller-rocket still `02a2-earth-maglev-cutaway-small-rocket.jpg` (`clip02-small-rocket-896`, ~39 min local).

## 2. In progress / next up

- **Smaller-rocket Earth launch (`clip_02`):** `02a2-earth-maglev-cutaway-small-rocket.jpg` is done; local H3 8s render (`clip02-small-rocket-896`) is running now.
- **Shepherd shot (`clip_10`) reads like Earth (owner, 2026-12-12):** couple on a stormy pier by a sea. Generating a new Venusian keyframe (`10b-titan-shepherd-tides-venus.jpg`: futuristic basalt seawall, Venusian suits, shade lattice, copper Mercury + hazy Titan in the sky), then local H3 re-render.

## 3. New scenes (need keyframes first)

- **Jupiter Dippers:** fusion scoops skimming amber lightning clouds to collect hydrogen.
- **Three Living Worlds:** orbital pull-back of green Venus (with Mercury), Earth and Mars, before the title card.

## 4. Retired assets (left on disk, unreferenced)

- `neon/clips/clip_07_h3.mp4` and `neon/storyboard/07-europa-alien-seafloor.jpg` (the Europa Question was removed 2026-12-11).
- `neon/clips/clip-02a-*` and `clip_02a_h3.mp4` (winged-rocket cutaway).

## Notes

- **Local MiniMax-H3 timing:** 896x512 is ~13-16 min for 5s and ~39 min for 8s. The old "hung at 0/4 steps" was just slow. Don't kill the server mid-render; jobs can't resume.
- **Credits card** names Gemini Flow and MiniMax-H3. If a different tool is used, update `assemble_trailer.py`.
