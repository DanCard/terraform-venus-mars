#!/usr/bin/env python3
"""Crashing Jupiter's big moons into Mars: size, gravity, water, energy, cooling.

Run:  python3 big_mars_opus.py
Order-of-magnitude estimates; see notes printed at the end.
"""
import math

G, YEAR, SIGMA = 6.674e-11, 3.156e7, 5.67e-8
MU_J = 1.267e17
L_SUN = 3.828e26
M_MARS, RHO_MARS = 6.42e23, 3933.0
# name: mass, bulk density, ice fraction, orbit radius around Jupiter (m)
MOONS = {
    "Io":       (8.93e22, 3528, 0.00, 4.217e8),
    "Europa":   (4.80e22, 3013, 0.08, 6.709e8),
    "Ganymede": (1.48e23, 1936, 0.45, 1.070e9),
    "Callisto": (1.08e23, 1834, 0.45, 1.883e9),
}
VINF_JUP = 4.3e3     # leave Jupiter on a loop that reaches Mars (from hydrogen_haul_opus)
VINF_MARS = 5.9e3    # arrival speed relative to Mars on that loop


def hr(t):
    print(f"\n=== {t} " + "=" * (70 - len(t)))


hr("1. Escaping Jupiter (energy to send each moon toward Mars)")
e_escape = 0.0
for name, (m, rho, ice, r) in MOONS.items():
    v_orb = math.sqrt(MU_J / r)
    v_need = math.sqrt(VINF_JUP ** 2 + 2 * MU_J / r)
    e = 0.5 * m * (v_need ** 2 - v_orb ** 2)
    e_escape += e
    print(f"{name:9s}: dv {(v_need - v_orb)/1e3:4.1f} km/s, energy {e:.1e} J")
print(f"Total: {e_escape:.1e} J = {e_escape/L_SUN/86400:.1f} days of the Sun's entire output")

hr("2. The new Mars")
M, V, water = M_MARS, M_MARS / RHO_MARS, 0.0
e_impact = 0.0
for name, (m, rho, ice, r) in MOONS.items():
    R_now = (3 * V / (4 * math.pi)) ** (1 / 3)
    v_esc = math.sqrt(2 * G * M / R_now)
    v_imp = math.hypot(VINF_MARS, v_esc)
    e_impact += 0.5 * m * v_imp ** 2
    M += m
    V += m / rho
    water += m * ice
R = (3 * V / (4 * math.pi)) ** (1 / 3)
area = 4 * math.pi * R ** 2
g = G * M / R ** 2
print(f"Mass x{M/M_MARS:.2f}, radius {R/1e3:,.0f} km (was 3,390; Earth 6,371), "
      f"surface gravity {g/9.81:.2f} g")
print(f"Water from the icy moons: {water:.1e} kg = {water/1000/area/1e3:.0f} km deep "
      f"over the whole planet (Olympus Mons is ~22 km tall)")
p_bottom = 1000 * g * water / 1000 / area
print(f"Pressure at the sea floor ~{p_bottom/1e9:.1f} GPa -> high-pressure ice "
      f"(ice VI/VII) floors the ocean below ~{0.6e9/(1000*g)/1e3:.0f} km depth")
print(f"Impact energy delivered: {e_impact:.1e} J "
      f"(melting all of Mars takes ~{M_MARS*(1e3*1500+4e5):.1e} J)")

hr("3. Cooling: how long before an ocean can exist?")
sun_abs = 1361 / 1.524 ** 2 / 4 * 0.7
net = 280.0 - sun_abs                       # steam ceiling minus sunlight
latent_sea = water * 2.26e6
mantle = 0.75 * M                           # rock above the core
magma = mantle * (4e5 + 1000 * 1000)        # freeze + cool ~1000 K near the surface
for label, e in (("rain out the ocean (latent heat only)", latent_sea),
                 ("freeze a whole-mantle magma ocean", magma),
                 ("radiate ALL the impact heat", e_impact)):
    print(f"{label:40s}: {e:.1e} J / {net:.0f} W/m^2 -> "
          f"{e/(net*area)/YEAR:,.0f} years")
print("Literature: magma oceans under thick steam atmospheres take ~0.1-few Myr to")
print("solidify (e.g. Elkins-Tanton 2008; Hamano et al. 2013) - same order as above.")

