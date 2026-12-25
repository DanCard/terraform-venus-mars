# Why We Don't Build a "Hot Mars": Crashing Rocks Directly vs. The Ring

> **Question:** What happens if we skip Mars's orbital catcher (**The Ring**) and simply crash the incoming Jovian moon rock (`2.74 × 10²³ kg`) and Mercury retrograde rock (`4.20 × 10²² kg`) directly onto Mars, letting the planet overheat?
> **Short answer:** Mars turns into a **`4,358 K` rock-vapor mini-star** (shining **`90×` brighter than the Full Moon** in Earth's sky), hypervelocity `22–45 km/s` strikes carry **`15×–62×` Mars's escape energy** and **erode Mars instead of growing it**, and even if mass somehow stuck, growing a crust solid enough to hold an ocean adds a **`~6,000-year` cool-down delay** (or **`~1.4 million years`** if water is added too early).

*(All numbers backed by [neon/scripts/hot_mars_neon.py](scripts/hot_mars_neon.py), coupled with [neon/scripts/mercury_rock_mars_neon.py](scripts/mercury_rock_mars_neon.py) and [opus/scripts/big_mars_opus.py](../opus/scripts/big_mars_opus.py) §6.)*

---

## 1. Mars Turns Into a `4,358 K` Rock-Vapor Mini-Star

Delivering the combined `3.16 × 10²³ kg` of rock directly onto Mars without orbital braking dumps **`1.10 × 10³² J`** of kinetic energy directly into the planet — **`60×` the energy required to melt all of new Mars into magma**. Only **`0.55%`** (`6.0 × 10²⁹ J`) is absorbed melting the incoming rock; the other **`99.45%`** must be radiated straight off Mars's surface while the bombardment is underway:

| Delivery Window | Surface Power | Mean Heat Flux | Surface Temp (`T_surf`) | Planetary State | Brightness from Earth (`0.20 AU`) |
| :--- | :---: | :---: | :---: | :--- | :---: |
| **`1,000 yr` (canon pace)** | `3.45 × 10²¹ W` | `20,461 kW/m²` | **`4,358 K`** | Rock vapor / K-dwarf starlike | **`90.2×` Full Moon** |
| `2,000 yr` | `1.73 × 10²¹ W` | `10,231 kW/m²` | `3,665 K` | Rock vapor / starlike | `45.1×` Full Moon |
| `5,000 yr` | `6.90 × 10²⁰ W` | `4,092 kW/m²` | `2,915 K` | Boiling magma ocean | `18.0×` Full Moon |
| `10,000 yr` | `3.45 × 10²⁰ W` | `2,046 kW/m²` | `2,451 K` | Boiling magma ocean | `9.0×` Full Moon |
| `20,000 yr` | `1.73 × 10²⁰ W` | `1,023 kW/m²` | `2,061 K` | Global lava ocean | `4.5×` Full Moon |

- **Above the boiling point of rock (`~2,800–3,000 K`):** At the `1,000–2,000 yr` fast pace, Mars isn't merely covered in lava—its entire outer shell vaporizes into a thick, incandescent silicate-vapor (`SiO`/`MgO`) photosphere radiating like an orange dwarf star.
- **Even slowing down `20×` doesn't avoid melting Mars:** Even stretched over `20,000 years`, Mars still sits at `2,061 K` (a global magma ocean).
- **Earth's sky:** At `1,000-year` pace and closest approach (`0.20 AU`), glowing Mars shines **`90×` brighter than the Full Moon**—bright enough to cast sharp orange shadows across Earth at midnight.

---

## 2. The Real Physics Killer: Hypervelocity Impact Erosion (Blowing Mars Away)

Thermal escape of heavy silicate vapor at `4,358 K` is actually modest (`SiO` thermal speed `v_mp = 1.28 km/s` vs. Mars escape `5.70 km/s`, Jeans parameter `λ ≈ 19.7`, though lighter volatiles like water vapor at `λ ≈ 8.1` and hydrogen escape rapidly).

**The true showstopper is mechanical impact erosion:**

| Incoming Stream | Arrival Speed | Specific Kinetic Energy | Multiple of Mars Binding Energy (`16.2 MJ/kg`) |
| :--- | :---: | :---: | :---: |
| **Jovian Stream** (`q = 0.64 AU`) | `22.1 km/s` | `244 MJ/kg` | **`15.0×` escape energy** |
| **Mercury Retrograde Rock** | `45.0 km/s` | `1,013 MJ/kg` | **`62.3×` escape energy** |

- Mars's escape velocity is only **`5.03 → 5.70 km/s`**.
- Hypervelocity impacts at `4×–8×` a planet's escape velocity do **not** cleanly accrete mass—the shockwave blasts colossal plumes of molten ejecta and vaporized rock straight back above `5.7 km/s`!
- Instead of building Mars up to `3,938 km` / `0.420 g`, un-caught `45 km/s` Mercury slugs risk **net erosion** of Mars's mantle while spraying a deadly debris field across Earth's `1.00 AU` orbit.
- Worse, slowing the bombardment down to `10,000` or `20,000 years` **does not fix impact erosion**—each individual slug still slams into Mars at `22–45 km/s`.

---

## 3. Post-Bombardment Cool-Down: Where `T⁴` Helps — and Where It Stops

Even if Mars kept all its mass, crashing the rocks leaves behind a whole-mantle magma ocean (`~1.01 × 10³⁰ J` of stored mantle heat above solid rock). Stefan–Boltzmann `T⁴` radiation behaves very differently across three regimes:

1. **Phase A — Bare Magma `T⁴` Cooling (`~360 yr`, fast!):**
   - While liquid lava stays exposed to space (because dense solid basalt crusts initially sink/founder back into the convecting magma), `T⁴` radiation works at full blast!
   - Cooling the entire molten mantle from `4,358 K` down to `1,500 K` takes only **`~195 yr`**, and radiating its latent heat of freezing at `1,500 K` (`287 kW/m²`) takes **`~163 yr`** — **`~358 years`** total!
2. **Phase B — Conductive Solid Crust Bottleneck (`~730 → 6,300 yr` dry):**
   - Once a stable solid rock lid forms, space no longer sees `1,500 K` magma — it sees cool surface rock (`~220–270 K`), and heat can only escape upward by slow **rock conduction** (`q = k·ΔT/d`, `k ≈ 3 W/m·K`).
   - Because conductive growth time scales as `d² ∝ 1/q²`, the dry waiting time depends on how thin and volcanically active a crust you are willing to pour an ocean onto (at `1.20 AU`, Mars absorbs `165 W/m²` of sunlight, leaving headroom below the `280 W/m²` steam runaway ceiling):

   | Allowed Geothermal Leak (`q`) | Solid Crust Thickness (`d`) | Conductive Lid Time | Total Dry Wait (`A + B`) | Seafloor Stability |
   | :---: | :---: | :---: | :---: | :--- |
   | **`5 W/m²`** *(Opus baseline)* | **`780 m`** | `5,950 yr` | **`~6,310 yr`** | Calm, thermally negligible vs. sunlight |
   | `10 W/m²` | `390 m` | `1,487 yr` | `~1,845 yr` | Warm seafloor; moderate volcanic risk |
   | `20 W/m²` | `195 m` | `372 yr` | `~730 yr` | Hot, volcanically spicy; cracking risk |
   | `50 W/m²` | `78 m` | `59 yr` | `~417 yr` | Unsafe — quakes fracture crust into magma |

3. **Phase C — The Steam Trap (`~1.43 million years`!):**
   - If water is added while magma is still exposed — or if quakes crack a thin `78–195 m` crust open — water flashes into a global opaque steam atmosphere.
   - **Why `T⁴` gets hijacked:** Water vapor is opaque in the thermal infrared, so space can no longer see the `1,500 K` lava below. It only sees the cold top of the steam cloud deck radiating at **`T_eff = 265 K`** (`σ · 265⁴ = 280 W/m²`, the Simpson–Nakajima runaway greenhouse ceiling) — slashing `T⁴` cooling by **`1,000×`**.
   - Subtracting `165 W/m²` of absorbed sunlight at `1.20 AU` leaves only **`115 W/m²`** of net cooling — trapping the mantle's heat for **`~1.43 million years`** (`~584,000 yr` even under a full-planet sunshade)!

### 3.1 Can a Super-AI Beat the `6,000-Year` Passive Lid in `~400–500 Years`? (**Yes!**)

Crucial distinction (2026-12-25): the `5,950-year` lid wait assumes **passive, untouched conduction** down to an ultra-quiet `5 W/m²` seafloor. Once the whole mantle finishes freezing solid in **`~335–358 yr`** (leaving hot *solid* `1,500 K` rock below, just like Earth's `1,600 K` mantle `7 km` under the Pacific today), the **entire top `1 km` of hot crust** contains only **`7.0 × 10²⁶ J`** — **`~1,000×` less heat** than the whole mantle!
- Radiated straight to vacuum at `1,500 K`, all of that heat leaves in **`0.40 yr` (`5 months`)**; even at solid dark-red `800 K`, it leaves in **`4.9 yr`**.
- **Super-AI Active Cooling Options (Total Wait `~400–500 yr`, NOT `6,000 yr`):**
  1. **Dry "Churn & Terrace" (`~50–100 yr` crust quench → `~400–450 yr` total):** Autonomous excavators trench, crush, and turn over the top `1 km` of dry hot basalt while exposing fresh `800–1,200 K` gravel to vacuum radiation (lifting `1 km` of rock by `100 m` across all of Mars takes only **`~76 TW` over `100 yr`** — `~75,000×` less power than Mercury's Forge!), simultaneously sculpting Mars's custom continents and ocean basins.
  2. **Sunshaded Hydrothermal Quench (`~475 yr` for a full `1 km` crust):** Deploy a temporary L1 sunshade (removing `165 W/m²` sunlight) and meter water onto a thin `~100 m` crust at `~240 W/m²` (safely below the `280 W/m²` runaway cap) so cold water fractures the basalt and flushes heat out like Earth's mid-ocean ridges.
  3. **Accept a warm `20–30 W/m²` young seafloor:** Even *passively*, a `130–195 m` crust takes only `165–372 yr` (`~500–700 yr` total).
  *(By contrast, static deep borehole heat-pipes hit a rock-diffusion limit: `40–56 m` diffusion length in `50–100 yr` demands `15–31 billion` boreholes spaced every `80–112 m`.)*

**Key takeaway:** Cooling alone does *not* make direct bombardment impossible for gentle impacts (like the `7.4–8.2 km/s` Ganymede crash). For canon's **`22–45 km/s` orbital-braking rock streams**, the truly unfixable killer without orbital braking is **hypervelocity impact erosion (`15×–62× v_esc²`)**, not post-impact cooling!

### 3.2 Alternative Ways to Stop the `22–45 km/s` Splash (Without an Orbital Coilgun Ring?)

| Idea | Physics Verdict | Key Numbers |
| :--- | :--- | :--- |
| **Ground-based reverse mass drivers on Mars** | **Stops splash**, but struggles with canon's `3.5 × 10²¹ W` heat & `550 km` surface burial | Compact tracks (`5–25 km` @ `22 km/s`; `21–103 km` @ `45 km/s`), *but* `95%` captured electricity still must be beamed off-planet, and `5%` waste heat (`1.4 × 10²⁰ W`) heats Mars to **`1,956 K`** molten lava under rising terrain. |
| **Splash into something soft/gooey (magma, mud, foam)** | **Fails completely** at hypervelocity | Ram pressure `½ρv²` = **`733 GPa`** (`22 km/s`) to **`3,038 GPa`** (`45 km/s`, `30 million atm` — `50×` stronger than diamond!). Every solid, liquid, or goo behaves as an identical plasma fireball expanding above escape speed. |
| **Drop slugs down a deep vertical hole** | **Backfires as a giant cannon** (and holes melt) | A `1 Mt` slug @ `45 km/s` = **`242 Mt TNT`** (`5×` Tsar Bomba) in `2 ms`. An open shaft focuses plasma straight back out into space. Even tiny `1 t` slugs (`0.24 kt`, `75 m` containment) fail once `3.5 × 10²¹ W` melts the entire crust to `4,358 K`. |
| **Passive "Orbital Sandbag / Colliding-Beam Ring"** | **Genuinely works!** Strongest non-coilgun alternative | Smash `22–45 km/s` streams into a dense orbiting ring of crushed rock/sand (`4,500 → 30,000–50,000 km`, `28×–80×` Big Mars area) or collide opposing streams inside Mars's Hill sphere. Zero precision coilguns; the hot orbiting cloud radiates `3.5 × 10²¹ W` to space at **`1,411–1,828 K`**, recondenses, and settles onto Mars at `≤3.5 km/s` (**zero splash erosion**) while still transferring `100%` orbital braking to Mars! |

---

## 4. Opportunity Costs: Lost Energy & Lost Continents

Crashing rocks directly onto Mars also throws away two huge engineering advantages of **The Ring**:
- **Wasted braking power (`3.47 × 10²¹ W`):** Electromagnetic catchers turn the incoming kinetic energy into usable power (equal to **`3.5×` Jupiter's entire Unmaking launch energy**, or **`63%` of Mercury's entire mass-driver power budget**). Crashing turns `100%` of it into destructive heat.
- **No designed geography:** A molten planet freezes into random volcanic plains and craters. Lowering rock cold down **tethers** lets **The Steward** sculpt Mars's continents and ocean basins (`~45%` ocean, `≤50%` canon cap) directly to order.

---

## 5. Summary Comparison: Hot Mars vs. Cold Mars (The Ring)

| Factor | Hot Mars (Direct Crashes) | Cold Mars (Canon — The Ring) |
| :--- | :--- | :--- |
| **Delivery time** | `1,000 yr` (+ `~6,000 yr` crust wait) | `1,000 yr` (`400–1,400`, zero cool-down wait) |
| **Mars opens to settlers** | `~Year 7,500+` | **`~Year 1,500`** |
| **Peak surface temperature** | **`4,358 K`** (vaporized rock) | Cool solid surface (heat radiated at `1,500 K` in orbit) |
| **Mass retention** | Severe hypervelocity impact erosion (`15×–62× v_esc²`) | `100%` mass captured cleanly, zero ejecta debris |
| **Energy recovery** | `0%` (wasted as magma heat) | Up to `3.47 × 10²¹ W` recoverable in orbit |
| **Geography & Oceans** | Random lava plains; steam-trap catastrophe if wet early | Custom continents (`~45%` ocean), **The Filling** starts immediately |

**Conclusion:** **The Ring** is non-negotiable for a fast, physically honest Mars. Skipping it breaks mass growth (impact erosion), breaks the `~1,500-year` timeline (`+6,000 yr` crust cool-down), threatens Earth with impact ejecta, and wastes `1.1 × 10³² J` of recoverable energy.
