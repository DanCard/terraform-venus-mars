#!/usr/bin/env python3
"""Venus CO2 + Jupiter H2 -> water on Mars (and Venus). Plus the 'Anvil'
episode: what happens if the terraforming AI drops a moon on Mars.

Numbers for physics-opus.md section 12, the story bible and the video concept.
Run:  python3 water_worlds_opus.py
"""
import math

G, YEAR = 6.674e-11, 3.156e7
VENUS_CO2 = 4.6e20                 # kg
MARS_MASS, MARS_R = 6.42e23, 3.390e6
VENUS_R = 6.052e6
MARS_AREA = 4 * math.pi * MARS_R ** 2
VENUS_AREA = 4 * math.pi * VENUS_R ** 2
MARS_SUN_AVG = 1361 / 1.524 ** 2 / 4          # global-average sunlight, W/m^2
SHADE_POWER = 3.0e17                           # Venus L1 shade, from orbital_calcs
LANE_LAUNCH_J_PER_KG = 0.5 * 21.1e3 ** 2       # radial Venus->Mars shot
V_ESC_MARS = 5.03e3


def hr(t):
    print(f"\n=== {t} " + "=" * (70 - len(t)))


def bosch(co2):
    """CO2 + 2H2 -> C + 2H2O. Returns (h2, water, carbon)."""
    return co2 * 4 / 44, co2 * 36 / 44, co2 * 12 / 44


# --- 1. Splitting Venus' CO2 between the two worlds ------------------------
hr("1. Splitting Venus' CO2: seas for Venus vs. water world for Mars")
print(f"{'to Mars':>8} {'Mars water':>11} {'Mars depth':>11} {'Venus depth':>12} "
      f"{'H2 total':>9}")
for share in (0.0, 0.25, 0.5, 0.75, 1.0):
    h2m, wm, _ = bosch(VENUS_CO2 * share)
    h2v, wv, _ = bosch(VENUS_CO2 * (1 - share))
    print(f"{share*100:7.0f}% {wm:11.1e} {wm/1000/MARS_AREA:9.0f} m "
          f"{wv/1000/VENUS_AREA:10.0f} m {h2m+h2v:9.1e}")
print("(depths are global-equivalent layers; real seas pool in the lowlands)")
print("Mars' northern lowlands ocean (1/3 of surface, 1 km deep) = 330 m GEL")

# --- 2. Ship CO2, or ship oxygen? -------------------------------------------
hr("2. What to ship from Venus to Mars, per kg of water made on Mars")
split_j_per_kg_co2 = 394e3 / 0.044            # CO2 -> C + O2, 394 kJ/mol
print(f"Ship CO2 (Bosch on Mars, graphite left on Mars): {44/36:.2f} kg shipped")
print(f"Ship O2  (split CO2 on Venus, graphite stays):   {32/36:.2f} kg shipped")
print(f"  splitting costs {split_j_per_kg_co2:.1e} J/kg CO2 = "
      f"{split_j_per_kg_co2/LANE_LAUNCH_J_PER_KG*100:.0f}% of the launch energy "
      f"-> shipping O2 saves {(1-32/44)*100:.0f}% of the Lane's load")

# --- 3. The saga's plan: 50/50 ---------------------------------------------
hr("3. The saga's plan: half of Venus' CO2 goes to Mars")
co2_to_mars = VENUS_CO2 * 0.5
h2m, wm, cm = bosch(co2_to_mars)
for years in (3000, 5000):
    p = co2_to_mars * LANE_LAUNCH_J_PER_KG / (years * YEAR)
    print(f"Lane ships {co2_to_mars:.1e} kg CO2 in {years:,} yr: {p:.1e} W "
          f"= {p/SHADE_POWER:.1f}x the Venus shade's power; "
          f"{co2_to_mars/(years*YEAR)/1e6:.1f} kt/s")
print(f"Mars gets {wm:.1e} kg water ({wm/1000/MARS_AREA:.0f} m GEL), "
      f"graphite {cm:.1e} kg, needs {h2m:.1e} kg H2 from Jupiter")
print(f"Total Jupiter H2 for both worlds: {2*h2m:.1e} kg "
      f"(gravity-tugs-opus.md planned {2.1e19+2.6e18:.1e})")

# --- 4. Delivery heat: NO CATCHER, Mars radiates it away -------------------
hr("4. Direct impact, no Catcher: the bombardment is Mars' heater")
landed = co2_to_mars + 3.9e18           # dry ice + ~1 bar of nitrogen
V_GENTLE = 7.5e3                         # launch-season shots (see venus_mars_shots)
e_total = landed * 0.5 * V_GENTLE ** 2
ALBEDO = 0.3
RUNAWAY = 280.0                          # W/m^2 absorbed: wet-planet runaway limit (approx.)
EARTH_ABSORBED = 240.0


