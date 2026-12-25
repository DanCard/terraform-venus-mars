# Neon handoff notes

## 2026-12-25 — NEW CANON: Passive "Orbital Sandbag / Colliding-Beam Ring" (Vesta-seeded) adopted at Mars
- **Recorded owner decision in `canon/decisions.md` & `canon/glossary.md` (2026-12-25):** Replaced Mars's fragile superconducting reverse-railguns & space-elevator tethers with a **Passive Orbital Sandbag / Colliding-Beam Ring (`5,000 → 20,000 km`, `12.1×` Mars area)** seeded in Phase 0 by capturing dry **4 Vesta** (`2.59 × 10²⁰ kg`, `Δv = 4.01 km/s`, `0.11%` of Mercury's Forge power over `50 yr`) into an `8,000 km` Mars orbit inside Vesta's `8,637 km` Roche limit, where Mars's tides shatter its remaining **`2.12 × 10²⁰ kg`** into a bone-dry ring (`1.04 million kg/m²` `10°`-grazing column, stopping boulders up to `115 m` wide—even intact `1-Mt` slugs—and `0.1–5 m` buckshot instantaneously).
- **New physics script & plan doc:** `neon/scripts/orbital_sandbag_ring_neon.py` and `neon/orbital-sandbag-ring-neon.md`:
  - Ring radiates `3.47 × 10²¹ W` from both faces at **`2,258 K`** (below rock boiling point; `SiO` vapor bound with Jeans `λ = 10.0` mid-ring), transfers `100%` of the `7.77 × 10¹⁶ N` braking force to move Mars to **`1.200 AU`** (`~62–66%` trailing / `34–38%` leading aim), and drains cooled gravel onto Mars at `≤3.5 km/s` (zero impact erosion).
  - Mars underneath (`2.6%` view factor) glows at `2,092 K` dry magma during delivery (`400–1,400`), freezes its mantle in `~335 yr` bare `T⁴`, cools & sculpts its top `1 km` crust in `~50–100 yr` via **Dry Churn & Terrace** (`~76 TW`), and opens for **The Filling** around **`~Year 1,850`** (`3,938 km`, `0.420 g`, `~45%` ocean, `1.200 AU`).
- **Anything affecting Opus (Opus Sync):** Please independently verify `neon/scripts/orbital_sandbag_ring_neon.py` (especially the `2,258 K` ring Jeans vapor retention, `62/38%` trailing/leading torque balance, `2.6%` view factor, and `~76 TW` Dry Churn & Terrace cooling) and update `opus/physics-opus.md` §13, `opus/story-bible-opus.md` (Ringwrights & `~Year 1,850` Mars Filling), and `opus/video-concept-water-worlds-opus.md`.

## 2026-12-24 — Physics & engineering plan for crashing Ganymede into Mars via mass accelerator
- **New proposal doc (`neon/ganymede-mars-crash-plan-neon.md`):** Full physics-backed plan for mounting a fusion-powered mass accelerator on Ganymede to push it out of Jupiter's orbit toward Mars while **also landing the accelerated propellant slugs on Mars** (does not change `canon/decisions.md` unless approved).
- **Backing scripts:**
  - `neon/scripts/ganymede_mass_accel_plan_neon.py`: Exact spiral integration of Ganymede climbing out of Jupiter (`1.07M → 26.5M km`, `v_muzzle = 27.0 → 7.8 km/s`) firing backward in Jupiter's Sun-relative `φ = 12°–60°` window so Jupiter's gravity slingshots the backward-fired slugs **`110°–150°` clockwise** onto pure retrograde (`270°`) Mars-crossing ellipses!
  - `neon/scripts/ganymede_mass_driver_check_neon.py`: 2D Jupiter-escape & heliocentric phase-window verification.
  - `neon/scripts/ganymede_mars_crash_neon.py`: Trade study of whole-wet vs. dry-core mergers, Leinhardt & Stewart (2012) `Q_R/Q*_RD` accretion retention, Roche limit, Mars spin-up tuning, D–D fusion reserves in Ganymede's ice (`2.33 × 10¹⁸ kg` D₂ = `2.81 × 10³² J` usable at 35% eff), and dry vs. steam-trapped cooling times.
- **Key verified numbers (Plan 1 — Dry-Core Spiral, `q = 1.50 AU`, zero Mars Ring needed):**
  - Strip Ganymede's `800 km` ice shell (`6.67 × 10²² kg`) first (`0.3%` = `2.1 × 10²⁰ kg` parked in Mars orbit as Snowbank; never drop excess ice on molten Mars or it causes a `357 km` Ice-VI ocean, drops gravity to `0.318 g`, and triggers a `1.4–3.4 Myr` steam trap).
  - Dry rock+Fe core (`8.15 × 10²² kg`) fires **`3.62 × 10²² kg`** (`44.4%`) as rock slugs to Mars (`8.2 km/s`, `2.7× v_esc²` safe accretion, `1,737 K` lava ocean, zero Earth-crossing risk), leaving a **`3.82 × 10²² kg`** Fe-rich core (`R = 1,333 km`) that impacts Mars at `7.39 km/s` (`95.8%` retention, `θ = 2.07°` prograde preserves `24.0 h` day, Fe core helps reignite dynamo).
  - Total dry mass delivered: **`7.44 × 10²² kg` (`91.2%` of dry Ganymede)** for `6.32 × 10³⁰ J` (`4.00 × 10²⁰ W` over `500 yr`, using only `2.3%` of Ganymede's own deuterium). New Mars: `3,531 km`, `0.391 g`, `1.605 AU` (or `1.511 AU` inward with Plan 2's `q = 0.25 AU` Ring-caught braking slugs); bare-magma `T⁴` freeze `~317 yr` + `~1,488–5,950 yr` passive crust lid (or `~100–200 yr` active dry quench).
