#!/usr/bin/env python3
"""Back-of-envelope physics for the Venus/Mars/Mercury terraforming saga.

Every number quoted in physics-opus.md comes from this script, so the story stays
internally consistent. Run:  python3 orbital_calcs_opus.py
"""
import math

# --- constants -------------------------------------------------------------
G = 6.674e-11
MU_SUN = 1.327e20          # G * M_sun  [m^3/s^2]
AU = 1.496e11              # [m]
L_SUN = 3.828e26           # solar luminosity [W]
YEAR = 3.156e7             # [s]
HUMANITY_POWER_2026 = 2.0e13  # ~20 TW total primary energy use

BODIES = {
    #           mass [kg]  radius [m]  a [AU]
    "Mercury": (3.30e23, 2.440e6, 0.387),
    "Venus":   (4.87e24, 6.052e6, 0.723),
    "Earth":   (5.97e24, 6.371e6, 1.000),
    "Mars":    (6.42e23, 3.390e6, 1.524),
    "Ceres":   (9.38e20, 4.73e5,  2.77),
}


def v_circ(a_au):
    return math.sqrt(MU_SUN / (a_au * AU))


def orbit_energy_change(mass, a1, a2):
    """Joules needed to move a body between circular orbits a1 -> a2 (AU)."""
    return MU_SUN * mass / (2 * AU) * (1 / a1 - 1 / a2)


def spiral_dv(a1, a2):
    """Delta-v for a slow (low-thrust) spiral between circular orbits."""
    return abs(v_circ(a1) - v_circ(a2))


def mass_fraction_ejected(dv, v_exhaust):
    """Rocket equation: fraction of the body thrown away to gain dv."""
    return 1 - math.exp(-dv / v_exhaust)


def flux_vs_earth(a_au):
    return 1 / a_au ** 2


def surface_gravity(mass, radius):
    return G * mass / radius ** 2


def years_at_power(joules, watts):
    return joules / watts / YEAR


def hr(title):
    print(f"\n=== {title} " + "=" * (70 - len(title)))


# --- 1. Moving planets -----------------------------------------------------
MOVES = [
    ("Mars inward", "Mars", 1.524, 1.20),
    ("Venus outward", "Venus", 0.723, 0.85),
    ("Mercury outward to Venus", "Mercury", 0.387, 0.723),
]

hr("1. Planet moves: energy, delta-v, sunlight")
for label, name, a1, a2 in MOVES:
    m = BODIES[name][0]
    E = orbit_energy_change(m, a1, a2)
    dv = spiral_dv(a1, a2)
    print(f"{label:28s} {a1:.3f} -> {a2:.3f} AU")
    print(f"   sunlight: {flux_vs_earth(a1):.2f}x -> {flux_vs_earth(a2):.2f}x Earth")
    print(f"   orbital energy change : {abs(E):.2e} J "
          f"(= {abs(E)/L_SUN/86400:.1f} days of the Sun's ENTIRE output)")
    print(f"   at 2026 human power   : {years_at_power(abs(E), HUMANITY_POWER_2026):.1e} years")
    print(f"   power to do it in 10,000 yr: {abs(E)/(1e4*YEAR):.1e} W "
          f"({abs(E)/(1e4*YEAR)/L_SUN:.1e} of the Sun's output)")
    print(f"   spiral delta-v        : {dv/1e3:.1f} km/s")
    for ve in (10e3, 50e3, 200e3):
        f = mass_fraction_ejected(dv, ve)
        print(f"     ejecting at {ve/1e3:4.0f} km/s -> throw away {f*100:5.1f}% "
              f"of {name} ({f*m:.1e} kg)")

# --- 2. The 'throw Venus at Mars' trick -------------------------------------
hr("2. Radial launch from Venus that reaches Mars' orbit")
mu = MU_SUN
rV, rM = 0.723 * AU, 1.524 * AU
vt = v_circ(0.723)                    # payload keeps Venus' tangential speed
h = rV * vt
vt_at_mars = h / rM
# energy conservation: (vt^2 + vr^2)/2 - mu/rV = vt_at_mars^2/2 - mu/rM
vr = math.sqrt(vt_at_mars ** 2 - 2 * mu / rM + 2 * mu / rV - vt ** 2)
v_esc_venus = math.sqrt(2 * G * BODIES["Venus"][0] / BODIES["Venus"][1])
v_launch = math.sqrt(vr ** 2 + v_esc_venus ** 2)
rel_at_mars = v_circ(1.524) - vt_at_mars
print(f"radial speed needed after leaving Venus: {vr/1e3:.1f} km/s")
print(f"muzzle speed incl. Venus escape       : {v_launch/1e3:.1f} km/s")
print(f"payload arrives {rel_at_mars/1e3:.1f} km/s SLOWER than Mars along the orbit")
print("  -> each catch acts as a brake on Mars, pulling it sunward (warmer)")
print("  -> Venus recoils sideways (radially), so its orbit doesn't shrink")
# how much catch mass to slow Mars by the spiral dv?
dv_mars = spiral_dv(1.524, 1.20)
ratio = math.exp(dv_mars / rel_at_mars)
print(f"catch mass to move Mars to 1.20 AU by braking alone: "
      f"{(ratio-1)*100:.0f}% of Mars' mass ({(ratio-1)*BODIES['Mars'][0]:.1e} kg)")
