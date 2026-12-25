# Decisions Log: THE LONG GARDEN

The owner's decisions, newest first. **This file is canon.** Agents read it at the start of every session and never contradict it. To change a decision, propose it to the owner. Once approved, add a new entry, and mark the old one superseded rather than deleting it.

Format: `date | decision | why | source`.

---

## Current decisions

### 2026-12-25
- **Passive "Orbital Sandbag / Colliding-Beam Ring" (seeded by shattering Vesta inside Mars's Roche limit) replaces precision coilgun catchers & tethers at Mars** (updating the 2026-12-06 Ring design). In Phase 0 (`~Years 350–400`), dry basalt-and-iron **4 Vesta** (`2.59 × 10²⁰ kg` at `2.36 AU`) is moved to an `8,000 km` Mars orbit (`Δv = 4.01 km/s`, `0.11%` of Mercury's Forge power over `50 yr`) inside its `8,637 km` Roche limit, where Mars's tides shatter its remaining **`2.12 × 10²⁰ kg`** into a ready-made **`5,000 → 20,000 km` (`12.1×` Mars area)** bone-dry Sandbag Ring (grazing `10°` column **`1.04 million kg/m²`**, stopping projectiles up to `115 m` wide—even intact `1-Mt` slugs—and `0.1–5 m` buckshot instantaneously). Instead of fragile superconducting reverse-railguns and space-elevator tethers, incoming `22–45 km/s` Jovian and Mercury rock streams smash tangentially (`≤10°`) into the blazing Saturn-like ring, radiating **`3.47 × 10²¹ W`** directly to deep space at **`2,258 K`** (below rock boiling point, `SiO` vapor gravitationally bound), transferring `100%` of the `7.77 × 10¹⁶ N` braking force to move Mars to **`1.200 AU`** (via `~62–66%` trailing / `34–38%` leading aim), and draining cooled gravel gently onto Mars at `≤3.5 km/s`. Underneath (`2.6%` view factor), dry Mars glows at `2,092 K` during delivery (`400–1,400`), freezes its mantle in **`~335 yr`** bare `T⁴`, cools & sculpts its top `1 km` crust in **`~50–100 yr`** via active **Dry Churn & Terrace** (`~76 TW`), and receives **The Filling** around **`~Year 1,850`** (`3,938 km`, `0.420 g`, `~45%` ocean, `1.200 AU`). *(Note: Vesta returns from retirement as the Ring Seed rather than a Venus tug!)* *Why: eliminates ultra-fragile millimeter-precision orbital coilguns and space elevators while still preventing `22–45 km/s` hypervelocity impact erosion, with only a ~350-year active cool-down delay.* Details: `neon/orbital-sandbag-ring-neon.md`, `neon/scripts/orbital_sandbag_ring_neon.py`, `neon/scripts/hot_mars_neon.py`. *(source: neon session)*