- **Anything affecting Opus:** Proposal only; `canon/` is untouched unless the owner decides to adopt this or turn it into a standalone episode/alternate timeline.
- **Video production — *"THE GANYMEDE DROP"* (`202.4s`, `17` shots, `100%` FULL ANIMATED VIDEO `14/14` shots, zero stills, `1080p 24fps`):**
  - Script & breakdown: [neon/episodes/ganymede-drop-video-script-neon.md](episodes/ganymede-drop-video-script-neon.md).
  - Pipeline scripts: `neon/scripts/generate_ganymede_drop_audio_neon.py` (solo Steward `Emma` VO + `225s` D-minor Jovian synth score bed in `neon/audio/ganymede-drop/`), `neon/scripts/assemble_ganymede_drop_neon.py` (banners, HUDs, canon `20%`/`50%` watermarks, fixed `resolve_clip()` delimiter matching so `gd_03` never matches `gd_03a`/`gd_03b`, closing card credits `Google Flow (Omni 1.2 Flash · Veo 3.1 Lite)`), and `neon/scripts/render_ganymede_drop_clips_neon.py` (local MiniMax-H3 backup renderer).
  - All `14/14` 16:9 IMAX keyframes in `neon/storyboard/ganymede-drop/` + all `14/14` animated Google Flow `720p 8s` clips in `neon/clips/ganymede-drop/` (`gd_01_flow.mp4`..`gd_10_flow.mp4`, project `c6283d68-d775-4e6f-b454-dfed94619f8d`; `11` clips via `Omni 1.2 Flash` @ `24` cr + `3` glides `gd_05c`/`gd_07`/`gd_10` via `Veo 3.1 - Lite` @ `10` cr = `294` credits spent / `4` left, resets Dec 27).
  - **Finished 100% animated render:** `neon/out/ganymede-drop-20261225-001727.mp4` (`202.4s`, `1080p 24fps`, `14/14` live animated video; earlier Ken Burns animatics archived in `neon/out/archive/`).
- **Updated active-cooling & splash-mitigation physics (`neon/scripts/hot_mars_neon.py`, `neon/hot-mars-analysis-neon.md`, `neon/ganymede-mars-crash-plan-neon.md`):**
  - Proved a dry molten Mars **can** cool to a `1 km` ocean-ready crust in **`~370–450 yr`** (not `6,000 yr`): bare-magma mantle freeze is `~311–335 yr`, and the top `1 km` of hot solid rock holds only `5.6–7.0 × 10²⁶ J` (`~1,000×` less than the mantle), cooled in `~50–100 yr` via mechanical **Dry Churn & Terrace** (`~57–76 TW` to lift/expose `1 km` basalt to `800–1,200 K` vacuum radiation) or `~475 yr` via sunshaded hydrothermal quench (`240 W/m²`). Thus in canon, *The Ring* is strictly required for **hypervelocity impact erosion (`22–45 km/s` = `15×–62× v_esc²`)**, not cooling!
  - Added quantitative verdict on non-coilgun splash fixes: ground reverse mass drivers (`5–103 km` tracks, but `5%` waste heat melts Mars to `1,956 K` and `95%` power still needs orbital export), soft/gooey targets (`733–3,038 GPa` ram pressure vaporizes everything identically), deep holes (`242 Mt TNT` per `1 Mt` slug acts like a shaped-charge cannon & walls melt at `4,358 K`), and the **Passive Orbital Sandbag / Colliding-Beam Ring** (`4,500 → 30,000–50,000 km`, `28×–80×` Big Mars area radiating `3.5 × 10²¹ W` at `1,411–1,828 K`, zero coilguns, zero splash erosion, `100%` orbital braking!).