hr("4. 'Merging' instead of crashing")
# Minimum energy: the moons arrive with zero approach speed and just settle in.
M2, V2, e_min = M_MARS, M_MARS / RHO_MARS, 0.0
for name, (m, rho, ice, r) in MOONS.items():
    R_now = (3 * V2 / (4 * math.pi)) ** (1 / 3)
    e_min += G * M2 * m / R_now
    M2 += m
    V2 += m / rho
print(f"Crash (arrive at {VINF_MARS/1e3:.1f} km/s):      {e_impact:.1e} J")
print(f"Gentlest possible merger:        {e_min:.1e} J  "
      f"({e_min/e_impact*100:.0f}% of the crash; still {e_min/(M_MARS*1.9e6):.0f}x "
      "the energy to melt Mars)")
print("  -> the falling-in energy (gravitational binding) can't be avoided, only moved.")

print("\n(a) Natural merger: moon spirals in by tides, breaks into a ring, rains down.")
for budget in (50, 100):
    yrs = e_min / (budget * area) / YEAR
    print(f"    keep Mars livable (extra heat <= {budget} W/m^2): takes >= {yrs/1e6:.0f} Myr")

print("\n(b) Engineered merger: break the moons up, lower the pieces on tethers,")
print("    and turn the falling energy into electricity in orbit, radiated or beamed away.")
for yrs in (1e4, 1e5):
    p = e_min / (yrs * YEAR)
    rad = p / (2 * SIGMA * 900 ** 4)
    flow = sum(v[0] for v in MOONS.values()) / (yrs * YEAR)
    print(f"    over {yrs:>7,.0f} yr: {flow/1e9:,.0f} Mt/s down the tethers; "
          f"{p:.1e} W of power ({p/L_SUN:.1e} of the Sun); "
          f"900 K radiators = {rad/area:.2f}x Mars' surface area")

print("\n(c) Rock only: leave the ice behind (or give it to Venus).")
rock_M, rock_V = M_MARS, M_MARS / RHO_MARS
for name, (m, rho, ice, r) in MOONS.items():
    rock_M += m * (1 - ice)
    rock_V += m * (1 - ice) / 3400
R3 = (3 * rock_V / (4 * math.pi)) ** (1 / 3)
print(f"    Mars + rock of all four moons: mass x{rock_M/M_MARS:.2f}, radius {R3/1e3:,.0f} km, "
      f"gravity {G*rock_M/R3**2/9.81:.2f} g; ice left over {sum(v[0]*v[2] for v in MOONS.values()):.1e} kg")

hr("5. Railguns out, reverse railguns in (rock only)")
rock = sum(m * (1 - ice) for m, rho, ice, r in MOONS.values())
area0 = 4 * math.pi * 3.39e6 ** 2
v_arr = math.hypot(VINF_MARS, 5.2e3)               # approach speed + Mars' escape speed
E_arr = 0.5 * rock * v_arr ** 2
print(f"Rock to deliver: {rock:.1e} kg, arriving at ~{v_arr/1e3:.1f} km/s -> {E_arr:.1e} J")
print("Captured energy must LEAVE Mars (beamed away or spent launching things off-planet);")
print("whatever is lost along the way stays as heat on Mars:")
for eff in (0.7, 0.8, 0.9, 0.95):
    row = []
    for yrs in (1e4, 3e4, 1e5):
        row.append(f"{(1-eff)*E_arr/(yrs*YEAR)/area0:6.1f}")
    print(f"   capture+export efficiency {eff*100:3.0f}%: heat left on Mars "
          f"{' / '.join(row)} W/m^2  (over 10k / 30k / 100k yr)")
print("   (sustainable extra heat on a temperate Mars: roughly 50-100 W/m^2)")
for yrs in (1e4, 1e5):
    flow = rock / (yrs * YEAR)
    print(f"Over {yrs:>7,.0f} yr: {flow/1e9:,.0f} Mt/s; power to export {E_arr/(yrs*YEAR):.1e} W")
for L in (10e3, 100e3):
    a = v_arr ** 2 / (2 * L)
    print(f"Catcher track {L/1e3:4.0f} km long: deceleration {a/9.81:,.0f} g")
