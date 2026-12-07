#!/usr/bin/env python3
"""Gravity tugs as hydrogen freighters: Jupiter -> Venus and Mars.

Numbers for gravity-tugs-opus.md. Tug flyby counts come from
orbital_calcs_opus.py (section 7). Run:  python3 hydrogen_haul_opus.py
"""
import math

G, AU, YEAR = 6.674e-11, 1.496e11, 3.156e7
MU_SUN = 1.327e20
MU_JUP, R_JUP, A_JUP = 1.267e17, 7.149e7, 5.204
R_CALLISTO_ORBIT = 1.883e9

# Tug fleet (from orbital_calcs_opus.py, 10,000-year schedule)
FLEET = {
    "Venus": dict(tug="the Herd (Vesta, Pallas, Hygiea)", passes=3837, a=0.723,
                  v_esc=10.36e3),
    "Mars": dict(tug="Ceres", passes=715, a=1.524, v_esc=5.03e3),
    "Mercury": dict(tug="Quaoar", passes=1696, a=0.387, v_esc=4.25e3),
}


def hr(t):
    print(f"\n=== {t} " + "=" * (70 - len(t)))


def v_circ_sun(a_au):
    return math.sqrt(MU_SUN / (a_au * AU))


def loop_speeds(a_planet):
    """Tug loop tangent to Jupiter's and the planet's orbits.
    Returns (v_inf at Jupiter, v_inf at planet)."""
    a = (a_planet + A_JUP) / 2 * AU
    v_ap = math.sqrt(MU_SUN * (2 / (A_JUP * AU) - 1 / a))
    v_pe = math.sqrt(MU_SUN * (2 / (a_planet * AU) - 1 / a))
    return v_circ_sun(A_JUP) - v_ap, v_pe - v_circ_sun(a_planet)


# --- 1. The Jupiter pass ------------------------------------------------------
hr("1. Tug's swing past Jupiter (perijove at Callisto's orbit, 26 R_J)")
for planet, f in FLEET.items():
    vinf_j, vinf_p = loop_speeds(f["a"])
    r = R_CALLISTO_ORBIT
    turn = 2 * math.degrees(math.asin(1 / (1 + r * vinf_j ** 2 / MU_JUP)))
    v_perijove = math.sqrt(vinf_j ** 2 + 2 * MU_JUP / r)
    f["vinf_p"] = vinf_p
    print(f"{f['tug']:34s} arrives at Jupiter {vinf_j/1e3:4.1f} km/s, "
          f"turned {turn:4.0f} deg, moving {v_perijove/1e3:4.1f} km/s at perijove")
print(f"Callisto's orbital speed: {math.sqrt(MU_JUP/R_CALLISTO_ORBIT)/1e3:.1f} km/s")
print("Rocky-body Roche limit at Jupiter ~2-2.5 R_J; tugs never come close.")

# --- 2. How much hydrogen ----------------------------------------------------
hr("2. Hydrogen needed")
# Venus: Bosch reaction CO2 + 2 H2 -> C + 2 H2O   (44 g CO2 + 4 g H2 -> 36 g H2O + 12 g C)
venus_co2 = 4.6e20
for frac in (1.0, 0.5, 0.25):
    co2 = venus_co2 * frac
    h2 = co2 * 4 / 44
    water = co2 * 36 / 44
    carbon = co2 * 12 / 44
    layer = water / 1000 / (4 * math.pi * 6.052e6 ** 2)
    print(f"Venus, convert {frac*100:3.0f}% of CO2: H2 {h2:.1e} kg -> water {water:.1e} kg "
          f"({layer:.0f} m global layer) + graphite {carbon:.1e} kg")
VENUS_H2 = venus_co2 * 0.5 * 4 / 44           # the saga's plan: half the CO2
# Mars: H2 + FeO -> Fe + H2O   (2 g H2 + 72 g FeO -> 18 g H2O + 56 g Fe)
mars_area = 4 * math.pi * 3.390e6 ** 2
mars_ocean = mars_area * 0.33 * 1000 * 1000
mars_from_h2 = 0.5 * mars_ocean               # other half: Mars ice + Saturn rings
MARS_H2 = mars_from_h2 * 2 / 18
feo = mars_from_h2 * 72 / 18
iron = mars_from_h2 * 56 / 18
regolith = feo / 0.18                          # Martian crust ~18% FeO
print(f"Mars ocean (1/3 cover, 1 km): {mars_ocean:.1e} kg; half from hydrogen: "
      f"{mars_from_h2:.1e} kg")
print(f"  H2 {MARS_H2:.1e} kg reduces {feo:.1e} kg FeO "
      f"(in {regolith:.1e} kg crust = {regolith/2900/mars_area:.0f} m global layer) "
      f"-> {iron:.1e} kg iron metal")
print(f"Shipping H2 instead of ice: ship {2/18*100:.0f}% of the water mass")

# --- 3. Cargo per tug pass ---------------------------------------------------
hr("3. Cargo per pass")
RHO_SLUSH_H2 = 86.0
for planet, h2 in (("Venus", VENUS_H2), ("Mars", MARS_H2)):
    f = FLEET[planet]
    per = h2 / f["passes"]
    vol = per / RHO_SLUSH_H2
    r = (3 * vol / (4 * math.pi)) ** (1 / 3)
    entry = math.hypot(f["vinf_p"], f["v_esc"])
    print(f"{planet:5s}: {f['passes']:,} passes of {f['tug']}: "
          f"{per:.1e} kg H2 per pass (slush ball {r/1e3:.0f} km radius); "
          f"pods enter at {entry/1e3:.1f} km/s")

# --- 4. Mining Jupiter -------------------------------------------------------
hr("4. Mining Jupiter")
total = VENUS_H2 + MARS_H2
for years in (1e4, 8e3):
    rate = total / (years * YEAR)
    lift = 0.5 * (2 * MU_JUP / R_JUP)          # cloud tops -> escape, J/kg
    p_lift = rate * lift
    d_frac = 2 * 2.6e-5                        # D/H = 2.6e-5 by number -> by mass
    p_fusion = rate * d_frac * 3.45e14         # fully burned D-D, J/kg of D
    print(f"Deliver over {years:,.0f} yr: {rate:.1e} kg/s from Jupiter")
    print(f"  power to lift it out of Jupiter's well: {p_lift:.1e} W "
          f"({lift:.1e} J/kg)")
    print(f"  fusion power in its own deuterium:      {p_fusion:.1e} W "
          f"= {p_fusion/p_lift:.1f}x the lift")
print(f"Jupiter's mass is 1.9e27 kg; the haul takes {total/1.9e27:.0e} of it")

# --- 5. Heat of reaction ----------------------------------------------------
hr("5. Heat")
mol_co2 = venus_co2 * 0.5 / 0.044
q = mol_co2 * 90e3        # Bosch ~ -90 kJ/mol (to water vapour)
print(f"Bosch heat on Venus: {q:.1e} J; over 8,000 yr = {q/(8e3*YEAR):.1e} W "
      f"(Venus absorbs ~1.2e17 W of unshaded sunlight)")
