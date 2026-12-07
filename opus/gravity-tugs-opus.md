# Gravity Tugs: Moving Worlds and Hauling Jupiter's Hydrogen

*A design note for THE LONG GARDEN. Numbers come from `orbital_calcs_opus.py` (tug flybys) and `hydrogen_haul_opus.py` (hydrogen). See also `physics-opus.md` and `story-bible-opus.md`.*

---

## 1. What a gravity tug is

A gravity tug is a large asteroid flown on a repeating loop between **Jupiter** and a **target planet**. It never touches either one. Every pass trades a little momentum by gravity alone.

**One cycle:**
1. **At the target planet**, the tug passes close (~1.1 planet radii). The planet is pulled toward the tug:
   - The tug passes **behind** the planet → the planet is held back → it **slows and sinks sunward** (Mars, in the earlier plan; Mars is now moved by moon rock instead, `physics-opus.md` §13).
   - The tug passes **ahead** of the planet → the planet is pulled forward → it **speeds up and moves outward** (Venus, Mercury).
2. **At Jupiter**, a second flyby undoes the change to the tug and aims it back at the planet.
3. **Between passes**, thrusters make small corrections (a few m/s). Over a long coast, those tiny nudges decide where the next flyby lands.

**Why it works:** no mass is thrown away and almost no fuel is burned. **Jupiter pays the energy bill**, and all three planet moves together shift Jupiter only **0.018 AU inward**.

It is a spacecraft gravity assist in reverse. A probe passing behind a planet speeds up because the planet slows down. Here the planet's change is the goal.

---

## 2. The tug fleet

> **Update (adopted plan, `physics-opus.md` §15):** the Herd and Ceres are **retired**. Small tugs can't move Venus quickly; even the whole asteroid belt would need ~7,500 years. **Titan** (1.35×10²³ kg) moves Venus and its moon Mercury from 0.723 to 0.85 AU, passing at ~20 Venus radii every ~8 years, years ~1,600–3,400. **Venus's hydrogen comes from Mercury** ("the Dowry": Ice Stream water split at Mercury and railgunned to Venus, ~1,400–1,450), not by tug. The Herd sections below are kept as background physics.

How far one flyby bends a tug depends on how fast it arrives: Δv = 2v∞ / (1 + r_p·v∞²/μ).

| Tug | Target | Arrives at planet | Bend per pass | Passes (10,000 yr) | One every |
|---|---|---|---|---|---|
| **Titan** (1.35×10²³ kg), adopted | Venus + Mercury → 0.85 AU | 11.4 km/s | 0.46 km/s at 20 R_V | **225** | **~8 yr, ~1,600–3,400** |
| ~~Ceres (9.4×10²⁰ kg)~~ retired | Venus | 11.4 km/s | 6.23 km/s | — | — |
| ~~The Herd: Vesta, Pallas, Hygiea~~ retired | Venus | 11.4 km/s | 6.23 km/s | — (alone: ~33,000 yr) | — |
| **Quaoar** (1.2×10²¹ kg) | Mercury → 0.723 AU (fast plan: ~4% of the push; railguns and the Ice Stream do the rest, `physics-opus.md` §14) | 17.4 km/s | 0.92 km/s | **169** (years 400–1,400) | **5.9 yr** |

### The Jupiter end of each loop

Every tug swings past Jupiter at about **Callisto's orbital distance (26 Jupiter radii)**. That is far outside the zone where tides would tear a rocky body apart (~2–2.5 Jupiter radii), and outside the worst of Jupiter's radiation belts.

| Tug | Arrives at Jupiter | Turned by | Speed at closest approach |
|---|---|---|---|
| Ceres (on a Venus loop, like the Herd) | 6.6 km/s | 75° | 13.4 km/s |
| The Herd | 6.6 km/s | 75° | 13.4 km/s |
| Quaoar | 8.2 km/s | 60° | 14.2 km/s |

Callisto orbits at 8.2 km/s. A depot near Callisto's orbit sees each tug fly by at **4–6 km/s**, a manageable speed difference for a cargo handoff.

---

## 3. The hydrogen haul

Every tug already visits Jupiter, the largest store of hydrogen in the solar system, once per loop. **Why not load it up?**

### Why the tugs can't scoop it themselves

- **Tides:** a dwarf planet inside ~2.5 Jupiter radii breaks apart.
- **Speed:** skimming Jupiter's clouds means hitting gas at ~60 km/s. A tug that dipped in would be burned and braked out of its loop.
- **Radiation:** Jupiter's inner belts would sterilise any crew within hours.