# Atmosphere: a slug passing through Mars' air loses energy as heat in the air
for p_bar in (0.006, 1.0):
    column = p_bar * 1e5 / 3.71                    # kg/m^2 of air overhead
    slug_column = 3000 * 85                        # ~1 Mt rock slug, ~85 m across
    print(f"Air at {p_bar:5.3f} bar: slug loses ~{min(1, 2*column/slug_column)*100:.1f}% of "
          f"its energy to the air before reaching a surface catcher")
p_rock = rock * VINF_MARS
p_need = M_MARS * 3.1e3
print(f"Bonus: momentum delivered {p_rock:.1e} vs Mars' orbit move {p_need:.1e} kg m/s "
      f"({p_rock/p_need*100:.0f}%) - IF the shots arrive aimed to brake Mars")

hr("6. Concurrent: bomb Mars with moon-rock while terraforming (no catchers)")
AU, MU_SUN = 1.496e11, 1.327e20
v_mars = math.sqrt(MU_SUN / (1.524 * AU))
rock_M = M_MARS + rock
e_launch = 0.0
for name, (m, rho, ice, r) in MOONS.items():
    v_orb = math.sqrt(MU_J / r)
    e_launch += 0.5 * m * (1 - ice) * (VINF_JUP ** 2 + 2 * MU_J / r - v_orb ** 2)
area_new = 4 * math.pi * 3.876e6 ** 2
buried = 1.9e6 * rock                      # molten rock carries ~1.9 MJ/kg down with it
print(f"Launch energy from Jupiter's moons (rock only): {e_launch:.1e} J")
print(f"Of the {E_arr:.1e} J arrival heat, only ~{buried/E_arr*100:.0f}% is buried as hot rock;")
print("the rest must radiate from the surface WHILE it arrives:")
print(f"{'deliver over':>13} {'rock/s':>9} {'launch power':>13} {'surface radiates':>17} {'surface temp':>13}")
for yrs in (2000, 5000, 10000, 20000):
    t = yrs * YEAR
    flux = (E_arr - buried) / t / ((area0 + area_new) / 2)
    T = (flux / SIGMA) ** 0.25
    print(f"{yrs:>10,} yr {rock/t/1e9:>6,.0f} Mt {e_launch/t:>12.1e}W {flux/1e3:>12,.0f} kW/m2 {T:>10,.0f} K")
print("Steam caps cooling at ~0.28 kW/m^2: water on Mars during the bombardment")
print("would trap ~1000x the heat. So deliver rock to a DRY Mars, then add the sea.")

# Cool-down after the last slug: a solid lid must grow thick enough that the
# hot rock below leaks < ~5 W/m^2 (small vs. 165 W/m^2 of sunlight at 1.2 AU).
k_rock, dT, kappa, lam = 3.0, 1300.0, 1e-6, 0.9      # Stefan-problem factor ~0.9
d = k_rock * dT / 5.0
t_lid = (d / (2 * lam)) ** 2 / kappa / YEAR
print(f"\nAfter the last slug: a {d:.0f} m solid lid (leaks 5 W/m^2) grows in ~{t_lid:,.0f} yr")

# Momentum: cheap Jupiter->Mars shots catch Mars from behind and push it OUTWARD.
q = 1.51 * AU; Q = 5.2 * AU
h = math.sqrt(MU_SUN * 2 * q * Q / (q + Q))
dv_push = (h / (1.524 * AU) - v_mars) * rock / rock_M
print(f"\nCheapest shots arrive {(h/(1.524*AU)-v_mars)/1e3:.1f} km/s faster than Mars along its orbit:")
print(f"  rock pushes Mars FORWARD (outward) by {dv_push/1e3:.1f} km/s - undoing "
      f"{dv_push/3.1e3*100:.0f}% of the move to 1.2 AU")

# Ceres on a heavier, bigger Mars
v_inf_c, mu_new, R_new = 5.9e3, G * rock_M, 3.876e6
bend = 2 * v_inf_c / (1 + 1.1 * R_new * v_inf_c ** 2 / mu_new)
dv_pass = 9.4e20 * bend / rock_M
for need, label in ((3.1e3, "move only"), (3.1e3 + dv_push, "move + undo the rock's push")):
    n = need / dv_pass
    print(f"Ceres passes ({label}): {n:,.0f} x 6.2 yr = {n*6.2:,.0f} yr  "
          f"({dv_pass:.2f} m/s per pass)")