### 2026-12-12
- **Mercury moves outward by firing pieces of its own rock retrograde toward Mars via mass drivers** (superseding the 2026-12-06 *ice river* / caught-ice propellant decision). No Jovian ice is wasted into the Sun; all ice stays available for Mars's oceans, Venus's hydrogen, and habitats. Firing ~13% of Mercury's mass (~4.3×10²² kg) backward at ~107→74 km/s (avg ~91 km/s) pushes Mercury outward to Venus (0.723 AU) while sending iron-rich rock onto a retrograde transfer arriving head-on at Mars (~40–46 km/s), adding mass and helping brake Mars toward 1.2 AU. Needs ~1.8×10³² J (~5.7×10²¹ W over 1,000 yr from Mercury's solar power swarm). *Why: owner wants valuable ice saved for Mars rather than vaporized into the Sun, and prefers mass drivers firing Mercury's rock toward Mars. Opus to back full integrated numbers with a script next session.* *(source: neon session)*
- **Watermark opacity is now 20% (80% transparent) everywhere**: clips, text cards and the title card. Supersedes the 25% figure in the entry below. Set once via `WATERMARK_OPACITY` in `neon/scripts/assemble_trailer.py`. *(source: neon session)*
- **Text-only cards carry exactly ONE copyright notice: a slowly moving "© 2026 Daniel Cardenas · All rights reserved" (20% opaque; was 25%).** The closing card prints its own static copyright line at **50% opacity** and gets no second one. *(source: neon session)*
- **Story years are counted from 2026 and shown as "YEAR +N"** (e.g. "YEAR +1,550"). The Venus ocean shot adds the math: `2026 + 1,550 = 3,576`. *Why: owner wants viewers to read the labels as years from now.* *(source: neon session)*
- **Mercury in the Venus ocean shot is labelled "MERCURY", tinted copper (not Moon-grey), and drawn slightly egg-shaped (tidally stretched).** Mars is not shown as a distant dot. *(Note: later on 2026-12-12 the owner overturned "no crust mining" in favor of firing ~13% of Mercury's rock toward Mars; gravity still keeps Mercury spherical/slightly tidally prolate, with strip-mine canyons on its surface.)* *Why: owner wants Mercury to read as its own world, not our Moon.* *(source: neon session)*
- ~~**Every trailer video clip carries a small, semi-transparent (75% transparent, 25% opaque), very slowly moving "© Daniel Cardenas" watermark.** The title card has a 25%-opaque drifting copyright too, and the closing card reads "© 2026 Daniel Cardenas · All rights reserved". Implemented in `neon/scripts/assemble_trailer.py`. *Why: owner wants attribution on all footage.* *(source: neon session)*~~ *(superseded: opacity now 20%)*
- **Never delete old clips; move superseded clips to `neon/clips/archive/`.** Same rule as renders: keep earlier versions, just move them out of the active folder. *Why: owner preference.* *(source: neon session)*

### 2026-12-11
- **Never overwrite rendered videos; version new renders and archive older ones.** Each new video render gets a new timestamped filename (e.g. `the-long-garden-trailer-YYYYMMDD-HHMMSS.mp4`), and older renders are moved into `out/archive/` (e.g. `neon/out/archive/`). *Why: owner prefers keeping earlier video versions archived instead of overwriting them.* *(source: neon session)*
- **The Europa Question is removed (no life found on Europa).** The plotline about discovering life beneath Europa's ice and unmaking it anyway is cut, and **the Europan Conservancy** is retired. Jupiter's four Galilean moons are lifeless and remain unmade as planned (`0.415 g`, `3,880 km` Mars). *Why: owner decision to remove the "found life on Jupiter's moon, kill it anyway" storyline.* *(source: neon session)*

### 2026-12-06
- **Mercury's dowry replaces the tankers.** Venus's hydrogen comes from Ice Stream water split at Mercury, railgunned to Venus and taken in by skyhooks (~1,400–1,450). No ships. *Why: removes a 250,000-ship fleet; the ice is already arriving.*
- ~~**The Forge fires caught ice, not Mercury's crust.** Only 7.3×10²² kg of ice is sent (64% of Ganymede's + Callisto's); each tonne pushes twice (caught, then fired). Mercury keeps its whole mass. The "dust river" becomes the **ice river**. The rest of the ice stays parked at Jupiter. Details: `opus/scripts/mercury_fast_opus.py` §4.~~ *(superseded 2026-12-12: Forge mass drivers fire ~13% of Mercury's own rock retrograde toward Mars so no ice is wasted into the Sun)*
- **The Anvil is removed** (the Steward dropping Himalia on a living Mars, and the evacuation). *Why: to simplify the story.*
- **Fast Venus (adopted). Nothing depends on Venus's move.**
  - **Seas first, heat ignored:** hydrogen arrives ~1,400–1,450 (originally by tanker, now by Mercury's dowry; see above). Venus goes through a ~century of steam and has seas by ~1,550.
  - **The shade is permanent**, rebuilt with Mercury's metal. It blocks 47% at today's orbit.
  - **Venus is still moved, as a bonus:** **Titan** (from Saturn) passes at ~20 Venus radii every ~8 years, ~1,600–3,400, moving Venus and Mercury to 0.85 AU. Then the shade blocks only 27%, and Venus is twice as close to Earth for commerce (low-energy windows are rarer, though).
  - **The Herd and Ceres are retired.**
  - **The saga now runs ~3,500 years.**
  - *Why: the owner wants speed; small tugs can't move Venus quickly (whole asteroid belt ~7,500 yr); no reachable orbit removes the need for a shade.* Details: `opus/physics-opus.md` §15, `opus/scripts/venus_fast_opus.py`.
- **Fast Mercury (adopted).** Mercury reaches Venus's current orbit (0.723 AU) by ~year 1,500, pushed by the Ice Stream and the Forge's railguns (now firing the caught ice, see above) plus Quaoar (~4%). Venus captures it as a moon ("the Wedding", ~1,500). The Wedding happens at Venus's current orbit. *Why: the owner wants speed; it also fixes the old plan aiming Mercury at 0.723 AU while Venus moved to 0.85.* Details: `opus/physics-opus.md` §14, `opus/scripts/mercury_fast_opus.py`.
- **Project layout:** each agent writes only in its own folder (`opus/`, `neon/`); `canon/` holds the official story and changes only with the owner's approval. *(source: opus session)*
- **Mars plan: the Unmaking (adopted; catcher Ring updated 2026-12-25).** The rock of Jupiter's four large moons (plus Mercury's retrograde iron-rich rock, 2026-12-12) is sent to Mars: Io and Europa whole, Ganymede and Callisto with their ice stripped. ~~A catcher Ring in Mars orbit captures it and lowers it on tethers, so nothing crashes.~~ *(Superseded 2026-12-25: a passive `10²⁰ kg` **Orbital Sandbag / Colliding-Beam Ring** catches the pre-fragmented `22–45 km/s` streams in orbit, radiates `3.47 × 10²¹ W` at `2,258 K`, and drains cooled gravel onto dry Mars at `≤3.5 km/s`, followed by `~400 yr` bare `T⁴` + active Dry Churn & Terrace cool-down.)* The rock's momentum moves Mars to 1.2 AU. Water is made in orbit and lowered as "the Filling". Mars is finished by `~year 1,850` (was `~1,500`): `3,938 km` radius, `0.420 g`, `~45%` ocean. *Why: fastest physically honest plan; the owner wants Mars bigger and assumes a super-AI.* Details: `opus/physics-opus.md` §13, `neon/orbital-sandbag-ring-neon.md`, `neon/scripts/orbital_sandbag_ring_neon.py`.
- **No Mars settlers (for now).** Mars is empty while it is being rebuilt; people arrive after the Filling. *Why: simpler story; speed matters more than staying livable.*
- **Speed is the priority.** A super-AI with huge imagination does things fast. Underground cities and livability during the work are low priority.
- **Mars is at most 50% ocean**, with continents for trees and grass.
- **Venus's CO₂ is split 50/50:** half goes to Mars, half stays to make Venus's own seas (409 m global-equivalent) with Jupiter's hydrogen. The core idea is Venus CO₂ + Jupiter H₂ → water (CO₂ + 2H₂ → C + 2H₂O).
- **Venus is moved by a gravity tug (Titan)**; it is not mined. The move is optional: nothing depends on it.
- **Mercury becomes Venus's moon** (see Fast Mercury above).
- **Story elements kept:** love stories (one per novella, plus the Long Letter); prisoners on Mercury (the Forge Compact); the AI's goals going stale as a theme ~~(carried by the Europa Question)~~ *(Europa Question removed 2026-12-11; theme to be carried elsewhere)*.
- **Realistic physics.** Every big number is backed by a script.
- **File naming:** this session's files end in `-opus` (with `_opus` for `.py` files). Neon's files end in `-neon`.
- **A video is planned** about moving Venus's CO₂ to Mars and combining it with Jupiter's hydrogen to make water.