So the tugs **try to grab hydrogen by proxy**. A chain of smaller machines does the scooping and hands the hydrogen to each tug as it passes.

### The chain

```
 Jupiter's clouds        Callisto-orbit depot         Passing tug              Venus / Mars
 ───────────────        ────────────────────         ───────────              ────────────
 DIPPERS skim the  ──►  liquefy, freeze to    ──►   pods launched to   ──►  pods released on
 upper atmosphere,      slush, pack in pods         match the tug,          final approach,
 scoop H₂, burn its                                 land on it (escape      enter the atmosphere,
 own deuterium to                                   speed only ~0.5 km/s),  feed water reactors
 climb out                                          stored in shadowed
                                                    cryo-vaults
```

1. **Dippers.** Fusion-powered scoop craft dive into Jupiter's upper atmosphere, collect hydrogen, and climb out. (NASA studies by Palaszewski have looked at mining gas-giant atmospheres; most target Uranus and Saturn, which have shallower gravity wells.)
2. **The Depot**, parked near Callisto's orbit: liquefies the hydrogen, freezes it into **slush (86 kg/m³)**, and packs it into shielded pods.
3. **The handoff.** As a tug swings past at 4–6 km/s, the depot's launcher fires pods onto the tug's path. Each pod matches speed and lands. A Ceres-sized body has an escape speed of only ~0.5 km/s, so landing is gentle.
4. **Storage.** Pods go into **cryo-vaults** dug into the tug's permanently shadowed side, kept below 14 K (the temperature at which hydrogen freezes) by radiators. The run to Venus or Mars takes ~2.5–3 years.
5. **Delivery.** Shortly before each close pass, the tug releases its pods. They enter the planet's atmosphere directly: **7.7 km/s at Mars** (like a normal Mars landing) and **15.4 km/s at Venus** (like a fast Earth return, but into a very thick atmosphere).

### Jupiter's hydrogen pays its own way

Lifting hydrogen out of Jupiter's deep gravity well costs **1.8×10⁹ J per kg**, more than the chemical energy in rocket fuel. But Jupiter's hydrogen contains **deuterium** (heavy hydrogen, 26 atoms per million), and fusing it releases **3.45×10¹⁴ J per kg of deuterium**.

| Delivery period | Hydrogen flow from Jupiter | Power to lift it | Fusion power in its own deuterium |
|---|---|---|---|
| 10,000 yr | 75,000 t/s | 1.3×10¹⁷ W | 1.3×10¹⁸ W (**10× the lift**) |
| 8,000 yr | 93,000 t/s | 1.7×10¹⁷ W | 1.7×10¹⁸ W (**10× the lift**) |

The haul powers itself, with a tenfold margin for inefficiency. The whole job removes **one hundred-millionth** of Jupiter's mass.

---

## 4. Making water

Hydrogen alone isn't water. It needs oxygen, and each planet supplies that differently.

### Venus: hydrogen + CO₂ (the Bosch reaction)

**CO₂ + 2 H₂ → C + 2 H₂O**
*44 kg of CO₂ + 4 kg of H₂ → 36 kg of water + 12 kg of graphite*

Venus has too much CO₂, so every kilogram of hydrogen does double duty: it **makes water and removes air**.