print(f"  (Mercury is {BODIES['Mercury'][0]/BODIES['Mars'][0]*100:.0f}% of Mars' mass)")

# --- 3. Venus' atmosphere as a resource -------------------------------------
hr("3. Venus' atmosphere")
venus_atm = 4.8e20
n2 = 0.035 * venus_atm
mars_area = 4 * math.pi * BODIES["Mars"][1] ** 2
gM = surface_gravity(*BODIES["Mars"][:2])
mars_1bar = 1e5 * mars_area / gM
print(f"Venus atmosphere total: {venus_atm:.1e} kg; nitrogen: {n2:.1e} kg")
print(f"Mass for 1 bar on Mars: {mars_1bar:.1e} kg")
print(f"Venus' nitrogen alone could give Mars {n2/mars_1bar:.1f} bar")
print(f"ALL of Venus' air dumped on Mars: {venus_atm*gM/mars_area/1e5:.0f} bar (a disaster)")
e_per_kg = 0.5 * v_launch ** 2
shade_area = math.pi * BODIES["Venus"][1] ** 2
shade_power = shade_area * 1361 * flux_vs_earth(0.723)
print(f"Sunshade the size of Venus' disk intercepts {shade_power:.1e} W")
print(f"Export Venus' nitrogen to Mars on shade power (100% eff.): "
      f"{years_at_power(n2*e_per_kg, shade_power):.0f} years")
print(f"Export ALL of Venus' air on shade power: "
      f"{years_at_power(venus_atm*e_per_kg, shade_power):.0f} years")
dv_from_air = venus_atm * 20e3 / BODIES["Venus"][0]
print(f"Using all that air as reaction mass at 20 km/s moves Venus by only "
      f"{dv_from_air:.1f} m/s (need ~{spiral_dv(0.723,0.85)/1e3:.1f} km/s)")

# --- 4. Water for oceans ----------------------------------------------------
hr("4. Oceans for Mars")
ocean = mars_area * 0.33 * 1000 * 1000   # 1/3 coverage, 1 km mean depth
print(f"Ocean over 1/3 of Mars, 1 km deep: {ocean:.1e} kg of water")
print(f"Saturn's rings (~1.5e19 kg ice) supply {1.5e19/ocean*100:.0f}% of that")
print(f"A 100 km icy body (~5e17 kg) supplies {5e17/ocean*100:.1f}%")

# --- 5. Adding mass to Mars -------------------------------------------------
hr("5. Heavier Mars")
mM, rMars = BODIES["Mars"][:2]
for add_name, add in [("+ Ceres", BODIES["Ceres"][0]),
                      ("+ Mercury's mass", BODIES["Mercury"][0]),
                      ("+ 10% of Venus", 0.1 * BODIES["Venus"][0])]:
    m2 = mM + add
    # assume same mean density -> radius scales as mass^(1/3)
    r2 = rMars * (m2 / mM) ** (1 / 3)
    print(f"{add_name:18s}: gravity {surface_gravity(mM, rMars)/9.81:.2f} g -> "
          f"{surface_gravity(m2, r2)/9.81:.2f} g")
impact_e = G * BODIES["Mercury"][0] * mM / (rMars + BODIES["Mercury"][1])
print(f"Energy if Mercury simply hit Mars: {impact_e:.1e} J -> melts the planet")

# --- 6. Mercury as a giant-impact spin-up for Venus -------------------------
hr("6. Venus' day")
mV, rVen = BODIES["Venus"][:2]
I = 0.33 * mV * rVen ** 2
L_24h = I * 2 * math.pi / 86400
L_graze = BODIES["Mercury"][0] * 11e3 * rVen
print(f"Angular momentum for a 24 h Venus day: {L_24h:.1e} kg m^2/s")
print(f"Grazing Mercury impact at 11 km/s carries {L_graze:.1e} "
      f"({L_graze/L_24h:.0f}x enough) - but resurfaces Venus in magma")

# --- 7. Gravity-assist tugboats (Korycansky, Laughlin & Adams 2001) ---------
# A tug on a loop between Jupiter and the target arrives with excess speed
# v_inf. Passing at periapsis r_p, its velocity is bent by
#     dv = 2 v_inf / (1 + r_p v_inf^2 / mu_planet)
# (max = v_esc/sqrt2 at the surface, when v_inf = v_esc/sqrt2). The planet
# receives the opposite momentum m_tug * dv.
hr("7. Gravity tugs instead of rockets")
M_JUP, A_JUP = 1.898e27, 5.204
TUGS = [("Vesta-class", 2.6e20), ("Ceres", BODIES["Ceres"][0]),
        ("Quaoar (KBO)", 1.2e21)]