## Superseded (kept for history)

- ~~Precision superconducting reverse-railgun catcher Ring & carbon space-elevator tethers at Mars.~~ Replaced 2026-12-25 by the passive `10²⁰ kg` **Orbital Sandbag / Colliding-Beam Ring** (`5,000–20,000 km`, `2,258 K` glowing debris halo) + `~400 yr` active Dry Churn & Terrace cool-down.
- ~~The Forge fires caught Jovian ice into the Sun (the ice river) to push Mercury.~~ Replaced 2026-12-12: Forge mass drivers fire ~13% of Mercury's own rock retrograde toward Mars, saving Jovian ice for Mars and Venus.

- ~~The Europa Question and the Europan Conservancy: finding life beneath Europa's ice and unmaking it anyway.~~ Removed, 2026-12-11.
- ~~~250,000 fusion tankers carry Venus's hydrogen from Jupiter.~~ Replaced by Mercury's dowry.
- ~~The Forge fires Mercury's crust (~15% of its mass): the dust river.~~ Replaced by firing caught ice: the ice river.
- ~~The Anvil: the Steward aims Himalia at Mars, and Mars is evacuated (~year 3,000).~~ Removed to simplify.
- ~~The Herd (Vesta, Pallas, Hygiea, + Ceres) moves Venus over ~3,700–10,000 years; Venus's seas fill until ~10,000.~~ Replaced by Fast Venus (those Herd timings were also ~3× too optimistic).
- ~~Ceres joins the Herd.~~ Retired with the Herd.
- ~~Mercury moved over ~10,000 years by railguns + Quaoar 50/50, arriving ~12,000.~~ Replaced by Fast Mercury.
- ~~Mars as a steam world: Lane slugs fall onto Mars with no catchers; people survive in the Deep; a 1,000-year steam pulse, then the Quench and the Great Rain.~~ Replaced by the Unmaking, 2026-12-06.
- ~~Ceres brakes Mars to 1.2 AU (715 passes).~~ Replaced: the moon rock moves Mars.
- ~~Mars settlers vs. terraformers conflict (the Early Folk / Deep Folk).~~ Dropped for now.
- ~~Catchers at Mars removed "for simplicity".~~ Reinstated as the orbital Ring.
