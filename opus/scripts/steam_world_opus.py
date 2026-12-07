#!/usr/bin/env python3
"""The Steam Pulse: deliver most of Mars' sea fast, let Mars become a steam
world, survive underground, then the Great Rain.

Run:  python3 steam_world_opus.py
"""
import math

YEAR = 3.156e7
MARS_R, G_MARS = 3.390e6, 3.71
AREA = 4 * math.pi * MARS_R ** 2
CO2_TO_MARS = 2.3e20
WATER = CO2_TO_MARS * 36 / 44            # Bosch: 1.9e20 kg
E_PER_KG = 0.5 * 7.5e3 ** 2              # gentle impact (see water_worlds_opus.py)
E_TOTAL = (CO2_TO_MARS + 3.9e18) * E_PER_KG
SUN_NOW = 1361 / 1.524 ** 2 / 4 * 0.7    # absorbed, W/m^2
RUNAWAY_LIMIT = 280.0                    # max outgoing IR of a steam atmosphere (approx.)
LATENT = 2.26e6                          # J/kg
KAPPA = 1.0e-6                           # rock thermal diffusivity, m^2/s
T_DEEP0 = 225.0                          # Mars subsurface temperature at ~1-2 km, K (approx.)


def hr(t):
    print(f"\n=== {t} " + "=" * (70 - len(t)))


# --- 1. The pulse -------------------------------------------------------------
hr("1. Steam Pulse: deliver a share of the sea fast, the rest slowly")
print(f"{'pulse share':>11} {'pulse yrs':>9} {'heat':>9} {'steam':>8} {'Great Rain':>10} "
      f"{'slow phase':>10} {'all done':>9}")
for share, pulse_years in ((0.5, 2000), (0.7, 3000), (0.7, 2000), (1.0, 4000)):
    flux = share * E_TOTAL / (pulse_years * YEAR) / AREA
    steam_bar = share * WATER * G_MARS / AREA / 1e5
    # cooling: radiate at the runaway limit minus sunlight, to remove latent heat
    rain_years = share * WATER * LATENT / ((RUNAWAY_LIMIT - SUN_NOW) * AREA) / YEAR
    slow_flux = 110.0                     # sustainable impact heat after the rain
    slow_years = (1 - share) * E_TOTAL / (slow_flux * AREA) / YEAR
    done = 400 + pulse_years + rain_years + slow_years
    print(f"{share*100:10.0f}% {pulse_years:9,} {flux:6.0f}W/m2 {steam_bar:6.0f}bar "
          f"{rain_years:8.0f} yr {slow_years:8,.0f} yr {done:8,.0f}")
print(f"(start year 400; runaway sets in above ~{RUNAWAY_LIMIT:.0f} W/m^2 absorbed; "
      f"sunlight gives {SUN_NOW:.0f})")

# --- 2. How hot is the surface? ---------------------------------------------
hr("2. Surface regimes")
print("  absorbed < ~240 W/m^2 : temperate")
print("  ~240-280 W/m^2       : 'moist greenhouse' - hot, humid, ocean stays liquid,")
print("                         roughly 320-370 K (50-100 C)")
print("  > ~280 W/m^2         : runaway - the sea is all steam; the surface heats")
print("                         until it glows in the near-infrared: several hundred")
print("                         to ~1,500 K, depending on how much steam (uncertain)")

# --- 3. Underground: how deep is safe? ---------------------------------------
hr("3. Underground temperature after the pulse (heat soaking down from the surface)")
print(f"{'surface':>8} {'years':>6} " + " ".join(f"{d:>7}m" for d in (100, 300, 500, 1000, 2000)))
for t_surf in (370, 700, 1500):
    for years in (2000, 3000):
        L = math.sqrt(KAPPA * years * YEAR)
        row = []
        for depth in (100, 300, 500, 1000, 2000):
            rise = (t_surf - 210) * math.erfc(depth / (2 * L))
            row.append(f"{T_DEEP0 + rise - 273:6.0f}C")
        print(f"{t_surf:6.0f} K {years:6,} " + " ".join(f"{r:>8}" for r in row))
print(f"Heat soaks ~{math.sqrt(KAPPA*3000*YEAR):.0f} m into rock in 3,000 years. "
      f"Start temperature at depth ~{T_DEEP0-273:.0f} C (Mars is cold inside).")

# --- 4. Living underground: power and waste heat ----------------------------
hr("4. The Deep: power and waste heat for a sealed underground city")
people = 1e6
watts_per_person = 2000.0                 # lean, recycling-heavy city
power = people * watts_per_person
years = 3000
heat = power * years * YEAR
ice_km3 = heat / (917e9 * (334e3 + 2100 * 50))   # melt ice + warm the meltwater 50 K
rock_km3 = heat / (2.9e12 * 800 * 60)            # warm rock by 60 K
print(f"1 million people at {watts_per_person:.0f} W each = {power/1e9:.0f} GW for "
      f"{years:,} yr = {heat:.1e} J of waste heat")
