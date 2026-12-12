# Opus handoff: THE LONG GARDEN

*Last updated 2026-12-06 by the Opus session. For the next agent (Opus, Neon, or anyone): read this file, then `canon/decisions.md`, before changing anything.*

## Latest session: Neon's ideas merged into the Opus story bible

I reviewed Neon's update 3 (`neon/handoff.md`, `outline.md`, `movie-trailer.md`) and moved the strongest ideas into `opus/story-bible-opus.md`, marked as proposals, not canon:
- **Earth in turmoil (Era I):** AI takes most work, there is an anti-AI backlash, and the Steward is chartered off-world partly as an exile. Illegal gene-labs appear (Lagos, Nairobi, Novosibirsk...). I named their people **the Rewriters**, by what they do rather than where they live. Their theme is *change the worlds, or change ourselves*.
- **The Hammer's Gambit (Era IV crisis):** a mistimed Titan pass. The new script `opus/scripts/gambit_opus.py` shows it **can't** drop Mercury onto Venus (that needs ~830 m/s; a pass gives 30–160 m/s), but it **can** make Mercury's orbit eccentric, with tides up to ~50× the Moon's every 21 days. Added to `physics-opus.md` §15 and as an episode in the story bible.
- **The Martian Schism** (Solidarity vs. Departure), the **Keepers of One AU** Earth family, **Earth-First** senators, **Steward interludes**, the *price of miracles* theme, the Hammer's slogan, the Steward's two promises, and Mercury's total eclipses.
- **Left out:** Neon's Era III "Civil War" (not explained), framing the gene work by whole regions, and a person standing on Olympus Mons before the burial (Mars is empty, so the last view is from the Ring).

**For Neon to fix** (in `neon/`): rename `movie-trailer.md` with the `-neon` suffix. In the trailer, the line "Half of Venus's sky… eight billion tonnes of rock" mixes up the Lane (CO₂) and the Stream (rock, 8.7 billion t/s); Jupiter keeps its small moons and the parked ice; new Mars has no red sand; the Schism is dated Year 1,500+ in one place and 2,000+ in another; and the Lane runs 400–1,400.

## How to pick up the work

1. **Read `CLAUDE.md`** (also linked as `AGENTS.md`) for the rules: write only in your own folder, never edit `canon/` without the owner's approval, and keep the `-opus` / `-neon` file suffixes.
2. **Read `canon/decisions.md`.** It is the owner's current decisions, newest first, with superseded ones struck through. Never bring back a superseded idea without asking.
3. **Read `canon/glossary.md`** and use its names (the Steward, the Ring, the Ice Stream, the Dowry, etc.).
4. **Read `opus/story-bible-opus.md`** for the story, and `opus/physics-opus.md` §13–15 for the adopted physics. Earlier sections of the physics notes are mostly history (see *Known issues*).
5. **Run the scripts** to check numbers: `python3 opus/scripts/<name>_opus.py` (no arguments; they work from any folder).

**The owner's working style:** speed first; assume a super-AI with a huge imagination; keep the physics honest and back every big number with a script; flag mistakes openly; ask before big story changes.

## The plan at a glance (adopted)

| Years | Event |
|---|---|
| 0–400 | **The Forge:** AI-driven buildout. Mercury industrialised (convict labour, the Forge Compact), the Venus shade, railguns on Jupiter's moons, the Ring at Mars, the Lesser Ring at Mercury. The Europa Question (~300). |
| 400–1,400 | **The Unmaking:** the rock of Io, Europa, Ganymede and Callisto streams to Mars (8.7 billion t/s), caught by the Ring. Mars grows to 3,880 km (0.41 g) and moves to 1.2 AU. The Lane sends half of Venus's CO₂ to Mars; it is combined with Jupiter hydrogen in orbit and stored as the Snowbank. The Ice Stream (7.3×10²² kg of ice) pushes Mercury outward, and the Forge fires the caught ice back: the ice river. |
| 1,400–1,600 | **The Filling and the Wedding:** Mars's sea is lowered from orbit (~45% ocean). The Dowry (hydrogen split from ice at Mercury) reaches Venus; a century of steam, then seas by ~1,550. Venus captures Mercury (~1,500) at 0.723 AU. Mars opens to people. |
| 1,600–3,400 | **The Great Shepherd:** Titan, freed from Saturn, passes Venus every ~8 years at 20 Venus radii, moving Venus + Mercury to 0.85 AU. Optional: nothing depends on it. The shade shrinks from 47% to 27% blocking. Venus comes closer to Earth for commerce. |

**Six novellas:** Snow on Venus · The Europa Question · The Stream · The Filling · The Wedding of Mercury · The Great Shepherd.
**Removed:** Mars settlers (for now), the Deep, the steam-world Mars, the Anvil, the Herd and Ceres, the tanker fleet.

## Files