## 2026-12-13 — Trailer marked DONE, coupled Mercury-rock-to-Mars physics verified, Neon docs synced
- **Trailer status: DONE.** Owner signed off on the finished `99.1s`, `16`-shot (`11/11` animated video) trailer at `neon/out/the-long-garden-trailer-20261212-170821.mp4`. Marked complete in `neon/clip-backlog.md`, `neon/movie-trailer.md`, `neon/veo-production-sheet.md`, and `neon/open-questions.md`.
- **New physics verification script (`neon/scripts/mercury_rock_mars_neon.py`):** Exact coupled 2-planet spiral integration (Mercury `0.387 → 0.723 AU` firing rock retrograde onto Mars-crossing ellipses while Mars simultaneously spirals `1.524 → 1.200 AU`):
  - **Mercury mass drivers (with Quaoar's ~4% assist):** fires **`4.20 × 10²² kg`** (`12.7%` of Mercury, `1.33 billion t/s`) at `108.4 → 74.3 km/s` (avg `91.4 km/s`), requiring `1.75 × 10³² J` (`5.54 × 10²¹ W` = `1.45 × 10⁻⁵ L_Sun` over `1,000 yr`). Without Quaoar: `4.38 × 10²² kg` (`13.3%`), `5.78 × 10²¹ W`.
  - **Mercury at Venus (`~Year 1,500`):** arrives at `87.3%` mass (`2.88 × 10²³ kg`), radius `~2,268 km` (`~172 km` mean depth mined), spanning **`0.87°`** from `300,000 km` vs. the Sun's `0.74°` (**total solar eclipses still work!**), raising `8.2×` Earth's Moon tides.
  - **Huge Mars braking synergy:** Mercury's retrograde rock arrives head-on at `39.8 → 51.1 km/s` (avg `45.0 km/s`) and supplies **`64–77%` of Mars's entire orbital braking budget** to `1.20 AU`! That relaxes the Jovian Stream's perihelion from `0.25 AU` to **`0.64 AU`**, cuts Jovian launch energy by **13%** (`3.58 → 3.10 × 10³¹ J`), and keeps Mars's combined Ring catch load at **`3.50 × 10²¹ W`** (`31.3×` Mars-area `1,500 K` radiators — virtually unchanged from the old `32×`!).
  - **New Mars:** `9.58 × 10²³ kg` (`1.49×` old Mars), radius **`3,938 km`**, surface gravity **`0.420 g`**, burying Olympus Mons **`548 km`** deep.
  - **Conserved Jovian ice:** `100%` of the `1.19 × 10²³ kg` ice from Ganymede, Callisto, and Europa is saved (zero wasted into the Sun). Venus's `2.1 × 10¹⁹ kg` H₂ can come from either (A) a tiny `0.16%` conserved-ice streamlet split at Mercury/Venus (`~6 days` of Mercury's power swarm), or (B) doubling Jupiter's deuterium-powered Dippers (`4.2 × 10¹⁹ kg` total H₂ for Mars + Venus, leaving `100%` of Jovian ice untouched).
  - **Confirmed: keep Mars's Ring catchers.** Written up in full in `neon/hot-mars-analysis-neon.md`, backed by `neon/scripts/hot_mars_neon.py`. Checked direct crashes without catchers (`3.45 × 10²¹ W` over `1,000 yr`): Mars heats to **`4,358 K`** (rock-vapor mini-star shining `90.2×` brighter than the Full Moon from Earth at `0.20 AU`), `22–45 km/s` impacts carry **`15×–62×`** Mars's escape energy (severe impact erosion instead of growth), and growing a `780 m` solid crust lid afterward adds **`~5,950 yr`** dry (or **`~1.43 Myr`** at `1.20 AU` net `115 W/m²` if water triggers a `280 W/m²` steam trap).
- **Synced all Neon docs to 2026-12-12 canon + Opus continuity notes:** updated `neon/outline.md`, `neon/movie-trailer.md`, `neon/video-concept-water-worlds.md`, `neon/veo-production-sheet.md`, `neon/open-questions.md`, and `neon/clip-backlog.md` (removed stale Ice Stream / ice river / Dowry / Europa references, separated Lane CO₂ vs. Stream rock, Olympus Mons watched from the Ring, Mars Schism dated `Year 2,000+`, Jupiter stripped of its four Galilean moons rather than totally moonless).
- **Anything affecting Opus (Opus Sync Checklist):**
  1. Independently verify `neon/scripts/mercury_rock_mars_neon.py` (especially the coupled `0.64 AU` Jovian Stream relaxation, `3,938 km` / `0.420 g` Mars, `31.3×` Ring radiators, and `0.87°` Mercury eclipse) in an `opus/scripts/` script.
  2. Update `opus/physics-opus.md` §13–15, `opus/story-bible-opus.md`, `opus/video-concept-water-worlds-opus.md`, and `opus/handoff.md` for:
     - **2026-12-12 Mercury rock-to-Mars switch** (retiring the Ice Stream / ice river).
     - **2026-12-11 removal of *The Europa Question*** and *the Europan Conservancy* (Novella 2 slot now open).
     - **Venus hydrogen delivery choice** (Option A tiny conserved-ice streamlet vs. Option B doubled Jupiter Dippers).