print(f"  absorbed by melting {ice_km3:.0f} km^3 of buried ice, or warming "
      f"{rock_km3:,.0f} km^3 of rock by 60 K")
print("  (the surface is hotter than the city: heat can't be dumped upward without")
print("   a heat pump fighting a 500-1,000 K gradient)")
d_in_water = 2 * 1.56e-4 * 2 / 18          # deuterium mass fraction of water (D/H 1.56e-4)
print(f"Fuel: the city's water is {d_in_water*1e6:.0f} ppm deuterium by mass; "
      f"{power*YEAR/3.45e14:.0f} kg of D per year runs it "
      f"(from {power*YEAR/3.45e14/d_in_water/1e6:.0f} kt of water)")

# --- 5. Floating above the steam? ------------------------------------------
hr("5. Aerostats in the steam sky")
for gas, mw in (("steam", 18), ("CO2", 44), ("breathable air", 29), ("hydrogen", 2)):
    print(f"  {gas:15s} molar mass {mw}")
print("  Breathable air (29) is HEAVIER than steam (18): a Venus-style 'air balloon'")
print("  city sinks. Floating needs hydrogen lift - which Mars is receiving by the")
print("  shipload.")

# --- 6. Can mixing the crust with the atmosphere help? ----------------------
hr("6. Crust as a heat sink and chemical sponge")
RHO_ROCK, CP_ROCK = 2900.0, 800.0
PULSE_E = 0.7 * E_TOTAL
PULSE_S = 3000 * YEAR
heat_flux_pulse = PULSE_E / PULSE_S / AREA
excess = heat_flux_pulse + SUN_NOW - RUNAWAY_LIMIT
need_J = excess * AREA * PULSE_S


def layer_km(joules, dT):
    return joules / (RHO_ROCK * CP_ROCK * dT * AREA) / 1e3


print(f"(a) Prevent the runaway during the pulse: crust must absorb {excess:.0f} W/m^2 "
      f"for 3,000 yr = {need_J:.1e} J")
for dT in (150, 300):
    print(f"    = stirring a {layer_km(need_J, dT):.0f} km layer of crust, warmed {dT} K")
latent = 0.7 * WATER * LATENT
print(f"(b) Shorten the Great Rain: latent heat of the steam = {latent:.1e} J")
for dT in (150, 250):
    print(f"    soaked by a {layer_km(latent, dT):.1f} km layer of cold crust warmed {dT} K")
for years in (30, 100):
    print(f"    to rain in {years} yr, pump heat into the crust at "
          f"{latent/(years*YEAR)/AREA:,.0f} W/m^2 averaged over Mars")
gentle_s = 3936 * YEAR
for km in (2, 5):
    bonus = km * 1e3 * RHO_ROCK * CP_ROCK * 250 * AREA / gentle_s / AREA
    print(f"(c) Gentle phase: a {km} km mixed layer (250 K) lets impact heat rise by "
          f"{bonus:.0f} W/m^2 (from 110)")
print("(d) Albedo: sunlight is only "
      f"{SUN_NOW:.0f} W/m^2 absorbed vs {heat_flux_pulse:.0f} from impacts -> "
      "dust/clouds barely matter during the pulse")
# Chemistry
hydrate_frac = (0.30, 0.99)                # Scheller et al. 2021, ancient Mars
print("(e) Water + crust -> clays and serpentine: ancient Mars lost "
      f"{hydrate_frac[0]*100:.0f}-{hydrate_frac[1]*100:.0f}% of its water this way "
      "(Scheller et al. 2021). Stir hot crust into the sea and it drinks the sea.")
print("    Serpentinization also releases hydrogen (a bonus for the Bosch reaction)")
print("    and heat (a cost). CO2 + rock -> carbonates removes CO2 but barely")
print("    changes the runaway limit, which is set by the steam itself.")

# --- 7. Heat pumps into Mars' interior ---------------------------------------
hr("7. Pumping heat toward the center of Mars")
MARS_MASS = 6.42e23
K_ROCK = 2.5                                  # W/m/K
print(f"Capacity: excess pulse heat {need_J:.1e} J warms ALL of Mars by only "
      f"{need_J/(MARS_MASS*1000):.1f} K -> storage is not the problem")
