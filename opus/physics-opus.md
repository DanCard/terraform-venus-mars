# The Physics of Moving Worlds

*Feasibility notes for the saga. Every figure comes from `orbital_calcs_opus.py`.*

## 1. Why move planets at all?

| | Sunlight now (Earth = 1) | Target orbit | Sunlight after |
|---|---|---|---|
| **Mars** | 0.43× (cold) | 1.524 → **1.20 AU** | **0.69×**, workable with greenhouse gases |
| **Venus** | 1.91× (very hot) | 0.723 → **0.85 AU** (optional, by Titan, §15) | **1.38×**, still hot; the shade is permanent either way |
| **Mercury** | 6.68× | 0.387 → **0.723 AU** | captured as Venus's moon ~year 1,500, then moved with Venus to 0.85 AU (§14) |

**Honest verdict:** moving Mars helps a lot. Moving Venus helps only a little: it can't go much further out without crowding Earth. The real problem on Venus is its **93-bar CO₂ atmosphere**, not its distance from the Sun. In the story, the orbit move is the *permanent* fix. The sunshade is the *fragile* fix that works much sooner.

## 2. The cost of a move

| Move | Orbital energy | Equivalent | Spiral Δv |
|---|---|---|---|
| Mars inward | 5.0 × 10³¹ J | 1.5 days of the Sun's **entire** output | 3.1 km/s |
| Venus outward | 4.5 × 10³² J | 13.5 days of the Sun's output | 2.7 km/s |
| Mercury → Venus | 1.8 × 10³² J | 5.3 days of the Sun's output | 12.8 km/s |

At the ~20 TW humanity uses in 2026, moving Mars would take **80 billion years**. Doing it in 10,000 years takes about **1.6 × 10²⁰ W**, roughly 1/2,400,000 of the Sun's output. That means collectors covering about **1,000 Earth disks**. So the first great project of the saga is not terraforming. It is building that **power swarm**.

## 3. Railguns as planet engines

A mass driver is a rocket whose propellant is the planet itself. The rocket equation sets how much of the planet must be thrown away:

| Muzzle speed | Mars loses | Venus loses | Mercury loses |
|---|---|---|---|
| 10 km/s (chemical-era tech) | 26% | 24% | 72% |
| 50 km/s | 5.9% | 5.3% | 23% |
| 200 km/s (far-future) | 1.5% | 1.4% | 6.2% |

**Takeaway:** a low muzzle speed eats the planet. The saga needs drivers that fire at **50 km/s or more**, and the race to raise muzzle speed is a theme running through the centuries.

## 4. The momentum trap (and the way out)

The idea was "launch Venus mass to Mars, and both move the right way." Simple momentum works against it:

- To **move Venus outward**, it must be pushed *forward* along its orbit, so it fires mass **backward**. Mass fired backward falls **toward the Sun**, not out to Mars.
- If Venus fires mass *forward* to reach Mars, the recoil pushes Venus **inward**, the wrong way.

**The way out is the radial launch.** Fire the mass *straight up, away from the Sun*:

- Muzzle speed ≈ **21 km/s** (18.4 km/s after escaping Venus's gravity).
- Venus's recoil is sideways (radial), so **its orbit doesn't shrink**.
- The payload coasts out and arrives at Mars's orbit moving **7.5 km/s slower than Mars**. Mars catches it from behind, and **every catch acts as a brake that pulls Mars sunward.**

So one stream of mass cools Venus's problem (the air leaves), warms Mars (the brake moves it inward), and makes Mars heavier. The catch is scale: moving Mars all the way to 1.2 AU by braking alone takes **50% of Mars's mass**, which happens to be almost exactly **Mercury's mass (51%)**. That is a gift to the plot (see the story bible).

The same trap applies to **Mercury**. Throwing its mass outward toward Mars pulls Mercury *inward*. To move Mercury outward, its drivers must fire *backward*, sending its crust into the Sun. A tug shares the work (section 9).

## 5. Venus's air is a treasure, not just a problem

- Venus's air is **4.8 × 10²⁰ kg**, of which **1.7 × 10¹⁹ kg is nitrogen**.
- 1 bar on Mars takes only **3.9 × 10¹⁸ kg**, so **Venus's nitrogen alone could give Mars 4.3 bar**. Nitrogen is the buffer gas Mars lacks.
- Dumping *all* of Venus's air on Mars would give it **124 bar**, a second Venus. Ship the nitrogen; deal with the CO₂ some other way.
- A sunshade the size of Venus's disk intercepts **3 × 10¹⁷ W**. If that shade is also the **power plant for the railguns**, exporting Venus's nitrogen takes **~400 years**, and exporting all of its air takes **~11,000 years**.
- The air is useless as **reaction mass**: firing all of it moves Venus by only **2 m/s** of the 2,700 m/s needed. Moving the planet takes rock.

**The shade design (after Paul Birch, 1991):** a mirror/collector at Venus's L1 point shades the planet. The CO₂ cools, rains out, and freezes into dry-ice glaciers in roughly two centuries. Those glaciers are then capped, sequestered as carbonate, or quarried and launched.

## 6. Oceans

An ocean over a third of Mars, 1 km deep on average, is **4.8 × 10¹⁹ kg** of water.
- Mars's own buried ice provides part of it.
- **Saturn's rings** (~1.5 × 10¹⁹ kg of nearly pure ice) could supply **~31%**. *"They drank the rings of Saturn."*
- One 100 km icy body supplies ~1%. Comet and ice-moon convoys (Callisto, Kuiper objects) supply the rest, and every impact also **heats** Mars.
- For **Venus**, water can be *made*: hydrogen shipped from the gas giants reacts with CO₂ to give **water + graphite** (Bosch reaction). This kills two problems at once.

## 7. A heavier Mars

| Added mass | Surface gravity |
|---|---|
| Today | 0.38 g |
| + Ceres | 0.38 g (negligible) |
| + Mercury's mass | 0.44 g |
| + 10% of Venus | 0.46 g |
| **+ rock of Jupiter's four large moons (adopted, §13)** | **0.41 g** |

Added mass helps a little with gravity and air retention, but **it must arrive gently**. The adopted plan (§13) catches the rock in orbit and lowers it. Mercury striking Mars whole delivers 2.4 × 10³⁰ J and melts the planet. Mass has to come as **a rain of small pellets**, or be parked as **a new moon**.

Atmospheric escape on Mars takes **millions of years**, so a magnetosphere isn't urgent on the saga's timescale. A late-era magnetic shield at Mars L1 is a nice detail.

## 8. Mercury and the Venus day

Venus rotates once every 243 days, backwards. That gives a solar day of ~117 Earth days, terrible for plants.
- A **grazing impact by Mercury** carries **5× the angular momentum** needed for a 24-hour Venus day.
- It would also **melt Venus's surface** and reset terraforming by millions of years.
- Alternatives: orbiting **soletta mirrors** that fake a 24-hour day-night cycle, or parking Mercury as a **moon of Venus** for tides and a night light.

That makes a natural central conflict: **The Patient** (mirrors, millennia, keep what's been built) vs. **The Hammer** (spin Venus with Mercury, accept a million-year wait for a "real" world).

## 9. Gravity tugs: moving worlds without mining them

Korycansky, Laughlin & Adams (2001) proposed moving Earth by repeatedly sending an asteroid close past it. **No mass is lost, and the energy comes from Jupiter.**

**How one cycle works**
1. A large asteroid (the *tug*) follows a long loop between Jupiter and the target planet.
2. **At the planet**, it passes close by. The planet is pulled toward the tug. To slow a planet (Mars inward), the tug passes **behind** it, holding it back. To speed a planet up (Venus outward), the tug passes **ahead** of it, pulling it forward. (This is a spacecraft gravity assist run in reverse: a probe passing behind a planet *gains* speed because the planet *loses* it.)
3. **At Jupiter**, a second flyby undoes the tug's change and resets it for the next loop.
4. Small thruster corrections between passes (a few m/s) aim the next flyby. The tug's own momentum does the heavy work.

**How far one flyby bends a tug.** A tug falling in from Jupiter arrives fast, and fast flybys bend less. The bend is Δv = 2v∞ / (1 + r_p v∞²/μ), here for passes at 1.1 planet radii:

| Planet | Tug arrives at | Bend per pass | Why |
|---|---|---|---|
| Mars | 5.9 km/s | **2.93 km/s** | slow arrival, decent gravity |
| Venus | 11.4 km/s | **6.23 km/s** | strong gravity |
| Mercury | 17.4 km/s | **0.92 km/s** | weak gravity, very fast arrival (deep in the Sun's well) |

**Flybys needed** (finishing in 10,000 years):

| Job | Vesta-class (2.6×10²⁰ kg) | Ceres (9.4×10²⁰ kg) | Quaoar, a Kuiper-belt object (1.2×10²¹ kg) |
|---|---|---|---|
| **Mars** 1.524 → 1.20 AU | 2,578 (every 3.9 yr) | **715 (every 14 yr)** | 559 (every 18 yr) |
| **Venus** 0.723 → 0.85 AU | 8,187 (every 1.2 yr) | 2,269 (every 4.4 yr) | 1,774 (every 5.6 yr) |
| **Mercury** 0.387 → 0.723 AU | 17,803 (every 0.6 yr) | 4,935 (every 2.0 yr) | 3,857 (every 2.6 yr) |

*An earlier draft assumed each pass bent the tug by a full escape speed. That was 1.6× too generous at Mars and Venus and 4.6× at Mercury. These figures replace it.*

**One tug can't serve two planets.** Each tug is locked into its own loop. The plan uses two groups (Mars no longer needs a tug, §13):
- **Superseded for Venus (§15):** small tugs can't move Venus fast. Even the whole asteroid belt would need ~7,500 years, and the Herd alone ~33,000. *(The earlier ~10,000-year Herd figure assumed each tug passed Venus more often than its own ~5-year orbit allows, which was ~3× too optimistic.)* Venus is moved by **Titan** instead.
- **The Herd → Venus:** retired. Vesta, Pallas and Hygiea are not used.
- **The Diver → Mercury:** (a minor role in the fast plan, §14) Quaoar, hauled in from the Kuiper belt, working alongside the Forge's railguns (below).

**Jupiter pays, but barely notices.** Slowing Mars *gives* energy to Jupiter. Speeding up Venus and Mercury *takes* energy from it. The net cost of all three moves is 0.35% of Jupiter's orbital energy: Jupiter moves **0.018 AU inward**. *(With Mars moved by the moon rock instead of Ceres, Mars no longer gives energy back: ~0.017–0.02 AU inward, essentially unchanged.)*

### Mercury: railguns *and* a tug

> **Superseded by §14 (fast Mercury).** The table below is the slow 10,000-year plan, kept for reference. Note that it aimed Mercury at 0.723 AU while Venus moves to 0.85 AU; §14 fixes this by having Venus capture Mercury *before* Venus moves.

Neither method is good alone. Railguns alone eat 23% of Mercury, and tugs alone need a Quaoar dive every 2.6 years. Combined:

| Railgun share of the job | Mercury mass lost | Quaoar passes | One every |
|---|---|---|---|
| 100% | 22.7% | 0 | — |
| 75% | 17.5% | 795 | 12.6 yr |
| **50% (the saga's plan)** | **12.1%** | **1,696** | **5.9 yr** |
| 25% | 6.2% | 2,713 | 3.7 yr |
| 0% | 0% | 3,857 | 2.6 yr |

**The two methods help each other:**
- **The railguns make Mercury lighter**, so each Quaoar pass moves it further.
- **The tug saves Mercury from being hollowed out.** Half the push comes free from Jupiter.
- **The railguns' mass falls into the Sun.** Mercury orbits at 47.9 km/s, so crust fired backward at **40–55 km/s** drops into the Sun. At the Forge's 50 km/s, every slug falls in, and this is the physical origin of the "dust river." Above 116 km/s the slugs would leave the solar system instead.

**Why Quaoar?** Ceres and the Herd are already busy, and the next-largest asteroids are 20–40× lighter. Quaoar is an ice-rock world of ~1.2×10²¹ kg. Bringing it inward from 43 AU takes centuries of assists from Neptune, Uranus and Saturn. At each dive past Mercury (0.387 AU) its surface ice boils off, so **every ~6 years the inner system gets a great comet**. The mass lost per pass is negligible next to its size.

## 10. Safety: don't hit Earth

Spacing from Earth in mutual Hill radii (above ~10 is comfortable for now; long-term chaos grows below ~12):
- **Mars at 1.20 AU: 18**, safe.
- **Venus at 0.85 AU: 13**, marginal. Future astronomers will watch the Earth-Venus resonance nervously.

Mercury's orbit is already the most chaotic in the solar system. Pushing it toward Venus is the most dangerous engineering ever attempted, and a natural source of drama.

## 11. Aimed shots: Venus → Mars (from `venus_mars_shots_opus.py`)

The search solved Lambert's problem for every Venus–Mars alignment and flight time, keeping only shots that **hit Mars**, **push Venus outward**, and **brake Mars**.

**Venus can fire all the time.** A dual-purpose shot exists at every alignment, so no launch windows are needed. The aim point simply sweeps around as the planets move (synodic period: 334 days).

**Muzzle speed sets everything:**

| Muzzle limit | Venus push per kg | Mars brake per kg | Impact speed | Path | Mass to move Venus |
|---|---|---|---|---|---|
| 30 km/s | 7.7 | 11.2 | 12.5 | forward | 1.7×10²⁴ kg (2.7 Mars masses, impossible) |
| 40 km/s | 19 | 16.5 | 18 | forward | 6.9×10²³ kg (1.1 Mars) |
| 50 km/s | 32 | 23 | 24 | forward | 4.1×10²³ kg (0.64 Mars) |
| **60 km/s** | **48** | **30** | **31** | **backward** | **2.7×10²³ kg (0.43 Mars)** |
| 80 km/s | 79 | 45 | 48 | backward | 1.7×10²³ kg (0.26 Mars) |
| 120 km/s | 118 | 64 | 91 | backward | 1.1×10²³ kg (0.17 Mars) |

Above ~55 km/s the best shots **orbit the Sun backwards** and meet Mars nearly head-on. They are the best brakes, and the most dangerous objects in the solar system.

### Three problems the solver exposed

**1. Venus needs 6.6× more momentum than Mars.** If every slug went to Mars, Mars would be braked ~4× too hard. At 60 km/s, only **about 1 slug in 4 goes to Mars** (6.6×10²² kg, about 10% of Mars's mass). The rest are fired **out of the solar system** (>85 km/s backward), or into the Sun.

**2. Mars cannot be hit; it must be caught** (*for this 10²³ kg job. The final plan sends ~1,000× less mass, 2.3×10²⁰ kg, which can be dropped directly: see §12*). The impact energy, spread over Mars's surface, works out as:

| | over 10,000 yr | over 1 Myr | over 10 Myr |
|---|---|---|---|
| Slugs at 30 km/s | 13,000× sunlight | 135× | 13× |
| Slugs at 10 km/s | 2,400× | 24× | 2.4× |
| Even *gently lowering* the mass | 600× | 6× | 0.6× |

Any of these turns Mars into a magma ocean. The fix is a **catcher in Mars orbit**: a *reverse railgun* that slows each slug electromagnetically and **generates power while braking**, radiating its waste heat into space. The caught mass is **stacked into a new moon**. Gravity binds the moon to Mars, so the momentum moves Mars anyway. Adding mass to Mars's *surface* (for more gravity) is a **10-million-year** project. Over 12,000 years, Mars gets a *moon*, not a thicker crust.

**3. Venus has to be mined deep.** At 60 km/s, 2.7×10²³ kg is a **196 km layer** of the whole planet; at 120 km/s it is 80 km. Venus can't be quarried and gardened at the same time.

**Resolution adopted for the saga:** Venus is moved by **gravity tugs** (section 9), not railguns, and Ceres moves Mars. The Lane no longer moves anything. It only carries cargo (nitrogen and dry ice), fired on the gentlest trajectories and dropped straight onto Mars with **no catcher** (see §12).

*Superseded: an earlier draft caught the slugs in Mars orbit with a "Catcher" and built a moon, Hesperus, from Venusian rock. Both are dropped for a simpler story.*

### Scale and aiming
- The flow is **8.6×10¹¹ kg/s**, about **860 slugs per second** at a million tonnes each. The power needed is 1.5×10²¹ W.
- A **1 mm/s** muzzle error misses Mars by **5–35 km** (60–400 day flights). A catcher is ~1 km across, so every slug needs **mid-course guidance**: onboard thrusters, laser-sail steering, or relay "buoys" along the lane.
- One million-tonne slug at 60 km/s carries **430 megatons** of energy. A guidance failure on the backward lane, which crosses Earth's orbit, would destroy a city, or a whole region.

## 12. Water worlds: Venus's CO₂ + Jupiter's hydrogen (from `water_worlds_opus.py`)

**The reaction:** CO₂ + 2 H₂ → C + 2 H₂O (Bosch). 44 kg of CO₂ + 4 kg of H₂ give 36 kg of water + 12 kg of graphite.

### Splitting Venus's CO₂ between the two worlds

| CO₂ sent to Mars | Mars water (global-equiv.) | Venus water (global-equiv.) | Jupiter H₂ (total) |
|---|---|---|---|
| 0% | 0 | 818 m | 4.2×10¹⁹ kg |
| 25% | 652 m | 613 m | 4.2×10¹⁹ kg |
| **50% (the saga's plan)** | **1,303 m** | **409 m** | **4.2×10¹⁹ kg** |
| 100% | 2,606 m | 0 | 4.2×10¹⁹ kg |

Venus's CO₂ is the cap: there is only enough for about 2.6 km on Mars, and only by giving Venus nothing. How much of Mars each sea actually floods comes from real elevation data (next section).

### How much of Mars floods? (from `mars_ocean_opus.py`, NASA MOLA data)

Using the Mars Global Surveyor laser-altimeter map (MOLA, 4 pixels per degree), filling every basin below a given sea level:

| Ocean covers | Sea level (vs. Mars's mean surface) | Global-equivalent depth | Water | Venus CO₂ needed | …if 25% is lost to the crust |
|---|---|---|---|---|---|
| 25% | −3,242 m | 251 m | 3.6×10¹⁹ kg | 10% | 13% |
| 33% | −2,309 m | 522 m | 7.5×10¹⁹ kg | 20% | 27% |
| 40% | −1,478 m | 826 m | 1.2×10²⁰ kg | 32% | 42% |
| 45% | −807 m | 1,111 m | 1.6×10²⁰ kg | 43% | 57% |
| 50% | −154 m | 1,422 m | 2.1×10²⁰ kg | 55% | 73% |

**The saga's 50/50 split floods 48% of Mars** (sea level −395 m), or **43%** if the crust swallows a quarter of the water. That satisfies the design rule: **Mars stays at or under 50% ocean.** The northern lowlands are so vast and deep that 1.3 km global-equivalent covers less than half the planet. *(An earlier draft guessed "more than half"; the elevation data corrects it.)*

*Simplifications: no crustal flexing under the water's weight, no ice caps, and enclosed basins such as Hellas fill too.*

The hydrogen total is the same for every split, since each kg of CO₂ converted needs the same hydrogen wherever it ends up. It is **1.8× the figure in `gravity-tugs-opus.md`**, which used Martian rust as Mars's oxygen source. The Jupiter haul grows to ~130,000 t/s over 10,000 years and still carries **10× its own lift energy** in deuterium.

### Ship CO₂, or ship oxygen?

| Ship from Venus | kg shipped per kg of Mars water | Graphite ends up on |
|---|---|---|
| CO₂ (dry ice) | 1.22 | Mars (soil carbon, building material) |
| O₂ (split CO₂ at Venus first) | 0.89 | Venus |

Splitting CO₂ at Venus costs only **4% of the launch energy** and cuts the Lane's load by **27%**. Engineers would ship oxygen. The story ships **dry ice** in the early centuries anyway: the shade has already frozen Venus's air into glaciers, Mars wants some carbon for soil, and dry ice is the better picture.

> **Superseded for Mars by §13.** The delivery, Steam Pulse, the Deep, the Quench, the heat pumps, the radiators and the crust-risk subsections below describe the earlier plan, in which Lane slugs fell straight onto Mars. They remain as the physics of that alternative. The CO₂ split above still applies. Mars's surface is now rebuilt, so the MOLA coverage table describes old Mars only.

### Delivery: let Mars radiate the heat (no catchers)

**Gentle shots.** The Venus–Mars shot solver finds trajectories that hit Mars at only **~7 km/s**, the minimum possible being ~5 km/s, which is Mars's own escape speed. They need a muzzle speed of only **~13 km/s**, but they exist for only ~30% of each 334-day Venus–Mars cycle. The Lane fires in **launch seasons**.

**Heat budget.** Mars sheds heat by radiating it to space, just as it does with sunlight. The danger is a **runaway greenhouse**: above roughly **280 W/m²** absorbed, a wet planet's oceans boil into its sky. Earth absorbs ~240 W/m², and Mars currently absorbs ~103 W/m² (165 W/m² once it reaches 1.2 AU).

| Deliver 2.3×10²⁰ kg at 7.5 km/s over | Impact heat | Total now | Total at 1.2 AU | Verdict |
|---|---|---|---|---|
| 3,000 yr | 481 W/m² | 584 | 647 | runaway, a steam world |
| 5,000 yr | 289 W/m² | 391 | 454 | runaway |
| 10,000 yr | 144 W/m² | 247 | 310 | runaway by the end unless tapered |
| 15,000 yr | 96 W/m² | 199 | 262 | safe |

**A sustainable pace alone would take ~13,600 years.** Holding Mars at Earth's 240 W/m², with impact heat tapering from 137 to 75 W/m² as Mars moves sunward, delivers the CO₂ by ~year 14,000. The saga uses that pace only for the last part of the job.

### The adopted plan: the Steam Pulse (from `steam_world_opus.py`)

Deliver most of the sea fast, let Mars become a **steam world**, wait out a **Great Rain**, then finish gently.

| Pulse share | Pulse length | Impact heat | Steam pressure | Great Rain | Gentle phase | Sea finished |
|---|---|---|---|---|---|---|
| 50% | 2,000 yr | 361 W/m² | 24 bar | 263 yr | 6,561 yr | year ~9,200 |
| **70%** | **3,000 yr** | **337 W/m²** | **34 bar** | **368 yr** | **3,936 yr** | **year ~7,700** |
| 70% | 2,000 yr | 505 W/m² | 34 bar | 368 yr | 3,936 yr | year ~6,700 |
| 100% | 4,000 yr | 361 W/m² | 48 bar | 526 yr | — | year ~4,900 |

*These rows are the earlier staged plans (pulse, rain, then a gentle phase at 110 W/m²). Superseded by the single 1,000-year pulse below.*

**Superseded choice:** 70% over 3,000 years, then a gentle phase, finished ~year 6,900.

**The saga's choice: speed first. The whole sea in a single 1,000-year pulse** (years 400–1,400), accepting a hotter surface and some sea lost to the crust:

| Pulse | Impact heat | Above the steam limit | Lane flow | Lane power | Jupiter H₂ | Great Rain (no / full Quench) | Sea finished |
|---|---|---|---|---|---|---|---|
| **1,000 yr** | **1,443 W/m²** | **1,266 W/m²** | **7.4 Mt/s** | **2.8× the Venus shade** | **663 kt/s** | **526 / 56 yr** | **~year 1,500–1,900** |
| 1,500 yr | 962 W/m² | 785 W/m² | 4.9 Mt/s | 1.9× | 442 kt/s | 526 / 56 yr | ~2,000–2,400 |
| 2,000 yr | 722 W/m² | 544 W/m² | 3.7 Mt/s | 1.4× | 331 kt/s | 526 / 56 yr | ~2,500–2,900 |

- **Steam pressure** with the whole sea aloft: **~48 bar**.
- **Surface:** 1,266 W/m² above the limit probably drives the surface hot enough to **melt rock in places**, and the Furnace becomes a magma lake. Landscapes are partly resurfaced.
- **Lane power** beyond the shade's 3×10¹⁷ W is beamed from Mercury's swarm.
- **With the Quench** (crust permeable enough to soak ~1,500 W/m²), the rain takes **~60 years**; the saga takes about a century. **The sea is finished ~year 1,500.**

**Why the rain takes centuries.** A steam atmosphere can shed at most about **280 W/m²** (its thermal-radiation ceiling), and sunlight keeps adding ~103 W/m². The net cooling is only ~177 W/m². Condensing 1.3×10²⁰ kg of steam releases its latent heat, which must all be radiated away first.

**Surface conditions by regime:**

| Absorbed heat | Regime | Surface |
|---|---|---|
| < ~240 W/m² | temperate | Earth-like |
| ~240–280 W/m² | **moist greenhouse** | hot and humid, the ocean stays liquid, ~50–100 °C |
| > ~280 W/m² | **runaway: the Steam** | the sea is all steam; the surface heats until it can radiate through the steam, from several hundred °C up to ~1,200 °C. This is uncertain and depends on how much steam there is |

**Hydrogen timing.** Steam needs water, and water needs hydrogen. All of Mars's **2.1×10¹⁹ kg of hydrogen** must arrive during the pulse, years 400–1,400, long before the tugs fly. It goes by **direct pod convoys** from the Jupiter depot at **~663,000 tonnes per second**. The haul still carries ~10× its own lift energy in deuterium.

**Chemistry bonus.** The Bosch reaction normally runs at ~500–700 °C over an iron catalyst. A hot, iron-rich Martian surface plausibly **runs the reaction itself** once hydrogen and CO₂ meet. The leftover carbon falls as soot.

### Surviving the Steam: the Deep

**Rock is an excellent insulator.** Over the adopted 1,000-year pulse, surface heat soaks only ~350 m into rock; even over 3,000 years it reaches only ~600 m. Rock temperature at the end of a 3,000-year pulse (a conservative upper bound):

| Surface | Duration | 100 m | 300 m | 500 m | **1,000 m** | **2,000 m** |
|---|---|---|---|---|---|---|
| 100 °C (moist) | 3,000 yr | 83 °C | 30 °C | −8 °C | **−45 °C** | **−48 °C** |
| 430 °C | 3,000 yr | 353 °C | 192 °C | 75 °C | **−37 °C** | **−48 °C** |
| 1,230 °C | 3,000 yr | 1,008 °C | 585 °C | 275 °C | **−20 °C** | **−48 °C** |

**Cities at 1–2 km never feel the Steam.** Mars's interior is *cold* (~−48 °C at depth), so the Deep must heat itself. Lava tubes are too shallow (tens of metres) to shelter in.

**The real constraint is waste heat.** Every watt used underground stays underground, and the surface is hotter than the city, so heat can't simply flow upward.
- A city of **1 million at 2 kW each** (2 GW) makes 1.9×10²⁰ J of waste heat over 3,000 years.
- That can be absorbed by **melting ~470 km³ of buried ice** (Mars's deep cryosphere), or by warming ~1,360 km³ of rock by 60 °C. Rock conducts too slowly to spread heat that far, so ice melting and circulating water do the work.
- Alternatively, **chimneys**: heat pumps lift waste heat up to the hot surface. Against a 430 °C surface this costs at least ~1.4× the heat moved (the theoretical best), and ~3.5× against a 1,230 °C surface. Against a 100 °C moist-greenhouse surface it is cheap.

**Power: fusion on their own water.** Water is 35 parts per million deuterium by mass. A 2 GW city burns ~180 kg of deuterium a year, taken from ~5,000 tonnes of water.

**Other refuges**
- **Orbit:** easiest, but the people have left Mars.
- **Sky cities:** breathable air (molar mass 29) is *heavier* than steam (18), so a Venus-style air balloon sinks. A floating city needs **hydrogen lift**. That would be dangerous on Earth, but a steam sky has no free oxygen, so hydrogen can't burn there.

### The Quench: using the crust as a heat sink (from `steam_world_opus.py` §6)

Mars sheds heat only by radiating it to space, or by **storing it in its cold crust** (about −48 °C at depth). Stirring the crust into the atmosphere, by forcing steam down boreholes and fractures, tests that second route:

| Goal | Heat the crust must absorb | Crust layer needed (whole planet) | Verdict |
|---|---|---|---|
| Prevent the runaway during the pulse | 159 W/m² for 3,000 yr (2.2×10²⁷ J) | 22–43 km | not plausible |
| **Shorten the Great Rain** | the steam's latent heat (3.0×10²⁶ J) | **3.6–5.9 km** | **plausible, with heroic drilling** |
| Speed up the gentle phase | — | 2–5 km gives +9 to +23 W/m² | a modest 10–20% faster |
| Reflect sunlight (dust, clouds) | — | — | barely matters: impacts deliver 337 W/m² vs 103 from the Sun |

**Rate is the hard part.** A 100-year rain means pumping ~650 W/m² (averaged over Mars) into the rock, and a 30-year rain ~2,200 W/m². **Pipes and boreholes can't do it; pores can.** Rock conducts heat so slowly that pumped loops would need fracture faces totalling ~50× Mars's surface area (see below). But Mars's upper crust is shattered and **porous** to several km, and 34 bar of steam pushes straight into it. Every pore wall becomes a heat exchanger. How fast the steam soaks in depends on the crust's **permeability**, which is uncertain by orders of magnitude:

| Crust permeability | Heat carried down by soaking steam |
|---|---|
| 10⁻¹⁴ m² (tight) | ~15 W/m², which barely helps |
| 10⁻¹² m² (typical fractured rock) | ~1,500 W/m², enough for a ~40-year rain |
| 10⁻¹¹ m² (very broken) | ~15,000 W/m², more than enough |

*So the Quench works only if the crust is permeable enough. Engineers drill and fracture to open it up, and the first test wells are a plot point in themselves.*

**Who pays:**
- **The Deep.** Its cities rely on cold rock 1–2 km down. Quench zones must be far from them, and the hot fronts tracked for centuries.
- **The heat comes back, slowly.** A crust layer warmed by ~250 K leaks heat upward at only ~0.3 W/m², which is negligible but lasts for ages. It acts as a gentle geothermal blanket for the young sea.

### Heat pumps toward the center of Mars

**Storage is easy.** The steam pulse's excess heat (2.2×10²⁷ J) would warm *all of Mars* by only **3.4 °C**.

**Getting it in is the problem.**
- **The cold crust needs no pump.** It sits at about −48 °C at depth, so heat flows into it on its own. A heat pump only becomes necessary to push heat into rock **hotter** than the source, which means the **mantle** (~1,500 °C, below ~50 km of crust).
- **Pumping into the mantle is expensive.** The theoretical best costs **1.6 J of work per joule moved** from a 430 °C surface, and **3.8 J** from a 100 °C surface. That work also ends up as heat inside Mars.
- **Rock conducts too slowly.** A fracture face held 300 °C above the rock absorbs only ~1–3 W/m² over millennia. Moving heat through pumped loops:

| Job | Power | Fracture face needed | Coolant flow |
|---|---|---|---|
| Prevent the runaway (whole pulse) | 2.3×10¹⁶ W | **58× Mars's surface** | 91 Amazon Rivers |
| A 100-year Great Rain | 9.4×10¹⁶ W | **52× Mars's surface** | ~450 Amazon Rivers |
| **One Deep city (2 GW)** | 2×10⁹ W | **~3,600 km²** | 8 tonnes/s |

**Verdict:** heat pumps toward the center **can't cool the planet**, but they're **exactly right for a city**. A Deep city cools itself by pumping waste heat down into a network of fractured rock beneath it: a few thousand km² of fracture face, like a large geothermal field run in reverse. That answers the Deep's waste-heat problem (see "Surviving the Steam") without melting buried ice or building chimneys.

### When to move Mars

Moving Mars to 1.2 AU raises its absorbed sunlight from 103 to 165 W/m². The rule: **don't move Mars while extra sunlight would eat into the heat budget.** Under the superseded slow plan, that meant holding Mars back until ~year 6,900. **Under the 1,000-year pulse the sea is finished by ~year 1,500**, before any tugs fly, so the rule costs nothing: **Ceres starts braking Mars ~year 2,000** and delivers it to 1.2 AU by **~year 6,400** (715 passes, one per ~6.2-year loop). Mars is now waiting on Ceres, not on heat.

### Radiators above the atmosphere (sections 8–9 of `steam_world_opus.py`)

A radiator lifted above the atmosphere **bypasses the steam's ~280 W/m² ceiling**: heat piped up to it radiates straight to space. It radiates from both faces at 2σT⁴, so it shrinks fast as it gets hotter:

| Job | Power | Radiator at 300 K | at 600 K | at 900 K |
|---|---|---|---|---|
| Prevent the runaway (pulse) | 2.3×10¹⁶ W | 5,000 km square | 1,250 km square | 560 km square |
| Offset the move to 1.2 AU | 9.1×10¹⁵ W | 3,100 km square | 790 km square | 350 km square |
| One Deep city (2 GW) | 2×10⁹ W | 1.5 km square | 0.4 km square | — |

**The catches:**
- **Height.** During the Steam, ~48 bar of steam with a 62 km scale height (Mars's gravity is weak) only thins to ~1 millibar at **~670 km altitude**. The radiator would have to hang from orbital tethers. After the rain, a thinner, drier atmosphere means tens of km is enough.
- **Plumbing.** Up to 10¹⁶ W of heat must be carried up there by circulating fluid, a river system running vertically.
- **Heat pumps make it smaller but not cheaper.** Pumping Earth-temperature heat up to 600 K takes about as much work as the heat moved, so twice the power must be radiated (1.9×10¹⁶ W on ~1,140 km square).

**Verdict:** radiators **work**, and for a single city they're small and practical. For the whole planet, a **Mars sunshade** does the same job more simply. Blocking a watt of sunlight is as good as radiating away a watt of heat, and a shade is a thin film in space with no plumbing. Holding Mars back costs nothing at all.

### Risk: the crust drinks the sea

Hot water reacting with fresh rock forms **clays and serpentine**, locking water inside minerals. Scheller et al. (2021, *Science*) estimate that ancient Mars lost **30–99% of its original water** this way rather than to space.

- **Every Quench trades rain-years for sea.** How much water a given Quench locks away depends on rock chemistry, temperature and time, and is **genuinely uncertain**. That uncertainty is the drama.
- **Serpentine formation releases hydrogen** (useful for the Bosch reaction) **and heat** (a cost, working against the Quench).
- **CO₂ + rock → carbonates** pulls CO₂ out of the air, but barely changes the runaway limit, which is set by the steam itself.
- **Long-term,** the finished sea will keep slowly reacting with the crust. Mars will need occasional top-ups of hydrogen for as long as it has an ocean.

### Dropping a moon on Mars (the "Anvil" scenario, removed from the story; physics kept for reference)

| Body | Impact energy | × dinosaur-killer impact | Boils the sea? | Mars Δv |
|---|---|---|---|---|
| Himalia (Jupiter) | 1.9×10²⁶ J | 500× | no | 0.05 m/s |
| Europa (Jupiter) | 2.1×10³⁰ J | 5 million× | yes | 557 m/s |
| Callisto (Jupiter) | 4.8×10³⁰ J | 10 million× | yes | 1,152 m/s |

**Only very large bodies arriving from outside can move Mars, and any of them big enough to matter destroys everything on the surface.** Himalia equals 244 years of Lane deliveries in tonnage and 388 years of the heat budget in one strike, yet moves Mars by only 0.05 m/s. (A moon already orbiting Mars moves it by exactly zero: its momentum is already part of Mars's.)

## 13. The adopted Mars plan: the Unmaking (from `big_mars_opus.py`)

The super-AI rebuilds Mars from the rock of Jupiter's four large moons, moves it with the same rock, and fills its sea from orbit. Mars is empty throughout, so its surface never has to stay survivable.

### Why crash nothing

Any mass that settles onto Mars releases its fall energy. Even a perfectly gentle merger of the four moons releases 5.5×10³⁰ J, ~5× the energy to melt Mars. Crashed onto a bare Mars over 5,000 years, the surface would sit at ~1,500 K, and no water could be present (a steam sky caps cooling at ~0.28 kW/m², about 1,000× too little). **So the rock is caught in orbit, and its energy is shed in space.**

### Which moons, and the new Mars

| Option | Mass | Radius | Surface gravity | Notes |
|---|---|---|---|---|
| Mars today | 1× | 3,390 km | 0.38 g | |
| **Rock of all four Galilean moons (adopted)** | **×1.43** | **3,880 km** | **0.415 g** | Io and Europa whole; Ganymede and Callisto stripped of ice |
| Spare Europa | ×1.36 | 3,810 km | 0.410 g | the Europa Question |
| Whole moons, ice included | ×1.61 | 4,330 km | 0.38 g | 505 km global ocean, no land |
| Plus Mercury | ×2.37 | — | ~0.44–0.47 g | Mercury is spoken for |

**Gravity grows only with the cube root of mass** (g ∝ density × radius), and ice adds radius faster than pull. About **0.41–0.43 g is the practical ceiling**; 1 g would need ~2 Earth masses.

### The Stream: rock that moves Mars

Cheap Jupiter→Mars shots (perihelion ~1.5 AU) overtake Mars from behind and would push it **outward** by 1.7 km/s. Sun-diving shots meet it head-on and brake it:

| Shot perihelion | Launch v∞ at Jupiter | Brakes Mars (per kg) | Moves Mars (all the rock) | Arrival speed | Energy to dump |
|---|---|---|---|---|---|
| 1.5 AU | 4.3 km/s | −5.7 km/s | −1.70 km/s (outward) | 8.6 km/s | 1.0×10³¹ J |
| 0.6 AU | 7.1 km/s | 3.9 km/s | 1.15 km/s | 22.2 km/s | 6.8×10³¹ J |
| **0.25 AU (adopted)** | **9.1 km/s** | **10.6 km/s** | **3.18 km/s** | **28.3 km/s** | **1.1×10³² J** |

Mars needs 3.1 km/s to reach 1.2 AU, so **the rock alone does the move**: no Ceres. Alternating inbound and outbound legs cancels the radial pushes.

### The Ring: catching in orbit

| Unmaking lasts | Rock flow | Power dumped by the catchers | 1,500 K radiators |
|---|---|---|---|
| 500 yr | 17.4 billion t/s | 7.0×10²¹ W | 64× Mars's area |
| **1,000 yr (adopted)** | **8.7 billion t/s** | **3.5×10²¹ W** | **32× Mars's area** (6×10⁹ km²) |
| 2,000 yr | 4.3 billion t/s | 1.7×10²¹ W | 16× Mars's area |

- **Energy balance:** launching the rock from Jupiter's moons costs **3.6×10³¹ J**; the catchers capture **1.1×10³² J**, 3× as much, because the rock falls deep into the Sun's gravity on the way. Beamed back, it can power every launch. Peak power is ~10⁻⁵ of the Sun's output.
- **Lowering:** tethers bring the rock down cold; descending from orbit releases another 4.3×10³⁰ J, recovered by generators in orbit. The ground never heats.
- **Radiator mass is trivial** next to the rock; their area is the challenge. The 6×10¹⁹ kg of carbon left by the Bosch reaction is ample for carbon tethers and radiators.

### The sea, without steam

- Venus's CO₂ (2.3×10²⁰ kg, 7.3 Mt/s along the Lane) and Jupiter's hydrogen (2.1×10¹⁹ kg) are caught at the Ring, combined in orbit by the Bosch reaction, and stored as ice: **the Snowbank**, 1.9×10²⁰ kg of water. The reaction heat is radiated in orbit, not on Mars.
- **The Filling:** lowered over ~100 years at ~60 Mt/s. On the new Mars (31% more area) that is a **~1.0 km global-equivalent layer**, poured into basins shaped to give **~45% ocean**.
- The sea is only 0.08% of the rock's mass, so once the catching is done in orbit it no longer limits anything.

### Timeline

| Years | Mars |
|---|---|
| 0–400 | Build the Jovian railguns, the Ring and its radiators; the Venus shade and Lane |
| 400–1,400 | The Unmaking: rock delivered; Mars grows to 3,880 km and spirals to 1.2 AU. The Snowbank fills |
| 1,400–1,500 | The Filling |
| from ~1,500 | Greening; the Ring is dismantled |

### Caveats

- The new crust is laid down cold but the deeper rock is compressed and heated by its own weight; expect volcanism and a warmer interior for a very long time (a geologically "young" Mars).
- The Stream dips to 0.25 AU, so it crosses Mercury's, Venus's and Earth's orbits: the largest safety problem in the saga.
- Mars's rotation, axial tilt and day length change as mass is added. The Ring's aiming can tune them.
- Phobos and Deimos are absorbed into the Ring.

## 14. Fast Mercury: the Ice Stream (from `scripts/mercury_fast_opus.py`)

**The problem with the slow plan:** railguns plus Quaoar took ~10,000 years, and they aimed Mercury at 0.723 AU while Venus moves to 0.85 AU, so the two never met.

**The fix:** move Mercury fast, to Venus's *current* orbit (0.723 AU, a 12.85 km/s spiral), and have Venus capture it there by ~year 1,500. The Herd then moves the pair together.

| Source | How it pushes | Share of the 12.85 km/s |
|---|---|---|
| **Ice Stream** (Ganymede + Callisto ice, 1.2×10²³ kg, left over from the Unmaking) | Leaves Jupiter at v∞ ~8.2 km/s and dives to Mercury's distance, overtaking it from behind at ~17 km/s. A forward push moves Mercury outward. | **5.6 km/s (44%)** |
| **Quaoar** (169 dives, years 400–1,400) | Gravity tug passing ahead | 0.6 km/s (4%) |
| **The Forge's railguns** | Crust fired backward at Mercury's own orbital speed (48 → 35 km/s), so it falls into the Sun | **6.7 km/s (52%)** |

> **Adopted refinement (§14, section 4 of the script):** the railguns fire the *caught ice*, not Mercury's crust. Only **7.3×10²² kg** of ice is sent (64% of Ganymede's and Callisto's ice). Each tonne pushes twice, once when caught and once when fired, so **Mercury loses none of its own mass**. Railgun energy is 6.2×10³¹ J (~2×10²¹ W over 1,000 years), and the Lesser Ring recovers ~16%. The crust-firing table below is kept for comparison. The remaining 4.2×10²² kg of ice stays parked at Jupiter. Keeping the surplus on Mercury would bury it ~700 km deep.

**Railgun costs, crust-firing version** (1,000 years):

| Exhaust speed | Mercury mass lost | Energy | Power | Share of the Sun |
|---|---|---|---|---|
| **~41 km/s average, tuned to orbital speed (adopted)** | **~15%** | ~4×10³¹ J | ~1.3×10²¹ W | ~3×10⁻⁶ |
| 50 km/s fixed | 12.5% | 5.1×10³¹ J | 1.6×10²¹ W | 4×10⁻⁶ |
| 100 km/s | 6.4% | 1.1×10³² J | 3.4×10²¹ W | 9×10⁻⁶ |
| 200 km/s | 3.3% | 2.2×10³² J | 6.8×10²¹ W | 2×10⁻⁵ |

- **The Lesser Ring** catches the ice at Mercury (1.6×10³¹ J of arrival energy), which pays roughly a third of the railguns' energy. Letting the ice crash would melt the Forge.
- **Why tune the exhaust:** propellant (now the caught ice) leaves with heliocentric speed (orbital speed − exhaust speed). It falls into the Sun only if that is near zero. A fixed 50 km/s works at 0.387 AU, but at 0.723 AU it leaves the crust on retrograde orbits with perihelion ~16 solar radii, crossing the inner system for ages. Matching the exhaust to Mercury's orbital speed keeps the dust river falling into the Sun, at the cost of ~15% of Mercury's mass instead of 12.5%.
- **Capture:** Venus's Hill radius at 0.723 AU is ~1.0 million km, and stable moon orbits lie within ~340,000 km. Mercury spirals up to Venus's orbit, matches its speed with a railgun trim, and is placed at ~300,000 km. From Venus it looks ~1.8× the Moon's width and raises tides ~9× those the Moon raises on Earth.
- **The pair moves together:** Titan moves Venus and Mercury as one (Mercury adds ~6% to the mass), §15.
- **Caveats:** the Lesser Ring's arrival energy is spread over 1,000 years (~5×10²⁰ W). Over millions of years, tides will slowly change Mercury's orbit. With Mercury nearby, the Venus sunshade at L1 (~1 million km out) needs active station-keeping.

## 15. Venus: seas fast, shade forever, move optional (from `scripts/venus_fast_opus.py`)

**Design rule:** nothing depends on Venus's move. The seas, the shade and Mercury's capture all work at today's orbit (0.723 AU). The move to 0.85 AU is a later bonus.

### Venus's three heat problems

| Heat source | Size | Treatment |
|---|---|---|
| Making the seas (Bosch reaction, 4.7×10²⁶ J) | temporary | **Ignored.** The seas flash to ~36 bar of steam, and under a full shade Venus radiates the heat at the ~280 W/m² steam cap in **~114 years**, then it rains. |
| Venus's hot crust (735 K) | small | After the surface cools, the rock leaks 43 W/m² after 10 years and 14 W/m² after 100 years. |
| **Sunlight** | **permanent** | **The shade stays forever.** |

| Venus at | Absorbed sunlight (Earth-like albedo) | Shade must block | If the shade fails, seas boil in | Spacing from Earth |
|---|---|---|---|---|
| 0.723 AU | 456 W/m² | 47% | ~180 yr | 26 Hill radii |
| **0.85 AU** | 330 W/m² | **27%** | ~650 yr | 13 Hill radii |
| 0.92 AU | 281 W/m² | 15% | ~23,000 yr | 7 Hill radii: **unsafe for Earth** |
| 0.95 AU | 264 W/m² | 9% | never | 4 Hill radii: **unsafe for Earth** |

No safe orbit removes the need for a shade, so the shade is permanent. Shade mass is trivial (~10¹¹ kg at ~1 g/m²); Mercury's metal maintains it.

### The seas: Mercury's dowry, ~1,400–1,550

- Hydrogen: **2.1×10¹⁹ kg** for 1.9×10²⁰ kg of water (409 m global-equivalent).
- **Source:** 1.9×10²⁰ kg of Ice Stream water (0.3% of what reaches Mercury), split at Mercury: 3.0×10²⁷ J, about 17 days of the Forge swarm's output. The 1.7×10²⁰ kg of oxygen is fired as railgun propellant with the ice.
- **The Dowry stream:** capsules railgunned from Mercury (then near 0.70 AU) to Venus, a 0.3 km/s departure burn, a ~110-day coast and 0.3 km/s on arrival. They reach Venus's sky at ~10.4 km/s, so **skyhooks** take them in; dropping the cargo straight in would add 5.6×10²⁶ J of entry heat. Flow ~13 Mt/s over 50 years.
- **No ships.** *(Superseded: ~250,000 fusion tankers from Jupiter.)*
- Order: the Lane must finish removing Mars's half of the CO₂ (~1,400) before the steam phase, or the steam would re-evaporate the glaciers being mined.

### The move: Titan, the Great Shepherd

- **Why not many tugs?** Moving Venus + Mercury takes 2.72 km/s, a momentum of 1.4×10²⁸ kg·m/s. That's 2.3×10²⁴ kg of tug passes at 1.1 Venus radii. The whole asteroid belt (2.4×10²¹ kg) needs ~940 loops, **~7,500 years**.
- **Titan** (1.35×10²³ kg). Freeing it from Saturn and putting it on a Jupiter–Venus loop takes ~4.1 km/s (2.5 to leave Saturn, then a 1.6 km/s powered flyby at Jupiter). That burns ~8% of Titan as railgun propellant: 1.3×10³¹ J, ~4×10²¹ W over 100 years. It must pass outside Venus's Roche limit for Titan (3.4 Venus radii).
- **Because the seas already exist, the pass distance is set by tides:**

| Pass distance | Per pass | Passes | Time | Brief tide (× Moon's on Earth) |
|---|---|---|---|---|
| 4 R_V | 56 m/s | 49 | ~390 yr | 7,400× (only before seas exist) |
| 10 R_V | 24 m/s | 115 | ~920 yr | 470× |
| **20 R_V (adopted, ~121,000 km)** | **12 m/s** | **225** | **~1,800 yr (~1,600–3,400)** | **~60× (~20 m equilibrium; real surges depend on coastlines)** |
| 30 R_V | 8 m/s | 335 | ~2,700 yr | 17× |

- Titan passes inside Mercury's orbit (~300,000 km), timed to avoid Mercury. Each pass nudges Mercury a few m/s, which is trimmed out.
- **If the timing fails (the Hammer's Gambit, `scripts/gambit_opus.py`):** Titan passing 10,000–50,000 km from Mercury kicks it ~30–160 m/s. That can't drop Mercury onto Venus (a grazing path needs ~830 m/s), but it makes Mercury's orbit eccentric: its closest approach falls to ~170,000–270,000 km, and its tides grow from 9× to as much as ~50× the Moon's. Swinging Mercury out to the shade would need ~250 m/s.

### The payoff: commerce with Earth

| | Venus at 0.723 AU | Venus at 0.85 AU |
|---|---|---|
| Closest approach | 0.277 AU (2.3 light-min) | **0.150 AU (1.2 light-min)** |
| Low-energy transfer Δv | 5.2 km/s | **2.5 km/s** |
| Low-energy trip | 146 days | 162 days |
| Low-energy launch windows | every 1.6 yr | **every 3.6 yr** |
| Shade must block | 47% | **27%** |

**The honest trade:** Venus comes twice as close and cheap freight costs half the Δv, but the cheapest launch windows come less than half as often, because the two planets' orbits now run more nearly in step. Fusion ships that don't wait for windows gain the most.