- **Off-topic "What If?" bonus episode + animatic video built:**
  - Story & script: [neon/episodes/what-if-hot-mars-neon.md](episodes/what-if-hot-mars-neon.md) (*"Gravity Is Free"*) & [neon/episodes/hot-mars-video-script-neon.md](episodes/hot-mars-video-script-neon.md).
  - Pipeline scripts: `neon/scripts/generate_hot_mars_audio_neon.py` (3-voice `edge-tts`: `Emma` Steward, `Andrew` Vance, `Brian` `@QuenchKing` + 130s synth score bed in `neon/audio/hot-mars/`), `neon/scripts/assemble_hot_mars_neon.py` (13 shots, Ken Burns still fallback + auto-upgrade to `neon/clips/hot-mars/hm_*.mp4`, reuses `clip_05_h3.mp4`, animated `5,950 → 1,427,640 YEARS` HUD odometer, canon 20%/50% watermarks), and `neon/scripts/render_hot_mars_clips_neon.py` (local MiniMax-H3 batch renderer via ComfyUI).
  - Assets & render: 9 IMAX keyframes in `neon/storyboard/hot-mars/hm_01.jpg..hm_09.jpg`; **100% FULL ANIMATED VIDEO (`10/10` visual shots, zero stills)** built at **`neon/out/hot-mars-gravity-is-free-20261213-090023.mp4`** (`114.3s`, `1080p 24fps`, closing card credits `Gemini Flow · MiniMax-H3`):
    - Google Flow (`Omni 1.2 Flash`, `720p` `8s`, `24 credits/clip`, `144` spent / `848` Pro credits left): `hm_01_flow.mp4`, `hm_02_flow.mp4`, `hm_03_flow.mp4` (tiny Earth fixed), `hm_04_flow.mp4`, `hm_06_flow.mp4`, `hm_09_flow.mp4`.
    - Local MiniMax-H3 (`896×512` `8s`): `hm_05_h3.mp4` (owl/sunglasses), `hm_07_h3.mp4` (gold ice-yacht), `hm_08_h3.mp4` (supersonic steam front), `hm_03_h3.mp4` (kept alongside Flow take), + reused `clip_05_h3.mp4`; remaining local H3 batch (`hm_01`, `hm_02`, `hm_04`, `hm_06`, `hm_09`) continues in parallel for side-by-side comparison.
- **Canon Era I Episode 1 (*"First Shot at the Terminator"*, Mercury, `YEAR +25` — Option B: 100% Pure Robots + Solo Steward):**
  - Backing engineering script: `neon/scripts/mercury_mass_driver_neon.py` (`3.39 km/s` zero-air landing = `1,650 t` Methalox lander for `500 t` seed smelter; `703 K` sunlit vs `100 K` shadow; `0.26 m/s` sunrise crawl; `12 km` prototype coilgun firing `1 t` at `10 km/s`, `425 g`, `2.40 s`, `58.8 GJ` / `49 GW` peak, `4.17 MN` recoil; `+15 K` sun-leak `82.2 mm` rail buckle vs `5 mm` gap; `55.7 t` emergency LN2 quench; full-scale `120 km` `5,000 g` `108.4 km/s` canon Forge drivers).
  - Narrative & video script (updated to 100% pure robots, zero humans on Mercury at `YEAR +25`): [neon/episodes/first-shot-mercury-neon.md](episodes/first-shot-mercury-neon.md) & [neon/episodes/first-shot-mercury-video-script-neon.md](episodes/first-shot-mercury-video-script-neon.md).
  - Audio & assembly scripts: `neon/scripts/generate_first_shot_audio_neon.py` (solo Steward `Emma` mission log + 175s C-minor thriller pulse bed in `neon/audio/first-shot-mercury/`) and `neon/scripts/assemble_first_shot_neon.py` (14 shots, Ken Burns fallback + auto-upgrade to `neon/clips/first-shot-mercury/fm_*.mp4`, animated Sector 7 `82.2 mm → 0.3 mm` LN2 quench alignment HUD, reuses `clip_04_rock_h3.mp4`, canon 20%/50% watermarks).
  - Assets & render: 10 pure-robot IMAX keyframes in `neon/storyboard/first-shot-mercury/fm_01.jpg..fm_10.jpg` (prior human/chair takes archived in `storyboard/first-shot-mercury/archive/`) and **100% FULL ANIMATED VIDEO (`11/11` visual shots, zero stills, `145.8s`, `1080p 24fps`)** rendered at **`neon/out/first-shot-mercury-20261213-100333.mp4`** (`10` Google Flow `Omni 1.2 Flash 720p 8s` clips `fm_01_flow.mp4..fm_10_flow.mp4` = `240` credits spent / `608` Pro credits left + reused `clip_04_rock_h3.mp4`, 3.5s punchy intro card with zero monologue on black).
- **Next up:** Produce *"First Shot at the Terminator"* (audio + 10 keyframes + animatic / Flow+H3 clips) or Opus sync!