def loop_vinf(a_planet, a_far=A_JUP):
    """Arrival speed relative to the planet for a loop tangent to its orbit."""
    a = (a_planet + a_far) / 2
    v_peri = math.sqrt(MU_SUN * (2 / (a_planet * AU) - 1 / (a * AU)))
    return v_peri - v_circ(a_planet)


def flyby_dv(name, v_inf, rp_factor=1.1):
    m, r = BODIES[name][:2]
    mu_p = G * m
    rp = rp_factor * r
    return 2 * v_inf / (1 + rp * v_inf ** 2 / mu_p)


TUG_JOBS = [("Mars -> 1.20 AU", "Mars", 1.524, 1.20),
            ("Venus -> 0.85 AU", "Venus", 0.723, 0.85),
            ("Mercury -> 0.723 AU", "Mercury", 0.387, 0.723)]
TUG_DV = {}
for job, name, a1, a2 in TUG_JOBS:
    m = BODIES[name][0]
    vinf = loop_vinf(a1)
    dv = flyby_dv(name, vinf)
    TUG_DV[name] = dv
    p_needed = m * spiral_dv(a1, a2)
    print(f"{job}: Jupiter-loop tug arrives at {vinf/1e3:.1f} km/s, "
          f"bent {dv/1e3:.2f} km/s per pass (1.1 planet radii)")
    for tug, mt in TUGS:
        passes = p_needed / (mt * dv)
        print(f"   {tug:14s}: {passes:7,.0f} flybys = one every "
              f"{1e4/passes:6.2f} yr over 10,000 yr")

# Jupiter pays: slowing Mars gives Jupiter energy (Jupiter moves out);
# speeding Venus and Mercury takes energy from it (Jupiter moves in).
E_jup = MU_SUN * M_JUP / (2 * A_JUP * AU)
net = (orbit_energy_change(BODIES["Venus"][0], 0.723, 0.85)
       + orbit_energy_change(BODIES["Mercury"][0], 0.387, 0.723)
       + orbit_energy_change(BODIES["Mars"][0], 1.524, 1.20))
print(f"Jupiter supplies {net:.1e} J net (all three moves) = "
      f"{net/E_jup*100:.2f}% of its orbital energy -> moves inward "
      f"{A_JUP*net/E_jup:.3f} AU")

# --- 7b. Mercury: railguns + tugs together -----------------------------------
hr("7b. Mercury hybrid: railguns (retrograde, into the Sun) + tugs")
mM0 = BODIES["Mercury"][0]
DV_MERC = spiral_dv(0.387, 0.723)
v_merc = v_circ(0.387)
# Where does retrograde railgun mass go? (heliocentric speed v_merc - u)
r_sun = 6.96e8
v_graze = v_merc * math.sqrt(2 * r_sun / (0.387 * AU + r_sun))
print(f"Mercury orbits at {v_merc/1e3:.1f} km/s. Mass fired backward at "
      f"{(v_merc-v_graze)/1e3:.0f}-{(v_merc+v_graze)/1e3:.0f} km/s falls INTO THE SUN; "
      f"above {(v_merc+math.sqrt(2)*v_merc)/1e3:.0f} km/s it leaves the solar system")
VE = 50e3                                  # Forge railgun exhaust speed
dv_tug_pass = TUG_DV["Mercury"]
print(f"{'railgun share':>13} {'Mercury lost':>12} {'tug momentum':>13} "
      f"{'Quaoar passes':>13} {'every':>7}")
for share in (1.0, 0.75, 0.5, 0.25, 0.0):
    dv_rail = share * DV_MERC
    lost = 1 - math.exp(-dv_rail / VE)
    m_after = mM0 * (1 - lost)
    p_tug = m_after * (DV_MERC - dv_rail)    # tugs work on the lighter Mercury
    passes = p_tug / (1.2e21 * dv_tug_pass)
    every = f"{1e4/passes:5.1f} yr" if passes else "   --"
    print(f"{share*100:12.0f}% {lost*100:11.1f}% {p_tug:13.1e} "
          f"{passes:13,.0f} {every:>7}")

# --- 8. Orbital spacing sanity check ---------------------------------------
hr("8. Spacing from Earth (mutual Hill radii, >~10 is comfortable)")
for name, a in [("Venus", 0.85), ("Mars", 1.20)]:
    m = BODIES[name][0]
    mutual = ((m + BODIES["Earth"][0]) / (3 * 1.989e30)) ** (1 / 3) * (a + 1) / 2
    print(f"{name} at {a} AU: {abs(a-1)/mutual:.0f} mutual Hill radii from Earth")