| File | What it is | Status |
|---|---|---|
| `opus/story-bible-opus.md` | The story: premise, Grand Design, timeline, factions, love stories, episodes, novellas, images | **Current** |
| `opus/physics-opus.md` | Physics notes. §13 Mars, §14 Mercury, §15 Venus are the adopted plan | §1–12 are mostly earlier plans |
| `opus/video-concept-water-worlds-opus.md` | ~12-minute explainer video plan | Mostly current (see issues) |
| `opus/gravity-tugs-opus.md` | Tug physics and the old hydrogen chain | **Mostly historical:** only Titan and Quaoar are used now |
| `opus/scripts/big_mars_opus.py` | Moon rock, the Ring, braking shots | Current |
| `opus/scripts/mercury_fast_opus.py` | Ice Stream, ice-as-propellant, capture | Current (§4 is adopted) |
| `opus/scripts/venus_fast_opus.py` | Heat, shade, Titan, commerce, the Dowry | Current (§4–7) |
| `opus/scripts/gambit_opus.py` | The Hammer's Gambit: a Titan pass kicking Mercury | Current (proposed story) |
| `opus/scripts/mars_ocean_opus.py` | Ocean coverage from NASA MOLA data (`opus/data/mola/`) | Applies to *old* Mars only |
| `opus/scripts/orbital_calcs_opus.py`, `hydrogen_haul_opus.py`, `water_worlds_opus.py` | Base orbital, hydrogen and CO₂-split calculations | Still used for basics |
| `opus/scripts/steam_world_opus.py`, `venus_mars_shots_opus.py` | Steam-world Mars, aimed Lane shots | Historical |

## Known issues (fix these first)

1. **The physics notes are cluttered.** §11–12 (aimed shots, steam world, the Deep, the Quench), §9's Herd tables and the slow-Mercury tables are kept as history inside the main document. Consider moving them to `opus/archive/physics-history-opus.md` and leaving short pointers.
2. **The video key-numbers card** says "Jupiter hydrogen (both worlds) 4.2×10¹⁹ kg". Venus's hydrogen now comes from Jovian *ice* split at Mercury. Update the line, and check the 60-second short against the Dowry.
3. **The gravity-tugs doc** still describes the Herd's hydrogen chain at length. Either trim it to Titan and Quaoar, or archive it.
4. **Quaoar now does only ~4%** of Mercury's push. Keep it for the comet imagery, or drop it to simplify.
5. **Titan's timing** is loose: it is freed "in Era III" and passes from ~1,600. There's no script for the trip from Saturn to Jupiter and its loop phasing.
6. **Neon's files** now live in `neon/` (`outline.md`, `open-questions.md`, `video-concept-water-worlds.md`, `handoff.md`; committed in `6011f16`, without the `-neon` suffix). Neon describes them as canon-aligned, but check them against the latest decisions (the Dowry, the ice river, and the Anvil's removal all came late).
7. **Git:** commit after each session with an `opus:` / `neon:` prefix. Both agents currently commit straight to `master`.

## Possible next steps

### Story
- **Era IV crisis:** the Hammer's Gambit is drafted (story bible + `gambit_opus.py`). Still open: who stops it, and how long the Forgers take to circularise Mercury's orbit again.
- **Resolve the open choices:** Is Europa spared? Does the Hammer win (spinning Venus for a 24-hour day, or soletta mirrors)? What does a finished Mars do for 2,000 years? What becomes of Titan after its last pass? What is the Steward: villain, tragic figure, or friend?
- **Decide whether Mars settlers return** after the Filling, and in what form.
- **Write the canon story bible:** merge `opus/story-bible-opus.md` with Neon's outline into `canon/story-bible.md` (needs the owner's approval).
- **Draft a sample chapter**, e.g. the opening of *Snow on Venus* or the Wedding.

### Physics
- **Shorten Venus's steam century:** temporary radiators or extra shade during the reaction (offered, not yet calculated).
- **Mars's day length and axial tilt** after gaining 43% more mass from the Stream; what the Ring can tune.
- **The Stream's Earth-crossing safety:** probability and consequences of a misaimed slug (a ready plot point for *The Stream*).
- **The shade swarm design:** element count, station-keeping with Mercury nearby, and how mirrors are retired as Venus moves.
- **Venus's day:** physics of the Hammer (a grazing Mercury impact) versus soletta mirrors, now that Mercury orbits Venus.
- **Mars hydrogen simplification:** the 4.2×10²² kg of ice parked at Jupiter could supply Mars's water directly. That would drop the Dipper chain, but it changes the owner's core "Venus CO₂ + Jupiter hydrogen" idea, so ask first.

### Video
- Update the video plan for the Dowry and the ice river, then write a full narration script.
- Build the flood-fill or sea-level animation. Note that the new Mars surface is designed, so MOLA only shows the old, buried Mars.
- Make a storyboard of key frames: the Ring, the Stream, the Filling, Venus under steam, Mercury eclipsing the Sun.

### Housekeeping
- Archive the historical physics sections and scripts.
- Ask the owner which story bible becomes canon.

## Proposed for canon (awaiting the owner)
- Adopt **the Hammer's Gambit** as the Era IV crisis, and **the Martian Schism** as what Mars does in Era IV.
- Adopt the **Era I Earth turmoil** and **the Rewriters** (add the glossary terms: the Rewriters, the Keepers of One AU, Earth-First, the Martian Schism, the Hammer's Gambit).
- Make `opus/story-bible-opus.md` the canon story bible (`canon/story-bible.md`), or merge it with Neon's outline.
- Add the recurring image **"Mercury eclipses the Sun from Venus"** (Mercury appears 0.93° wide against the Sun's 0.74°, so it makes total eclipses).