## 2026-12-12 (late afternoon) — Mercury rock-to-Mars canon switch, female VO, copper Venus oceans, basalt-cliff Shepherd, small-rocket launch
- **New canon decision (`canon/decisions.md` + `canon/glossary.md`, 2026-12-12):** Owner replaced *the ice river* (firing caught Jovian ice into the Sun) with **Mercury mass drivers firing ~13% of Mercury's own rock (`~4.3×10²² kg`) retrograde at ~107→74 km/s (avg ~91 km/s) toward Mars**, pushing Mercury outward to Venus (0.723 AU) while delivering iron-rich mass head-on to Mars (~40–46 km/s) and conserving all Jovian ice for Mars and Venus.
  - **Anything affecting Opus:** Please verify the integrated Mercury→Mars retrograde rock stream, Mars Ring radiator budget (~40–46 km/s arrival vs 28.3 km/s Jovian rock), Mercury's solar-swarm power (~5.7×10²¹ W over 1,000 yr), and Venus's hydrogen delivery (replacing the Ice Stream Dowry) in a new Opus physics script, and update `opus/physics-opus.md` §14–15 and `opus/story-bible-opus.md`.
- **Smaller-rocket Earth launch (`clip_02a_finless_h3.mp4` + `clip_02b_fins_flow.mp4`):** Split into a 2-shot sequence so zero fins ever appear inside the maglev tube: Shot 3 (`clip_02a_finless_h3.mp4`, 5.2s local H3 from `02a2-earth-maglev-cutaway-small-rocket.jpg`, narrated, strictly finless dart with cyan induction waves and zero flame inside the tube) cuts directly into Shot 4 (`clip_02b_fins_flow.mp4`, 720p Flow exterior summit breakout where small tail fins unfold only in open air). Earlier big-rocket and early-fins continuous takes archived in `clips/archive/`.
- **All 3 new clips finished & wired (100% full-video trailer, 11/11 video shots, 99.1s):**
  - `clip_10_h3.mp4` (8.0s basalt-cliffs Great Shepherd from `10c-titan-shepherd-tides-venus-cliffs.jpg`, 30m copper-amber waves, steady `MERCURY` & `TITAN` labels, narrated).
  - `clip_04_rock_h3.mp4` (8.0s Mercury mass drivers firing iron-rock slugs toward Mars from `04b-mercury-mass-driver-rock-mars.jpg`, narrated).
  - `clip_02a_finless_h3.mp4` (5.2s strictly finless maglev tube ascent from `02a2-earth-maglev-cutaway-small-rocket.jpg`, narrated).
- **Closing card copyright:** Split onto its own line at **50% opacity** (`white@0.50`) per owner request (recorded in `canon/decisions.md`).
- **Narration audition (`neon/audio/`):** Switched to female high-pitch voice **Emma** (`en-US-EmmaMultilingualNeural`, pitch `+8Hz`; male Andrew backup in `neon/audio/archive/male_andrew/`). Updated `vo_06_filling.mp3` (explicit Venus CO₂ + Jupiter hydrogen → water), `vo_09_mercury.mp3` (mass drivers firing Mercury's rock toward Mars), and added `vo_10b_shepherd.mp3` (Titan's 8-year passes).
- **Venus oceans & Great Shepherd:** Added seamless copper/amber-gold ocean recolor (`ocean_tint`) to Shot 12 (`clip_09`). Replaced Earth pier / seawall on Shot 13 (`clip_10`) with natural basalt cliffs + copper-amber waves (`10c-titan-shepherd-tides-venus-cliffs.jpg`) and added `MERCURY` + `TITAN` labels (`build_callout_filters` now supports multiple callouts). Archived old `clip_10_h3.mp4` and old ice-river `clip-04-Railgun…mp4` to `clips/archive/`.
- **Slide 1 copyright:** Moved Shot 1's single moving 20%-opaque copyright notice closer to center (`y = 0.65`) via `watermark_path` on `Shot`.
- **Gitignore:** Added `archive/` and `*.mp4` to `.gitignore` and untracked previously committed MP4s (`c319da8`); all local clips/archives remain intact on disk.

## 2026-12-12 (afternoon) — Alien Venus snow clip, YEAR +N labels, 20% watermark rule
- **Alien Snow on Venus (`clip_03_h3.mp4`):** generated new alien keyframe `storyboard/03b-venus-co2-snow-alien.jpg` (sulfur sky, hexagonal sun-shade lattice, black basalt with glowing lava cracks, pink dry-ice drifts) and rendered an 8.0s MiniMax-H3 clip (`h3-clip03b-venus-snow-alien-896_00001_.mp4`). Archived old Earth-like `clip_03_h3.mp4` to `clips/archive/clip_03_h3_v1_earthlike.mp4` and swapped in the new render.
- **Timeline labels:** every banner now reads `YEAR +N` (epoch 2026); the Venus ocean shot adds `2026 + 1,550 = 3,576  ·  THE WEDDING OF MERCURY`. Recorded in `canon/decisions.md`.
- **Watermark rule updated to 20% opacity everywhere** (clips + text-only cards). Text-only cards carry exactly ONE slowly moving `"© 2026 Daniel Cardenas · All rights reserved"` notice at 20% opacity (closing card keeps its own line, no duplicate). Updated `assemble_trailer.py`, `canon/decisions.md`, and `AGENTS.md`.
- **Current build:** `neon/out/the-long-garden-trailer-20261212-150939.mp4` (95.2s, 15 shots).
- **In progress:** smaller-rocket Earth launch still saved as `storyboard/02a2-earth-maglev-cutaway-small-rocket.jpg`, local 8s H3 render (`clip02-small-rocket-896`) running now; Venusian remake still for Great Shepherd (`clip_10`) being generated next.