def sun_absorbed(a_au):
    return 1361 / a_au ** 2 / 4 * (1 - ALBEDO)


print(f"Mass landed {landed:.1e} kg at {V_GENTLE/1e3:.1f} km/s -> {e_total:.1e} J")
print(f"Sunlight absorbed: {sun_absorbed(1.524):.0f} W/m^2 at 1.524 AU, "
      f"{sun_absorbed(1.20):.0f} at 1.20 AU (Earth absorbs ~{EARTH_ABSORBED:.0f})")
print(f"{'years':>7} {'impact heat':>12} {'+sun now':>9} {'+sun at 1.2 AU':>15}  verdict")
for years in (3000, 5000, 10000, 15000):
    f = e_total / (years * YEAR) / MARS_AREA
    now, late = f + sun_absorbed(1.524), f + sun_absorbed(1.20)
    verdict = ("RUNAWAY: steam world" if now > RUNAWAY else
               "runaway by the end unless tapered" if late > RUNAWAY else "safe")
    print(f"{years:7,} {f:9.0f} W/m2 {now:9.0f} {late:15.0f}  {verdict}")
# Tapered plan: keep total absorbed ~= Earth's, fire less as Mars moves sunward
budget_early = EARTH_ABSORBED - sun_absorbed(1.524)
budget_late = EARTH_ABSORBED - sun_absorbed(1.20)
avg = (budget_early + budget_late) / 2
yrs = e_total / (avg * MARS_AREA) / YEAR
print(f"Tapered to hold Mars at Earth's {EARTH_ABSORBED:.0f} W/m^2: "
      f"{budget_early:.0f} -> {budget_late:.0f} W/m^2 of impact heat, "
      f"delivery takes ~{yrs:,.0f} years")
rate = landed / (yrs * YEAR)
print(f"  average {rate:.1e} kg/s; as 1,000-tonne dry-ice slugs: "
      f"{rate/1e6:.0f} per second, each a {0.5*1e6*V_GENTLE**2/4.184e12:.1f} kt airburst")
utopia = math.pi * (3300e3 / 2) ** 2
print(f"  aimed at one basin (Utopia, {utopia/MARS_AREA*100:.0f}% of Mars): "
      f"{avg*MARS_AREA/utopia:.0f} W/m^2 there - 'the Furnace'")

# --- 5. Bosch heat ------------------------------------------------------------
hr("5. Reaction heat on Mars")
q = co2_to_mars / 0.044 * 90e3
print(f"Bosch heat: {q:.1e} J; over 5,000 yr: {q/(5000*YEAR)/MARS_AREA:.1f} W/m^2 "
      f"= {q/(5000*YEAR)/MARS_AREA/MARS_SUN_AVG:.2f}x Mars sunlight")

# --- 6. The Anvil: dropping a moon on Mars -----------------------------------
hr("6. 'The Anvil': what dropping a moon on Mars actually does")
mars_ocean_water = wm
vaporize = mars_ocean_water * (4.2e3 * 80 + 2.26e6)   # warm + boil
chicxulub = 4e23
print(f"Energy to boil Mars' future ocean: {vaporize:.1e} J")
print(f"{'body':24s} {'mass':>8} {'impact':>7} {'energy':>9} {'x Chicx.':>9} "
      f"{'boils sea':>9} {'Mars dv':>9}")
CANDIDATES = [
    # name, mass, speed relative to Mars before falling in (m/s), bound to Mars?
    ("Phobos", 1.07e16, 0, True),
    ("Himalia (Jupiter)", 4.2e18, 8e3, False),
    ("Amalthea (Jupiter)", 2.1e18, 8e3, False),
    ("Europa (Jupiter)", 4.8e22, 8e3, False),
    ("Callisto (Jupiter)", 1.08e23, 8e3, False),
]
for name, m, vrel, bound in CANDIDATES:
    v_imp = math.hypot(vrel, V_ESC_MARS)
    e = 0.5 * m * v_imp ** 2
    dv = 0 if bound else m * vrel / (MARS_MASS + m)   # bound moons: no change
    print(f"{name:24s} {m:8.1e} {v_imp/1e3:5.1f}km/s {e:9.1e} {e/chicxulub:9.0e} "
          f"{'YES' if e > vaporize else 'no':>9} {dv:7.2f}m/s")
print("Target: 3,100 m/s to reach 1.2 AU.")
him = 4.2e18
print(f"Himalia = {him/rate/YEAR:.0f} years of Lane deliveries in one strike, and "
      f"{0.5*him*(math.hypot(8e3,V_ESC_MARS))**2/(avg*MARS_AREA)/YEAR:.0f} years of the heat budget")