hr("7. Fast plan: catch everything in orbit, aim the rock to BRAKE Mars")
# The rock leaves Jupiter on an orbit with aphelion 5.2 AU and perihelion q < Mars,
# meeting Mars where its sideways speed is LESS than Mars' -> it brakes Mars.
# Alternate inbound/outbound legs so the radial pushes cancel.
r_m, Q = 1.524 * AU, 5.2 * AU
v_jup = math.sqrt(MU_SUN / Q)
need = 3.1e3 * rock_M                        # momentum to drop Mars to 1.2 AU
R_new = 3.876e6
v_esc_new = math.sqrt(2 * G * rock_M / R_new)
print(f"{'perihelion':>10} {'v_inf@Jup':>10} {'brakes/kg':>10} {'moves Mars':>11} "
      f"{'arrival':>8} {'heat to dump':>13}")
for q_au in (1.5, 1.0, 0.6, 0.4, 0.3, 0.25):
    q = q_au * AU
    a = (q + Q) / 2
    h = math.sqrt(MU_SUN * 2 * q * Q / (q + Q))
    v_ap = h / Q
    vt = h / r_m
    v = math.sqrt(MU_SUN * (2 / r_m - 1 / a))
    vr = math.sqrt(max(v * v - vt * vt, 0))
    rel = math.hypot(vt - v_mars, vr)
    arr = math.hypot(rel, v_esc_new)
    moved = (v_mars - vt) * rock / rock_M
    E = 0.5 * rock * arr ** 2
    print(f"{q_au:>8.2f}AU {(v_jup-v_ap)/1e3:>8.1f}km/s {(v_mars-vt)/1e3:>8.1f}km/s "
          f"{moved/1e3:>8.2f}km/s {arr/1e3:>6.1f}km/s {E:>12.1e}J")
print("(need 3.10 km/s to reach 1.2 AU; negative = pushes Mars outward)")

q = 0.25 * AU
a = (q + Q) / 2
v = math.sqrt(MU_SUN * (2 / r_m - 1 / a)); vt = math.sqrt(MU_SUN * 2 * q * Q / (q + Q)) / r_m
arr = math.hypot(math.hypot(vt - v_mars, math.sqrt(v*v - vt*vt)), v_esc_new)
E_fast = 0.5 * rock * arr ** 2
print("\nWith q = 0.25 AU (the rock alone moves Mars; Ceres not needed):")
for yrs in (500, 1000, 2000):
    t = yrs * YEAR
    P = E_fast / t
    rad = P / (2 * SIGMA * 1500 ** 4)
    print(f"  {yrs:>5,} yr: {rock/t/1e12:5.1f} billion t/s, catchers dump {P:.1e} W "
          f"-> 1500 K radiators {rad/area_new:4.0f}x Mars' area ({rad/1e12:,.0f} million km^2)")
lower = 0.5 * v_esc_new ** 2 * rock
print(f"Lowering from orbit to the ground releases {lower:.1e} J more; tether generators")
print("in orbit recover it, so the ground stays cool: the sea can go on as soon as the rock is down.")
water = 2.1e20
print(f"\nThe sea ({water:.1e} kg) is {water/rock*100:.2f}% of the rock: with catchers it is no")
print("longer heat-limited - 100 years needs only "
      f"{water/(100*YEAR)/1e9:.0f} Mt/s (the Lane ran 7.4 Mt/s).")
v_ap = math.sqrt(MU_SUN * 2 * q * Q / (q + Q)) / Q
e_l = sum(0.5 * m * (1 - ice) * ((v_jup - v_ap) ** 2 + 2 * MU_J / r - MU_J / r)
          for m, rho, ice, r in MOONS.values())
print(f"Launch energy at Jupiter for q = 0.25 AU: {e_l:.1e} J; the catchers capture "
      f"{E_fast:.1e} J - beamed back, it could pay for {min(1, E_fast/e_l)*100:.0f}% of the launches")