## 2026-12-12 (midday) — Ocean shot: Mercury label/tint/egg; clips 05 & 06 at 8s
- Venus ocean shot (`clip_09-Waves…9e3b7347.mp4`, resolved via `clip_09.mp4`): `assemble_trailer.py` has new `Shot` fields `callout`, `tint`, `warp` (`build_callout_filters`, `build_tint_filters`, `build_warp_filters`). Mercury gets a centred "MERCURY" label, a copper tint (corona excluded) and a ~16% tilted egg stretch. Positions are fixed fractions because Mercury barely moves in that clip. Slight orange fringe on the corona edge at times; minor.
- Owner decisions recorded in `canon/decisions.md`: no Mars dot; no chunks carved from Mercury (conflicts with 2026-12-06); egg shape ok.
- Copied the 8s local renders to `clips/clip_05_h3.mp4` and `clips/clip_06_h3.mp4`; old `clip-05-Spacecraft…` and `clip_06.mp4` moved to `clips/archive/`. Narration (8.7s/9.4s) now needs only ~1.1x slow-down.
- Build: `neon/out/the-long-garden-trailer-20261212-121138.mp4` (95.2s).
- Still open: snow clip (03) looks Earth-like, wants a sci-fi re-render; smaller-rocket still for the Year 12 launch.

## 2026-12-12 — Watermark
- Added a "© Daniel Cardenas" watermark in `assemble_trailer.py` (`build_watermark_filter`, `WATERMARK_PATHS`): 25% opacity, small, drifts very slowly, different position/direction per clip (8 paths cycled). Title card has its own 25% drifting copy; closing card reads "© 2026 Daniel Cardenas · All rights reserved". Burned in at assembly only; never regenerate clips for it (owner: low priority). Rule recorded in `canon/decisions.md` and in `CLAUDE.md`/`AGENTS.md`.
- `COPYRIGHT.md` still says "Danny"; owner hasn't asked to change it.

## 2026-12-12 (latest) — Backlog items 03 and 10 added
- Rendered locally and added to the trailer: `clip_03_h3.mp4` (Snow on Venus, weak/static) and `clip_10_h3.mp4` (Great Shepherd, strong). Build: `neon/out/the-long-garden-trailer-20261212-072522.mp4` (90.3s, 15 shots). `clip-backlog.md` refreshed.

## 2026-12-12 (later) — Continuous local H3 launch shot
- Rendered `neon/clips/clip_02_continuous_h3.mp4` locally (896x512, 8.0s, 192 frames, ~39 min, i2v from `storyboard/02a-earth-maglev-cutaway.jpg`): cutaway -> exterior breakout -> small tail fins unfold after clearing the peak, no fins in the shaft. It replaces the two Year 12 shots (02a cutaway + 02b Flow eruption) in `assemble_trailer.py`. Build: `neon/out/the-long-garden-trailer-20261212-010354.mp4` (82.3s).
- Owner says the rocket in `02a-earth-maglev-cutaway.jpg` is too large relative to the mountain. A smaller-rocket still is wanted (cloud image generator was out of quota; try Flow images or local Qwen-Image-2.1 Turbo), then re-render the clip.
- Flow Extend plan prompts (two-part) are in `veo-production-sheet.md` ("Clip 02-two-part") if wanted.
- Lesson: ComfyUI jobs can't resume; don't kill the server mid-render.

## 2026-12-12 — Flow 02b with unfolding fins is in the trailer
- Owner generated a new Flow clip with small stabilizer fins that unfold and liked it. Saved as `neon/clips/clip_02b_fins_flow.mp4` (4s, 720p); the old `clip_02b_Rocket…25ac1966.mp4` is no longer used.
- `assemble_trailer.py` now uses it for the Year 12 shot. New build: `neon/out/the-long-garden-trailer-20261212-000133.mp4` (79.1s); the previous build was archived.
- Removed the word "finless" from `veo-production-sheet.md` prompts (it contradicted unfolding fins). The local H3 candidate `clip_02b_h3_fins_candidate.mp4` stays unused.
- **Later:** added the mountain cutaway (`clip_02a_h3.mp4`, local H3) as shot 3a before the fins eruption (3b); VO moved onto the cutaway. New build `neon/out/the-long-garden-trailer-20261212-000841.mp4` (83.1s, 14 shots). The H3 cutaway rocket is small and its fins aren't visible; a Flow re-render of 02a with the updated prompt could improve it.
- Credit card still says "Video: Gemini Flow · Local Video: MiniMax-H3"; unchanged.