# Carnot cost of pumping uphill into the hot mantle
for t_src, t_sink, label in ((700, 1800, "430 C surface -> 1,500 C mantle"),
                             (373, 1800, "100 C surface -> 1,500 C mantle")):
    print(f"Carnot work per joule moved, {label}: {t_sink/t_src-1:.1f} J "
          f"(and that work becomes heat too)")
print("Cold crust (-48 C at depth) needs NO pump: heat flows into it downhill.")


def face_flux(dT, years):
    """Heat flux into rock from a hot fracture face held dT above the rock."""
    return K_ROCK * dT / math.sqrt(math.pi * KAPPA * years * YEAR)


power_pulse = need_J / PULSE_S
power_rain100 = latent / (100 * YEAR)
for label, P, dT, yrs in (("prevent the runaway (pulse)", power_pulse, 300, 3000),
                          ("100-year Great Rain", power_rain100, 250, 100),
                          ("one Deep city, 2 GW", 2e9, 60, 3000)):
    q = 2 * face_flux(dT, yrs)                # two faces per fracture
    area = P / q
    fluid = P / (4000 * dT)                   # kg/s of water-like coolant
    print(f"{label:30s}: {P:.1e} W -> {area:.1e} m^2 of fracture face "
          f"({area/AREA:.2g}x Mars' surface); coolant {fluid:.1e} kg/s "
          f"({fluid/2.1e8:.2g} Amazons)")
# Porous percolation: the crust's pores do the heat exchange for free
for perm in (1e-14, 1e-12, 1e-11):
    darcy = perm * 3.4e6 / (1.5e-5 * 5000)    # m/s: 34 bar push through 5 km
    q = darcy * 15.0 * LATENT                 # steam ~15 kg/m^3 carrying latent heat
    print(f"Steam soaking into porous crust (permeability {perm:.0e} m^2): "
          f"~{q:,.0f} W/m^2 of latent heat downward")

# --- 8. Delay moving Mars until the sea is finished -------------------------
hr("8. Hold Mars at 1.524 AU until the sea is done, then move it")
EARTH_ABS = 240.0
SUN_12 = 1361 / 1.20 ** 2 / 4 * 0.7
gentle_E = 0.3 * E_TOTAL
for label, budget in (("old plan (Mars moving, avg budget)", 110.0),
                      ("Mars held at 1.524 AU", EARTH_ABS - SUN_NOW)):
    yrs = gentle_E / (budget * AREA) / YEAR
    print(f"{label:36s}: impact budget {budget:.0f} W/m^2 -> gentle phase {yrs:,.0f} yr")
gentle_held = gentle_E / ((EARTH_ABS - SUN_NOW) * AREA) / YEAR
sea_done = 400 + 3000 + 368 + gentle_held
loop_yr = 2 * math.pi * math.sqrt(((1.524 + 5.204) / 2 * 1.496e11) ** 3 / 1.327e20) / YEAR
ceres_passes = 715
print(f"Sea finished ~year {sea_done:,.0f}")
for every in (1, 2):
    span = ceres_passes * loop_yr * every
    print(f"Ceres braking passes every {every} loop(s) ({loop_yr*every:.1f} yr): "
          f"{span:,.0f} yr -> Mars reaches 1.2 AU ~year {sea_done+span:,.0f}")

# --- 9. A radiator reaching above the atmosphere ------------------------------
hr("9. Radiators above the atmosphere (bypass the steam's ~280 W/m^2 ceiling)")
SIGMA = 5.67e-8
jobs = (("prevent the runaway (pulse)", (heat_flux_pulse + SUN_NOW - RUNAWAY_LIMIT) * AREA),
        ("offset Mars' move to 1.2 AU", (SUN_12 - SUN_NOW) * AREA),
        ("one Deep city", 2e9))
for label, P in jobs:
    print(f"{label} ({P:.1e} W):")
    for T in (300, 373, 600, 900):
        area = P / (2 * SIGMA * T ** 4)         # radiates from both faces
        side = math.sqrt(area) / 1e3
        print(f"   radiator at {T:4d} K: {area:.1e} m^2 "
              f"({area/AREA*100:.3g}% of Mars' surface; a square {side:,.0f} km on a side)")
# Steam scale height -> how high must the radiator be?
H = 8.314 * 500 / (0.018 * G_MARS)
print(f"Steam scale height at 500 K: {H/1e3:.0f} km -> 34 bar thins to "
      f"~1 mbar at ~{H*math.log(34/1e-3)/1e3:.0f} km altitude")
P = jobs[1][1]
for T_rad in (600,):
    work = P * (T_rad / 290 - 1)               # ideal heat pump from 290 K surface
    total = P + work
    area = total / (2 * SIGMA * T_rad ** 4)
    print(f"Heat-pumped to {T_rad} K (gentle-phase job): work {work:.1e} W, "
          f"radiate {total:.1e} W on {area:.1e} m^2")

