#!/usr/bin/env python3
"""A fast Venus: what limits moving Venus (+ its moon Mercury) and filling its seas?

Run:  python3 venus_fast_opus.py
"""
import math

G, AU, YEAR, MU_SUN, SIGMA = 6.674e-11, 1.496e11, 3.156e7, 1.327e20, 5.67e-8
M_V, R_V = 4.87e24, 6.052e6
MU_V = G * M_V
M_MERC = 3.30e23 * 0.85                       # after the Forge's railguns
M_PAIR = M_V + M_MERC
A_V = 4 * math.pi * R_V ** 2
VINF = 11.4e3                                 # tug arrives at Venus (from orbital_calcs)
LOOP = 8.0                                    # years between passes (Herd cadence)


def vc(a):
    return math.sqrt(MU_SUN / (a * AU))


def bend(rp):
    return 2 * VINF / (1 + rp * VINF ** 2 / MU_V)


def hr(t):
    print(f"\n=== {t} " + "=" * (70 - len(t)))


dv = vc(0.723) - vc(0.85)
P = M_PAIR * dv
print(f"Move Venus + Mercury 0.723 -> 0.85 AU: {dv/1e3:.2f} km/s, momentum {P:.2e} kg m/s")

hr("1. 'Lots of tugs': the whole asteroid belt")
need = P / bend(1.1 * R_V)                  # kg of tug-passes at 1.1 Venus radii
belt = 2.4e21
print(f"Tug-mass x passes needed: {need:.1e} kg (bend {bend(1.1*R_V)/1e3:.2f} km/s at 1.1 R_V)")
for frac, label in ((5.5e20 / belt, "the Herd (Vesta, Pallas, Hygiea)"),
                    ((5.5e20 + 9.4e20) / belt, "Herd + Ceres"),
                    (1.0, "the ENTIRE asteroid belt")):
    loops = need / (frac * belt)
    print(f"  {label:36s}: {loops:6,.0f} loops x {LOOP:.0f} yr = {loops*LOOP:7,.0f} yr")
print("  -> even every asteroid at once can't beat ~7,000 years. Small tugs are a dead end.")

hr("2. One giant tug: Titan (Saturn's moon, 1.35e23 kg)")
M_T, R_T, RHO_T = 1.35e23, 2.575e6, 1880
roche = 2.44 * R_V * (5243 / RHO_T) ** (1 / 3)
print(f"Fluid Roche limit for Titan at Venus: {roche/1e3:,.0f} km = {roche/R_V:.1f} Venus radii "
      "(pass outside it)")
for k in (4, 6, 10):
    rp = k * R_V
    b = bend(rp)
    n = dv * M_PAIR / (M_T * b)
    tide = (M_T / 7.35e22) * (3.844e8 / rp) ** 3
    print(f"  pass at {k:2d} R_V: bend {b/1e3:4.2f} km/s, {M_T*b/M_PAIR:5.1f} m/s per pass, "
          f"{n:4.0f} passes = {n*LOOP:4.0f} yr; brief tide {tide:,.0f}x the Moon's on Earth")
# Getting Titan out of Saturn's system and onto a Jupiter-Venus loop
v_t = math.sqrt(G * 5.683e26 / 1.222e9)
v_esc = math.sqrt(2) * v_t
a_tr = (9.54 + 5.2) / 2
v_ap = vc(1) * math.sqrt(2 * 5.2 / (9.54 * (9.54 + 5.2)))
vinf_s = vc(9.54) - v_ap
dv1 = math.sqrt(v_esc ** 2 + vinf_s ** 2) - v_t
v_peri = vc(1) * math.sqrt(2 * 9.54 / (5.2 * (9.54 + 5.2)))
vinf_j = v_peri - vc(5.2)
ve_j = math.sqrt(2 * 1.267e17 / 1.86e9)
dv2 = math.sqrt(ve_j ** 2 + 6.6e3 ** 2) - math.sqrt(ve_j ** 2 + vinf_j ** 2)
tot = dv1 + dv2
spent = 1 - math.exp(-tot / 50e3)
E = 0.5 * spent * M_T * 50e3 ** 2
print(f"Freeing Titan: {dv1/1e3:.1f} km/s to leave Saturn + {dv2/1e3:.1f} km/s burn at Jupiter "
      f"= {tot/1e3:.1f} km/s -> {spent*100:.0f}% of Titan as railgun propellant, {E:.1e} J")
print(f"  over 100 yr: {E/(100*YEAR):.1e} W (the Mars Ring dumps 3.5e21 W); "
      f"Saturn -> Jupiter takes ~{0.5*a_tr**1.5:.0f} yr")