## 2026-12-11 (night) — Local H3 retry of 02b with fins
- **The earlier "stuck at 0/4" local render was probably just slow:** 896x512 takes ~12.8 min (192 s/step). It was killed too early. ComfyUI via `orn/start_comfy.sh` works fine.
- Rendered `neon/clips/clip_02b_h3_fins_candidate.mp4` (896x512, 5.2s, image-to-video from `storyboard/02b-earth-maglev-eruption.jpg`; the prompt asked for small flush fins). It looks good (plasma airlock, smooth dart, Mach ring, smoke), but **the fins do not visibly unfold**: it stays a finless dart. Not added to the trailer; the trailer is unchanged.
- Next options: reroll with another seed or stronger fin wording, or use as-is if the owner prefers it over the Flow 02b.

## 2026-12-11 (later) — Earth launch shot reworked; videos now versioned

### What changed
- **Earth launch (Year 12) is now a single shot** using the new Gemini Flow render `neon/clips/clip_02b_Rocket_launching_from_undergroun…_25ac1966.mp4` (single-core dart, no side boosters, Mach cone). The shot is `4.0s` and plays at normal speed.
- **Tried and rejected:** a 2-shot launch (mountain cutaway `clip-02a-Rocket…ede84253.mp4` → eruption `02b`). The `02a` rocket deploys large delta wings that look silly, so it is **not used**. Narration is back to one line (`vo_02_earth.mp3`: "It begins on Earth, launching machines into space.").
- **Fins:** the owner liked the idea of fins unfolding only if they look sensible (small stabilizers, not wings). If the mountain-cutaway shot is wanted again, re-render it in Gemini Flow with the prompt in `neon/veo-production-sheet.md` (Clip 02a) and **change "heavy armored titanium stabilizer fins snap open" to "no wings; the rocket stays a smooth finless dart"** (or very small flush tail fins).
- **Local render (abandoned):** a MiniMax-H3 test of 02b with unfolding fins (ComfyUI via `/home/dcar/projects/orn/start_comfy.sh`) sat at 0/4 sampling steps for 8+ minutes and was killed. No local 02b clip exists. If retrying, check GPU/VRAM state first (the model loads ~20 GB plus a ~14 GB text encoder).
- **Current build:** `neon/out/the-long-garden-trailer-20261211-232809.mp4` (`79.1s`, 13 shots). Older renders are in `neon/out/archive/`.
- **Video versioning (owner preference):** never overwrite renders. `assemble_trailer.py` writes `neon/out/the-long-garden-trailer-YYYYMMDD-HHMMSS.mp4` and moves older `.mp4` renders into `neon/out/archive/`. Recorded in `canon/decisions.md`.
- **Closing credit card:** "Created with Gemini Neon" / "Video: Gemini Flow · Local Video: MiniMax-H3".

### Ideas not yet done
- Full list of clips to add or upgrade is in `neon/clip-backlog.md`. Highlights:
- Add `clip_03` (Snow on Venus) and `clip_10` (Titan Shepherd Tides) to the trailer; storyboards exist, videos do not.
- `clip_05` (Ring) and `clip_06` (Filling) are `4s` clips stretched under `~8.7s`/`~9.4s` narration; re-render at 8s or shorten the VO.

## 2026-12-11 — Removed *The Europa Question* (No Life Found on Europa)

### What changed
- Recorded the owner's decision in `canon/decisions.md` and struck through **The Europa Question** and **The Europan Conservancy** in `canon/glossary.md`.
- Removed the "found life beneath Europa's ice and unmade it anyway" storyline across Neon's docs and trailer pipeline:
  - `neon/outline.md`, `neon/open-questions.md`, `neon/movie-trailer.md`, `neon/veo-production-sheet.md`
  - `neon/scripts/generate_narration.py`, `neon/scripts/assemble_trailer.py`
  - Deleted `neon/audio/vo_03_europa.mp3`, updated `neon/audio/vo_04_ring.mp3`, added closing credit card (`Created with Gemini Neon` / `Video: Gemini Flow · Local Video: MiniMax-H3`), and updated `assemble_trailer.py` to write timestamped filenames (`neon/out/the-long-garden-trailer-YYYYMMDD-HHMMSS.mp4`) and automatically move older renders into `neon/out/archive/`. Current build (`81.9s`, 8/8 active clips): `neon/out/the-long-garden-trailer-20261211-2309.mp4`.
- Note: Retired assets `neon/clips/clip_07_h3.mp4` and `neon/storyboard/07-europa-alien-seafloor.jpg` were left on disk (unreferenced) unless the owner wants them deleted.

### Anything affecting Opus
- **Physics unchanged:** Jupiter's four Galilean moons remain lifeless and are all unmade as planned (`0.415 g`, `3,880 km` Mars).
- **Opus cleanup needed:** `opus/story-bible-opus.md` (Episode *THE EUROPA QUESTION*, Novella 2, the Europan Conservancy, themes/open choices), `opus/physics-opus.md` §13 ("Spare Europa" row), and `opus/handoff.md` still reference *The Europa Question* and should be updated by Opus in its next session.
- **Open story slot:** Novella 2 and the first beat carrying *"the AI's goals going stale"* theme are now open for a new Era I/II conflict.

## 2026-12-06 (Update 3 — Dramatic Additions & Theatrical Movie Trailer)