# --- 10. What goes wrong if Mars gets too hot? --------------------------------
hr("10. Risks of a too-hot Mars")
G_CONST = 6.674e-11
MARS_MASS_ = 6.42e23
# (a) Water lost to space: energy-limited hydrogen escape driven by solar EUV
F_EUV_1AU = 4.6e-3                       # W/m^2, solar extreme-UV at 1 AU (approx.)
for a_au in (1.524, 1.20):
    f = F_EUV_1AU / a_au ** 2
    for eff in (0.15, 0.5):
        mdot_h = eff * math.pi * MARS_R ** 3 * f / (G_CONST * MARS_MASS_)
        water_lost = mdot_h * 9 * 3000 * YEAR     # each kg of H takes 8 kg O off the books
        print(f"(a) EUV-driven H escape at {a_au} AU, efficiency {eff}: {mdot_h:,.0f} kg/s "
              f"-> {water_lost:.1e} kg of water in 3,000 yr = "
              f"{water_lost/WATER*100:.4f}% of the sea")
# (b) Can Mars get stuck hot like Venus?
for name, a_au in (("Mars now", 1.524), ("Mars at 1.2 AU", 1.20), ("Earth", 1.0),
                   ("Venus", 0.723)):
    sun = 1361 / a_au ** 2 / 4 * 0.7
    print(f"(b) {name:15s}: sunlight absorbed {sun:4.0f} W/m^2 vs steam ceiling "
          f"{RUNAWAY_LIMIT:.0f} -> {'recovers when the bombardment stops' if sun < RUNAWAY_LIMIT else 'STUCK in runaway'}")
# (c) How deep does the heat front reach if the Steam runs long?
for years in (3000, 10000, 30000):
    print(f"(c) Steam lasting {years:6,} yr: heat front ~{2*math.sqrt(KAPPA*years*YEAR):,.0f} m deep")

# --- 11. Speed first: one big pulse, no gentle phase -------------------------
hr("11. Speed first: the whole sea in one pulse")
SHADE_W = 3.0e17
MUZZLE = 15e3                                  # mixed shots, fired year-round
H2_MARS = CO2_TO_MARS * 4 / 44
print(f"{'pulse':>6} {'impact':>8} {'over cap':>9} {'Lane':>9} {'Lane power':>11} "
      f"{'H2 from Jupiter':>15} {'rain (no/full Quench)':>22} {'sea done':>9}")
for yrs in (1000, 1500, 2000, 3000):
    flux = E_TOTAL / (yrs * YEAR) / AREA
    over = flux + SUN_NOW - RUNAWAY_LIMIT
    rate = (CO2_TO_MARS + 3.9e18) / (yrs * YEAR)
    power = 0.5 * MUZZLE ** 2 * rate
    h2 = H2_MARS / (yrs * YEAR)
    rain = WATER * LATENT / ((RUNAWAY_LIMIT - SUN_NOW) * AREA) / YEAR
    rain_q = WATER * LATENT / ((RUNAWAY_LIMIT - SUN_NOW + 1500) * AREA) / YEAR
    done_slow, done_fast = 400 + yrs + rain, 400 + yrs + rain_q
    print(f"{yrs:5,}y {flux:6,.0f}W {over:7,.0f}W {rate/1e9:6.1f}Mt/s "
          f"{power/SHADE_W:7.1f}xshade {h2/1e6:10.0f} kt/s "
          f"{rain:9.0f} / {rain_q:3.0f} yr {done_fast:5,.0f}-{done_slow:,.0f}")
print("(full Quench = crust permeable enough to soak ~1,500 W/m^2)")
# Sea loss compensation: ship more of Venus' CO2
print("If the crust swallows a share L of the sea, keep a 1.3 km sea by sending more CO2:")
for L in (0.1, 0.25, 0.4):
    co2 = CO2_TO_MARS / (1 - L)
    share = co2 / 4.6e20
    venus_left = (4.6e20 - co2) * 36 / 44 / 1000 / (4 * math.pi * 6.052e6 ** 2)
    print(f"   L={L*100:3.0f}%: send {share*100:.0f}% of Venus' CO2; Venus' seas shrink to "
          f"{venus_left:.0f} m global-equivalent (from 409 m)")
loop = 2 * math.pi * math.sqrt(((1.524 + 5.204) / 2 * 1.496e11) ** 3 / 1.327e20) / YEAR
print(f"Mars move: Ceres braking from ~year 2,000 -> 1.2 AU ~year {2000 + 715*loop:,.0f} "
      f"(every loop)")