hr("3. Hydrogen for Venus' seas: big tankers, limited by heat")
water = 409 * A_V * 1000
h2 = water * 4 / 36
co2_mol = water / 0.036 / 2
bosch = co2_mol * 1.78e5                     # J, CO2 + 2H2 -> C + 2H2O(l)
print(f"Seas: {water:.2e} kg water; hydrogen {h2:.2e} kg; Bosch heat {bosch:.1e} J")
entry = 0.5 * 7.3e3 ** 2 * h2
print(f"If tankers drop cargo from low orbit: +{entry:.1e} J of entry heat "
      "(skyhooks lowering it avoid most of this)")
print("Venus under its shade can shed heat, but liquid seas run away above ~280 W/m^2.")
for yrs in (100, 300, 1000):
    t = yrs * YEAR
    print(f"  {yrs:>5} yr: {h2/t/1e9:5.2f} Mt/s of hydrogen; Bosch heat "
          f"{bosch/t/A_V:4.0f} W/m^2 (+{entry/t/A_V:3.0f} if dropped from orbit)")
for cargo in (1e12, 1e13):
    trips = h2 / cargo
    per_yr = trips / 300
    fleet = per_yr * 6
    side = (cargo / 86) ** (1 / 3)
    print(f"  {cargo/1e9:6,.0f}-Gt tankers (solid H2 block {side/1e3:.1f} km wide): "
          f"{trips:.1e} trips over 300 yr = {per_yr:,.0f}/yr, fleet ~{fleet:,.0f} (6-yr round trip)")

hr("4. Adopted: seas first (ignore the reaction heat), move later")
heat_yrs = bosch / (280 * A_V) / YEAR
print(f"Reaction heat radiated at the ~280 W/m^2 steam cap: ~{heat_yrs:.0f} yr after the hydrogen lands")
print(f"Seas briefly steam: {water*8.87/A_V/1e5:.0f} bar; hydrogen over 50 yr = {h2/(50*YEAR)/1e9:.1f} Mt/s")

hr("5. Titan's move, gentle enough for seas that already exist")
print("(a flyby tide lasts a few hours; Mercury, Venus' moon, orbits at ~300,000 km)")
for k in (10, 15, 20, 30):
    rp = k * R_V
    b = bend(rp)
    n = dv * M_PAIR / (M_T * b)
    tide = (M_T / 7.35e22) * (3.844e8 / rp) ** 3
    print(f"  {k:2d} R_V ({rp/1e3:7,.0f} km): {M_T*b/M_PAIR:4.1f} m/s per pass, {n:4.0f} passes = "
          f"{n*LOOP:5,.0f} yr; tide {tide:5.0f}x the Moon's (equilibrium ~{tide*0.36:4.0f} m)")

hr("6. Commerce with Earth: Venus at 0.723 vs 0.85 AU")
for a in (0.723, 0.85):
    p = a ** 1.5
    syn = 1 / (1 / p - 1)
    at = (a + 1) / 2
    v1 = vc(1) - math.sqrt(MU_SUN * (2 / AU - 1 / (at * AU)))
    v2 = math.sqrt(MU_SUN * (2 / (a * AU) - 1 / (at * AU))) - vc(a)
    print(f"  {a} AU: closest {(1-a):.3f} AU ({(1-a)*AU/3e8/60:.1f} light-min); Hohmann dv "
          f"{(v1+v2)/1e3:.1f} km/s, {0.5*at**1.5*365:.0f} days; windows every {syn:.1f} yr; "
          f"shade blocks {max(0,1-240/(1361/a**2/4*0.7))*100:.0f}%")

hr("7. Adopted: Mercury's dowry instead of tankers")
e_split = water / 0.018 * 2.86e5                 # electrolysis, J
o2 = water * 32 / 36
print(f"Split {water:.2e} kg of Ice Stream water at Mercury: {e_split:.1e} J "
      f"(Mercury's swarm at ~2e21 W: {e_split/2e21/86400:.0f} days of output)")
print(f"Hydrogen to Venus: {h2:.2e} kg; oxygen left at Mercury: {o2:.2e} kg "
      "(fired as railgun propellant with the ice)")
for yrs in (50, 100):
    print(f"  stream over {yrs} yr: {h2/(yrs*YEAR)/1e9:.1f} Mt/s (the Lane ran 7.3 Mt/s)")
# Mercury is near 0.70 AU when the stream runs (~1,400-1,450); Venus at 0.723
a_m, a_v = 0.70, 0.723
at = (a_m + a_v) / 2
v_dep = math.sqrt(MU_SUN * (2 / (a_m * AU) - 1 / (at * AU))) - vc(a_m)
v_arr = vc(a_v) - math.sqrt(MU_SUN * (2 / (a_v * AU) - 1 / (at * AU)))
print(f"Mercury (0.70 AU) -> Venus: {v_dep/1e3:.2f} + {v_arr/1e3:.2f} km/s, "
      f"{0.5*at**1.5*365:.0f}-day coast; capsules reach Venus' sky at "
      f"~{math.sqrt(v_arr**2+2*MU_V/R_V)/1e3:.1f} km/s, so skyhooks still take them in")
print("Ship count: zero. Unpowered capsules, railguns at one end, skyhooks at the other.")
