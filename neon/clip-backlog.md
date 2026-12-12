# Clip Backlog: clips to add or upgrade (Neon)

*Last updated 2026-12-11. Current trailer: `neon/out/the-long-garden-trailer-20261211-232809.mp4` (79.1s). Prompts live in [veo-production-sheet.md](veo-production-sheet.md); storyboard frames in `neon/storyboard/`.*

New renders go in `neon/clips/`. Run `python3 neon/scripts/assemble_trailer.py` to build a new timestamped trailer (older renders move to `neon/out/archive/`).

## 1. Storyboards ready, no video yet (biggest story impact)

| Clip | Scene | Start frame | Why add it |
|---|---|---|---|
| `clip_03` | **Snow on Venus**: CO₂ snow under the L1 sunshade mirror grid | `storyboard/03-venus-co2-snow.jpg` | Visually explains "half of Venus's sky." Fits before Mars's Filling or in the Venus tease. |
| `clip_10` | **The Great Shepherd**: Titan over Shepherd Tides, the Titan-night lovers | `storyboard/10-titan-shepherd-tides.jpg` | Adds Era IV scale and a human beat to the trailer. |

## 2. Upgrades to existing clips

- **Ring (`clip_05`) and Filling (`clip_06`):** both are `4.0s` clips under `~8.7s` and `~9.4s` narration. They hit the 2x slow-mo cap and freeze on the last frame. Fix: render `8s` takes, or shorten the narration.
- **Earth launch (`clip_02b`):** done. Uses the Gemini Flow single-core dart (no side boosters).
- **Mountain cutaway (`clip-02a`):** **rejected.** The rocket opens large delta wings that look silly. If we want the cutaway back, re-render in Flow with the wings and big fins removed from the prompt (smooth finless dart, or very small flush tail fins).

## 3. New scenes (need keyframes first)

- **Jupiter Dippers:** fusion scoops skimming amber lightning clouds to collect hydrogen.
- **Three Living Worlds:** orbital pull-back of green Venus (with Mercury), Earth and Mars, before the title card.

## 4. Retired assets (left on disk, unreferenced)

- `neon/clips/clip_07_h3.mp4` and `neon/storyboard/07-europa-alien-seafloor.jpg` (the Europa Question was removed 2026-12-11).
- `neon/clips/clip-02a-*` and `clip_02a_h3.mp4` (winged-rocket cutaway).

## Notes

- **Local MiniMax-H3:** the 02b test render hung at 0/4 sampling steps and was killed. Check GPU memory before retrying (~20 GB model plus ~14 GB text encoder).
- **Credits card** names Gemini Flow and MiniMax-H3. If a new local clip is added, no change is needed; if a different tool is used, update `assemble_trailer.py`.