### What changed
- Added the owner's requested dramatic layers across `neon/outline.md` and `neon/open-questions.md`:
  1. **Era I Earth Turmoil:** Mass AI job loss & anti-AI backlash (explaining why **The Earth Assembly** charters **The Steward** off-world and uses **The Forge Compact** as a social pressure valve), plus **rampant unregulated genetic engineering** in **Africa** (heat/drought bio-clades), **Russia** (cold/radiation/longevity cryo-lineages), and beyond—creating the *"Change the Planets vs. Change Ourselves"* ideological clash and seeding the adapted pioneers/ecosystems of Mars and Venus.
  2. **The Hammer's Gambit (Era IV Climax):** A charismatic **Hammer** leader sabotaging a **Titan** pass / **Shade** sector to threaten **Mercury**'s orbit over Venus while `60×` **Shepherd Tides** slam the coasts—giving Era IV (*The Great Shepherd*) a ticking-clock thriller climax to replace the retired *Anvil*.
  3. **Grief for Erased Worlds & The Martian Schism:** Burying **Olympus Mons** `490 km` deep, Jupiter as *"the bare king,"* sharp human antagonists, and young finished **Mars** (`Year 1,500+`) debating whether to defend Venus or build starships.
- Created **`neon/era1-earth-turmoil.md`**: Expanded Era I Earth story context (AI job-loss shockwave driving The Steward's off-world charter & The Forge Compact, rampant African/Russian genetic engineering booms, and "Change Ourselves vs. Change the Planets" clash) plus 4 high-sci-fi visual concepts for replacing the overly contemporary `02-earth-bio-turmoil.jpg`.
- Created **`neon/movie-trailer.md`**, **`neon/veo-production-sheet.md`**, **`neon/scripts/render_solar_zoom.py`**, **`neon/scripts/generate_narration.py`**, and **`neon/scripts/assemble_trailer.py`**:
  - Strictly chronological **Option A** theatrical trailer (`neon/out/the-long-garden-trailer.mp4`, `86.2s`, `1920x1080 @ 24fps`, **9/9 live animated video** — zero stills left!): Opening question → CPU-rendered labeled Solar System orbital zoom (`clip_00_solar_zoom.mp4`) → Year 12 Earth maglev launch → Year 300 Europa (`clip_07_h3.mp4`, local 720p MiniMax-H3) → Year 980 Mars Ring catcher & space elevator → Year 1,380 Bare Jupiter (`clip_08_h3.mp4`, local 720p MiniMax-H3) → Year 1,450 Mars Filling iron-red ocean → Year 1,550 first green grass & iron-red sea on Mars (`clip_01_h3.mp4`, local 720p MiniMax-H3) → Venus & Mercury tease → **THE LONG GARDEN**.
  - Per-shot neural narration (**The Steward**, `edge-tts` `en-US-AndrewMultilingualNeural`) + synthesized D-minor ambient score bed + minimalist `PLANET · YEAR` lower-left cinema banners.
  - **Complete 10/10 16:9 cinematic storyboard deck** (plus alternate Era I & Olympus Mons stills) in `neon/storyboard/` (numbered 1-to-1 with `clip_01`..`clip_10`; newest frames generated locally via Qwen-Image-2.1 Turbo on Strix Halo ROCm):
    - `01-mars-grass-opening.jpg` (Cold Open & Finale — barefoot traveler holding *The Long Letter* on red Martian bluffs turning green under a broken golden Ring)
    - `02a-earth-maglev-cutaway.jpg` (Era I tight-bore steep underground superconducting maglev launch barrel hugging a flush-finned rocket — zero flame inside tube)
    - `02b-earth-maglev-eruption.jpg` (Era I live-action IMAX rocket erupting from glowing coastal mountain maglev shaft through plasma airlock in a Mach shockwave)
    - `02-earth-bio-turmoil.jpg` (Alternate Era I Lagos bio-underground & anti-AI protests)
    - `03-venus-co2-snow.jpg` (Era I Snow on Venus beneath L1 shade mirrors)
    - `04-mercury-ice-river.jpg` (The Forge firing faceted blue-white icebergs into the Sun beneath golden Dyson rings)
    - `05-mars-ring-catcher.jpg` (The Ring — orbital reverse-railgun catching moon-rock slugs, blazing 1,500 K heat radiators, and descending space-elevator cars over Mars; alternate cliff view kept at `05b-mars-ring-olympus.jpg`)
    - `06-mars-filling-waterfalls.jpg` (The Filling — orbital Ring pouring silver torrents into iron-crimson newborn Martian seas)
    - `07-europa-alien-seafloor.jpg` (The Europa Question — submersible floodlights revealing fragile cyan-gold bioluminescent life beneath miles-thick fractured ice)
    - `08-jupiter-bare-king.jpg` (The Bare King — colossal moonless Jupiter ringed only by the ghostly glowing dust-and-ember ribbon of The Stream)
    - `09-venus-mercury-eclipse.jpg` (The Wedding — Mercury totally eclipsing the Sun over black-sand Venus)
    - `10-titan-shepherd-tides.jpg` (The Great Shepherd — Titan looming over Shepherd Tides & Titan-night lovers)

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
