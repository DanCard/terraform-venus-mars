# Engineering Plan: Crashing Ganymede into Mars via Self-Propelled Mass Accelerator

> **Core Concept:** Mount a fusion-powered electromagnetic **mass accelerator** on **Ganymede** to push Ganymede out of Jupiter's gravity well and onto a collision course with **Mars**—while aiming the **accelerated propellant slugs** so they *also* land on Mars.
> **Physics Verdict:** **It works—and Jupiter's gravity makes the "double-delivery" trick possible!** Firing mass **backward** (clockwise) during Ganymede's Sun-away/leading quadrant around Jupiter simultaneously pushes Ganymede **prograde out of Jupiter** AND uses Jupiter's gravity to bend the backward-fired slugs **`~110°–150°` clockwise** onto **pure retrograde heliocentric transfers straight to Mars**.
> **One Non-Negotiable Rule:** **Never drop Ganymede's `800 km` water-ice shell (`6.67 × 10²² kg`) onto molten Mars.** Keep Mars **100% dry** until after the rocky core impacts and solidifies—otherwise Mars drowns under a `357 km` Ice-VI ocean, *loses* surface gravity (`0.380 g → 0.318 g`), and locks into a **`1.4–3.4 million-year`** steam-atmosphere cool-down trap.

*(All numbers verified by [ganymede_mass_accel_plan_neon.py](scripts/ganymede_mass_accel_plan_neon.py), [ganymede_mass_driver_check_neon.py](scripts/ganymede_mass_driver_check_neon.py), and [ganymede_mars_crash_neon.py](scripts/ganymede_mars_crash_neon.py). Status: **Proposal / Alternative Plan** — does not alter `canon/decisions.md` unless approved by the owner.)*

---

## 1. Why the "Backward Fire = Forward Delivery to Mars" Trick Works

At first glance, a mass accelerator pushing Ganymede toward Mars seems to face a vector paradox: if you fire mass backward to push yourself forward, shouldn't the exhaust fly away from your target?

Inside **Jupiter's deep gravity well**, orbital mechanics turns that paradox into an advantage:

1. **Ganymede orbits Jupiter counter-clockwise** at `v_orb = 10.88 km/s` (`r = 1.070 million km`, `T = 7.16 days`).
2. When Ganymede passes through the **Sun-away / leading firing arc (`φ ≈ 12°–60°`**, where `0°` points away from the Sun and `90°` points along Jupiter's orbit):
   - **Recoil on Ganymede:** Firing **backward** (clockwise) pushes Ganymede **counter-clockwise (prograde around Jupiter)**, raising its orbital energy and spiraling Ganymede outward toward Jupiter's Hill sphere (`53.1 million km`).
   - **Trajectory of the Fired Slugs:** Fired clockwise faster than `v_orb + v_esc,J` (`27.0 km/s` at start, falling smoothly to **`7.8 km/s`** near `26.5 million km`), each slug escapes Jupiter on a **clockwise hyperbola**. Jupiter's immense gravity bends the slug **`110°–150°` clockwise** so it exits Jupiter's Hill sphere at **`270°` — pure retrograde relative to Jupiter's orbit around the Sun** — falling directly down onto a **Mars-intercept transfer ellipse**!
3. **Automatic Circularization Bonus:** Because Jupiter orbits the Sun every `11.86 years`, firing only inside the Sun-relative `φ ≈ 12°–60°` window naturally sweeps the inertial thrust vector `360°` every `11.86 years`. That keeps Ganymede's outward spiral smooth and near-circular without fighting runaway eccentricity.
4. **Built-In Fuel Supply (No Solar Power Required at `5.2 AU`):**
   - Ganymede's `6.67 × 10²² kg` water-ice shell contains **`2.33 × 10¹⁸ kg` of deuterium** (at `1×` VSMOW `D/H = 1.56 × 10⁻⁴`).
   - Catalyzed **D–D fusion** at `35%` net jet efficiency yields **`2.81 × 10³² J`** of usable propulsion energy (`24.2 days` of the Sun's total luminosity).
   - The entire Ganymede-to-Mars mission burns only **`2.3%–4.3%`** of Ganymede's own built-in deuterium!

| Ganymede Orbit Radius | `v_orb` | `v_esc,J` | Optimal Firing Angle `φ` | Muzzle Speed (`q = 1.50 AU` Hohmann) | Muzzle Speed (`q = 0.60 AU` Braking) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `1.07M km` (`1.0×`, start) | `10.88 km/s` | `15.39 km/s` | `59.7°` | **`27.0 km/s`** | `27.9 km/s` |
| `2.14M km` (`2.0×`, past Callisto) | `7.69 km/s` | `10.88 km/s` | `49.5°` | `19.6 km/s` | `20.8 km/s` |
| `5.35M km` (`5.0×`) | `4.87 km/s` | `6.88 km/s` | `34.0°` | `13.2 km/s` | `15.0 km/s` |
| `10.70M km` (`10.0×`) | `3.44 km/s` | `4.87 km/s` | `22.8°` | `10.3 km/s` | `12.3 km/s` |
| `26.76M km` (`25.0×`, `0.5 R_Hill`) | `2.18 km/s` | `3.08 km/s` | `11.7°` | **`7.9 km/s`** | `10.2 km/s` |

---

## 2. Three Mission Architectures (Choose Your Trade-Off)

All three architectures keep Mars **dry** during delivery (avoiding the `1.4–3.4 Myr` steam trap) and reserve just **`0.3%`** of Ganymede's ice (`2.1 × 10²⁰ kg`) in Mars's high orbital **Snowbank** for the post-cooling ocean.

| Parameter | **Plan 1 (Recommended): Dry-Core Spiral, Hohmann Slugs (`q = 1.50 AU`)** | **Plan 2: Dry-Core Spiral, Braking Slugs (`q = 0.25 AU`)** | **Plan 3: Self-Stripping Ice-Burn Escape (Whole Dry Core)** | *(Anti-Pattern: Wet Whole Ganymede)* |
| :--- | :---: | :---: | :---: | :---: |
| **Ice handling** | Strip ice first (`99.4%` parked at Jupiter; `0.3%` to Mars orbit) | Same as Plan 1 | Burn `100%` ice outward (`v_e = 18 km/s`, non-Mars) to lift dry core to Hill sphere | Keep `45%` ice on Ganymede |
| **Mars Ring catchers needed?** | **NO** (slugs arrive at gentle `8.2 km/s`, `2.7× v_esc²`) | **YES** (slugs arrive at `28.2 km/s`, `31.5× v_esc²`) | **NO** (zero rock slugs; single core impact) | No (but catastrophic steam trap) |
| **Propellant slugs -> Mars** | **`3.62 × 10²² kg`** (`44.4%` of dry core) | `3.06 × 10²² kg` (`37.5%` of dry core) | `0` (ice vented away from Mars) | `0` |
| **Remaining core -> Mars** | **`3.82 × 10²² kg`** (`R = 1,333 km`, Fe-rich) | `4.29 × 10²² kg` (`R = 1,385 km`, Fe-rich) | **`8.15 × 10²² kg`** (`R = 1,772 km`, full dry core) | `1.48 × 10²³ kg` (`R = 2,634 km`) |
| **Total dry mass delivered** | **`7.44 × 10²² kg`** (`91.2%` of dry Ganymede!) | `7.35 × 10²² kg` (`90.2%` of dry Ganymede) | `8.15 × 10²² kg` (`100%` of dry Ganymede) | `1.48 × 10²³ kg` (`45%` water) |
| **Core impact speed / retention** | `7.39 km/s` / **`95.8%`** (`Q_R/Q*_RD = 0.085`) | `7.37 km/s` / `95.3%` (`Q_R/Q*_RD = 0.094`) | `7.30 km/s` / `91.8%` (`Q_R/Q*_RD = 0.163`) | `7.22 km/s` / `87.9%` |
| **Launch energy / 500-yr power** | **`6.32 × 10³⁰ J`** / **`4.00 × 10²⁰ W`** (`2.3%` D₂) | `7.37 × 10³⁰ J` / `4.67 × 10²⁰ W` (`2.6%` D₂) | `1.10 × 10³¹ J` / `6.97 × 10²⁰ W` (`3.9%` D₂) | `1.17 × 10³¹ J` |
| **New Mars radius & gravity** | **`3,531 km`**, **`0.391 g`** (`1.12×` mass) | `3,529 km`, `0.391 g` (`1.11×` mass) | `3,544 km`, `0.391 g` (`1.13×` mass) | `3,853 km`, **`0.318 g`** *(worse!)* |
| **New Mars orbit (`a_Mars`)** | `1.605 AU` *(pushed outward `+0.08 AU`)* | **`1.511 AU`** *(net inward braking!)* | `1.614 AU` *(pushed outward `+0.09 AU`)* | `1.63+ AU` *(colder!)* |
| **Bare-magma `T⁴` freeze time** | **`~317 yr`** | `~321 yr` | `~334 yr` | Blocked by steam! |
| **Safe ocean wait (natural)** | `~1,805 yr` (`10 W/m²`) / `~6,267 yr` (`5 W/m²`) | `~1,808 yr` / `~6,271 yr` | `~1,822 yr` / `~6,285 yr` | **`1.37–3.37 MILLION yr!`** |

> [!TIP]
> **Why Plan 1 is the purest match for your concept:** It delivers **`91.2%`** of Ganymede's rocky+metallic mass to Mars (`49%` as the mass-accelerator slug stream + `51%` as the final core impact), requires **zero Mars Ring catchers** (because `8.2 km/s` Hohmann slugs carry only `2.7×` Mars's escape energy and accrete cleanly), and burns just **`2.3%`** of Ganymede's own deuterium!
> **If you want Mars moved inward instead of outward:** Pair Plan 1 with canon's Mercury retrograde rock stream (or use Plan 2's `q = 0.25 AU` braking slugs with a Mars Ring).