| Share of Venus's CO₂ converted | Hydrogen needed | Water made | Global-equivalent depth | Graphite left over |
|---|---|---|---|---|
| 100% | 4.2×10¹⁹ kg | 3.8×10²⁰ kg | 818 m | 1.3×10²⁰ kg |
| **50% (the saga's plan)** | **2.1×10¹⁹ kg** | **1.9×10²⁰ kg** | **409 m** | **6.3×10¹⁹ kg** |
| 25% | 1.0×10¹⁹ kg | 9.4×10¹⁹ kg | 204 m | 3.1×10¹⁹ kg |

- A 409 m global-equivalent ocean pools in Venus's lowlands, which cover most of the planet. **Venus gets real seas.**
- The other half of the CO₂ is handled as in `physics-opus.md`: frozen under the shade, then capped or sequestered.
- **Graphite** (6.3×10¹⁹ kg, a ~60 m global layer) becomes building material, and black plains of carbon.
- **The reaction gives off heat**, ~1.9×10¹⁵ W averaged over 8,000 years. That is about 1.6% of the sunlight Venus would absorb unshaded, easily handled by the shade.
- **Per Herd pass: 5.4×10¹⁵ kg of hydrogen**, a slush ball 25 km in radius.

### Mars: hydrogen + rust (iron oxide reduction)

> **Update: Mars needs no tug and no rust.** In the adopted plan (`physics-opus.md` §13), the rock of Jupiter's four large moons rebuilds Mars and its momentum moves Mars to 1.2 AU, so **Ceres is free and joins the Herd at Venus**. Mars's **2.1×10¹⁹ kg of hydrogen** travels from Jupiter alongside the moon-rock Stream to the catcher Ring in Mars orbit, where it is combined with Venus's CO₂ into water and stored as ice (the Snowbank), then lowered in the Filling (~years 1,400–1,500). The rust route below is kept as background physics only.

**FeO + H₂ → Fe + H₂O**
*72 kg of iron oxide + 2 kg of H₂ → 18 kg of water + 56 kg of iron metal*

Mars has very little air, so the oxygen must come from its **rusty crust** (~18% iron oxide).

- The plan: **hydrogen makes half of the Martian ocean** (2.4×10¹⁹ kg of water). Mars's own ice and Saturn's rings supply the rest.
- This takes **2.6×10¹⁸ kg of hydrogen** and processes **5.3×10²⁰ kg of crust**, a layer about 1.3 km deep if spread over the whole planet. In practice, regions are strip-mined over millennia.
- The by-product is **7.4×10¹⁹ kg of iron metal**, the largest iron supply in the solar system, available for habitats and ships.
- **Per Ceres pass: 3.7×10¹⁵ kg of hydrogen**, a slush ball 22 km in radius.

### Hydrogen vs. shipping ice

| | Ship hydrogen | Ship water ice (e.g. from Callisto, Saturn's rings) |
|---|---|---|
| Mass shipped per kg of water | **0.11 kg** | 1 kg |
| Oxygen source | the planet (CO₂ or rust) | comes with the ice |
| Side benefit | Venus: removes CO₂. Mars: makes iron | Impacts heat Mars |
| Difficulty | cryogenic storage, chemical plants | heavy, but simple |

**For Venus, hydrogen is the right import.** For Mars it is a choice. The adopted plan uses hydrogen + Venus CO₂, combined in orbit; the stripped ice of Ganymede and Callisto (~600× what Mars's sea needs) is a ready alternative.

---

## 5. Hazards and story hooks

- **Vault failure.** A cryo-vault breach lets thousands of tonnes of hydrogen boil off at once and jet from the tug like a rocket. That knocks it off course, and a 500-km world now heads for the wrong target.
- **The Earth crossing.** The Herd's Jupiter–Venus loops cross Earth's orbit twice per cycle. Each pass, now carrying a 25-km ball of hydrogen, is cleared by the Earth Assembly centuries in advance.
- **Dipper crews.** The most dangerous job in the solar system: diving into Jupiter's storms for hydrogen. Dipper families become the saga's whalers: rich, superstitious, short-lived.
- **The Depot handoff.** A launch-window miss means a pass with no cargo, and a decade of drought for Venus's reactors.
- **Pod storms.** Every ~8 years, a Herd pass seeds Venus's sky with thousands of glowing entry trails.
- **Venus's black plains.** Graphite deserts left by the Bosch reactors. Some want them buried; others call them Venus's new mountains.
- **Quaoar's own water.** Quaoar boils off ice at every dive past Mercury. Divers argue it should be captured and sent to Venus, not lost as a comet tail.

---

## 6. Assumptions and sources

**Assumptions:**
- Circular, coplanar orbits. Tug loops are tangent to Jupiter's orbit and the target planet's.
- Flybys at 1.1 planet radii; Jupiter flybys near Callisto's orbit (26 Jupiter radii).
- Jupiter's D/H ratio is 2.6×10⁻⁵; D-D fusion is fully burned at 7.2 MeV per deuteron.
- Bosch reaction heat ~90 kJ per mol of CO₂.
- The Martian crust is 18% FeO, at a density of 2,900 kg/m³.
- 10,000-year flyby schedules, from `orbital_calcs_opus.py`.

**Sources:**
- Korycansky, Laughlin & Adams (2001), *Astronomical engineering: a strategy for modifying planetary orbits*, Astrophysics and Space Science 275: 349–366. The gravity-tug concept.
- Birch, P. (1991), *Terraforming Venus Quickly*, JBIS 44: 157–167. Venus sunshade and hydrogen import.
- Palaszewski, B., NASA Glenn Research Center, papers on outer-planet atmospheric mining (2000s–2010s).