---

## 3. Step-by-Step Execution Plan (Plan 1 Baseline: `~500-Year` Spiral)

### Phase 0 — Ice Strip & Fusion Infrastructure (`Years 0–150`)
- **Deuterium & Power Buildout:** Land autonomous D–D fusion plants on Ganymede, processing meltwater to extract **`~5.4 × 10¹⁶ kg`** of deuterium (`2.3%` of Ganymede's `2.33 × 10¹⁸ kg` reserve) to sustain **`4.00 × 10²⁰ W`** (`1.04 × 10⁻⁶ L_Sun`).
- **Clear the `800 km` Ice Shell (`6.67 × 10²² kg` — `~49×` Earth's Oceans):**
  - **Self-Propelled Mars "Ocean Moon" (`0.47%` of ice):** Gather **`3.13 × 10²⁰ kg`** of stripped ice into a single Enceladus-sized icy sphere (`~866 km` diameter) equipped with its own D–D fusion steam-plasma drive (`v_e = 30 km/s`, burning just `~33%` of itself and **`3.5%`** of its own deuterium for `Δv = 12 km/s`). It flies itself from Jupiter and brakes cleanly into a high, cool **Mars parking orbit (`~60,000–80,000 km`)** as a foil-wrapped **`758 km`-diameter Ocean Moon (`2.10 × 10²⁰ kg`)**—requiring **zero catcher ring at Mars**!
  - **Outer Jovian Water Reserve (`99.5%` of ice):** Park the remaining `~6.64 × 10²² kg` (`~49×` Earth's oceans) as solid, foil-wrapped icy rings / depot moonlets near **Jupiter's outer Hill sphere (`20–30M km`) or Sun–Jupiter L4/L5 Trojans**, where escaping Jupiter later takes **`<1 km/s`**—a permanent grab-and-go water and fusion-fuel bank for Venus, habitats, or future starships.
  - **Result:** A bare, solid **`8.15 × 10²² kg`** silicate-and-iron world (`R = 1,772 km`, housing Ganymede's **`~1.2 × 10²² kg` metallic Fe–FeS core**).
- **Anchor the Equatorial Mass Accelerator:** Build a ring of superconducting coilgun tracks (`~40–60 km` acceleration barrels at `~750–1,000 g` for `27 km/s` peak muzzle speed) anchored directly into exposed silicate bedrock, plus orbital/exhaust waste-heat radiators.

### Phase 1 — The Self-Launching Spiral & Rock Stream (`Years 150–650`)
- **Firing Rule:** Fire solid silicate slugs (`~1 Mt` each, `~2,300 Mt/s` average flow over `500 yr`) **backward (clockwise)** only while Ganymede passes through Jupiter's Sun-relative **`φ = 12°–60°`** Mars window.
- **Muzzle Speed Ramp-Down:** Start at **`27.0 km/s`** at `1.07M km`; as Ganymede spirals outward past Callisto (`1.88M km`, timed cleanly to avoid or exploit Callisto flybys!) out to **`26.5M km` (`0.5 R_Hill`)**, Jupiter's gravity well shallows and required muzzle speed drops all the way down to **`7.8 km/s`**.
- **Simultaneous Mars Bombardment (`3.62 × 10²² kg`):**
  - Slugs transit Jupiter → Mars in `~3.1 yr` and strike dry Mars at **`8.2 km/s`** (`2.7×` escape energy — well inside the accretion regime, minimal ejecta loss).
  - Steady surface power on Mars is **`7.77 × 10¹⁹ W`**, holding Mars at a glowing **`1,737 K`** lava ocean (cool enough to avoid rock-vapor blowoff, and `100%` dry so `T⁴` radiation stays unobstructed).
  - **Earth Safety Bonus:** Because `q = 1.50 AU` stays completely outside Earth's `1.00 AU` orbit, **zero slugs ever cross Earth's orbit!**

### Phase 2 — Final Injection Kick & `3.09-Year` Hohmann Transit (`Years 650–653`)
- At `r = 26.5M km` (`v_orb = 2.18 km/s`), Ganymede's remaining **`4.53 × 10²² kg`** core executes a final **`3.09 km/s`** perijove/Hill-sphere departure burn (`v_e = 18 km/s`, expending **`7.14 × 10²¹ kg`** = `8.8%` of dry mass onto an outer-system escape trajectory).
- The remaining **`3.82 × 10²² kg`** iron-rich core (`R = 1,333 km`, larger than Pluto and now **`~31%` metallic iron by mass!**) exits Jupiter purely retrograde at `v_∞ = 4.27 km/s` and falls onto a **`3.09-year` Hohmann transfer** to Mars.

### Phase 3 — Precision Giant Impact & Dynamo Reignition (`Year 653`)
- **Roche Limit Crossing (`~8,600 km` center-to-center):** Crossing from the Roche limit to contact (`4,800 km`) takes only **~10 minutes** at `7.39 km/s`. Mars's tides crack and elongate Ganymede's core into a glowing iron-silicate barbell just before impact, without smearing it into a permanent ring.
- **Impact Kinematics:**
  - Impact speed: **`7.39 km/s`** (`v_∞ = 5.88 km/s` + mutual escape `4.47 km/s`).
  - Catastrophic disruption check (Leinhardt & Stewart 2012): **`Q_R / Q*_RD = 0.085`** (far below `0.25`) → **`~95.8%` of the mass accretes cleanly onto Mars**!
  - **Exact Spin Targeting (`θ = 2.07°` prograde, nearly head-on):**
    - A `30°` oblique hit would spin Mars up to a chaotic `5.8-hour` day; aiming just **`2.07°` prograde** preserves an exact **`24.0-hour` Earth-like day**!
  - **Core Merger & Magnetic Field:** A nearly head-on strike drives Ganymede's **`~1.2 × 10²² kg`** metallic Fe–FeS core straight through Mars's molten mantle into Mars's core, delivering `1.08 × 10³⁰ J` of thermal + compositional stirring to help **restart Mars's global magnetic dynamo**.

### Phase 4 — Dry Cool-Down, Active Quench & Ocean Filling (`Years 653–1,200+`)
- **Step 4A — Bare-Magma `T⁴` Freeze (`~317 years`, Years `653–970`):** Because Mars has **zero water** on its surface, exposed `1,500–2,800 K` magma radiates directly to space at `287+ kW/m²`, freezing the whole mantle in just `~317 years`.
- **Step 4B — Solid Crust Lid (Why Cooling Takes `~400–500 Yr`, NOT `6,000 Yr`!):**
  - *Passive natural cooling:* Solid basalt conducts poorly (`k ≈ 3 W/m·K`), so waiting untouched for a totally dead-calm `780 m` crust (`5 W/m²`) takes `~5,950 yr` (`~6,267 yr` total). Accepting a warm, Iceland-like `130–195 m` seafloor (`20–30 W/m²`, still **`6×–9×` below** Mars's `177 W/m²` steam runaway ceiling at `1.52 AU`) drops passive wait to just **`165–372 yr`** (`~480–680 yr` total).
  - *Active Dry "Churn & Terrace" (Super-AI Shortcut — `~50–100 yr`, total `~370–430 yr`!):* Once the mantle freezes solid, the **entire top `1 km` of `1,500 K` crust** holds only **`5.64 × 10²⁶ J`** (`~1,000×` less heat than the mantle — radiating away in `6 months` at `1,500 K`, or `4.9 yr` at dark-red solid `800 K`). Mechanically trenching, crushing, and turning over the top `1 km` of dry hot basalt by `100 m` across all of Mars takes only **`57 TW` over `100 yr`** (`1.8 × 10²³ J`, `~7,000×` less power than Ganymede's mass driver!), exposing hot gravel directly to vacuum radiation while simultaneously sculpting Mars's custom continents and ocean basins!
  - *Sunshaded Hydrothermal Quench (`~475 yr` for a full `1 km` crust):* Alternatively, deploy a temporary L1 sunshade (cutting `103 W/m²` sunlight to zero) and meter water onto a thin `~100 m` crust at `~240 W/m²` (safely below `280 W/m²`) so hydrothermal cracking flushes heat out like Earth's mid-ocean ridges.
- **Step 4C — The Filling & Atmosphere (`Years 1,100–1,250` or post-lid):**
  - Only *after* the crust is sealed, lower the `2.10 × 10²⁰ kg` orbital **Snowbank** (plus Venus CO₂ / nitrogen via the Lane) to establish a `~45%` ocean with continents, `0.391 g` gravity, and a `24.0-hour` day.

---

## 4. Honest Trade-Offs vs. Current Canon (*The Unmaking + The Ring*)

| Dimension | Ganymede Mass-Accelerator Crash (Plan 1) | Current Canon (*The Unmaking* + Mercury Rock + *The Ring*) |
| :--- | :--- | :--- |
| **Final Mars Gravity & Radius** | `0.391 g`, `3,531 km` (`1.12×` old Mars) | **`0.420 g`**, **`3,938 km`** (`1.49×` old Mars) |
| **Final Mars Orbit (`a_Mars`)** | `1.605 AU` *(colder unless Mercury/other moons brake Mars!)* | **`1.200 AU`** *(warm, Earth-like sunlight!)* |
| **Mars Ring Catchers Required?** | **None** (huge simplicity win!) | Required (`31.3×` Mars-area `1,500 K` radiators) |
| **Mars Magnetic Dynamo** | **Strong boost** (direct `1.2 × 10²² kg` Fe-core merger!) | Minimal core heating (cold tether lowering) |
| **Cool-Down Delay Before Oceans** | `~1,800–6,300 yr` passive (`~500 yr` with active dry quench) | **`0 yr`** (Mars stays cold; Filling begins immediately) |
| **Other Galilean Moons** | **Io, Europa, and Callisto stay intact!** | All four Galilean moons unmade |
| **Cinematic Spectacle** | A Pluto-sized iron-and-rock core crossing Mars's Roche limit! | The Ring catching `10 billion t/s` of rock over Mars |

---

## 5. Open Decisions (If You Want to Adopt or Combine This Plan)

1. **Standalone or Hybrid with Canon?**
   - **Standalone (Minimalist Mars):** Crash dry Ganymede (`0.391 g`, zero Mars Ring, saves Io/Europa/Callisto) and use orbital mirrors or Mercury's retrograde rock stream to handle Mars's `1.605 AU` orbit.
   - **Hybrid with Mercury Rock:** Pair **Plan 1** with **canon's Mercury retrograde rock stream** (`4.20 × 10²² kg` arriving head-on at Mars) — Mercury's rock pushes Mars *inward* to `~1.30–1.35 AU` while Ganymede's Fe-core merger restarts Mars's magnetic dynamo!
   - **"What If?" Bonus Episode / Video:** Keep canon intact and turn the Ganymede Mass-Accelerator Crash into a standalone cinematic episode (like *"Gravity Is Free"*).
2. **Passive vs. Active Crust Cooling:** Accept the `~1,800–6,300 yr` natural conductive wait, or deploy Steward active dry-crust heat-exchangers for `~500 yr`?
3. **Callisto Timing:** Use Callisto (`1.88M km`) for free gravity-assist kicks during the outward spiral (saving `~1–2 km/s` of `Δv`) or spiral cleanly past it?
