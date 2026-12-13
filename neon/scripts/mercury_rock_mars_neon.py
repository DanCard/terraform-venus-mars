#!/usr/bin/env python3
"""Integrated physics for the 2026-12-12 canon: Mercury fires ~13% of its own rock
retrograde toward Mars via mass drivers, conserving all Jovian ice.

Run:  python3 neon/scripts/mercury_rock_mars_neon.py

Checks:
  1. Mercury spiral (0.387 -> 0.723 AU) firing rock retrograde onto Mars transfer
     orbits, with and without Quaoar's ~4% assist.
  2. Mercury's solar power swarm requirement over 1,000 yr, remaining mass/radius,
     and whether Mercury still causes total solar eclipses from Venus.
  3. Mars braking momentum budget: how much of Mars's 1.524 -> 1.20 AU move
     comes from Mercury's retrograde rock vs. Jupiter's Stream, and how much
     that relaxes the Jovian Stream's perihelion, launch energy, and Mars Ring
     radiator area.
  4. New Mars final mass, radius, and surface gravity.
  5. Venus's hydrogen delivery (2.1e19 kg H2) now that the 7.3e22 kg Ice Stream
     propellant is retired: (a) tiny conserved Jovian ice streamlet split at
     Mercury/Venus vs. (b) Jupiter Dippers supplying both Mars and Venus.
"""
import math

G = 6.674e-11
AU = 1.496e11
YEAR = 3.156e7
MU_SUN = 1.327e20
L_SUN = 3.828e26
SIGMA = 5.67e-8

# Mercury
M_MERC = 3.30e23
R_MERC = 2.44e6
RHO_MERC_CRUST = 3500.0   # silicate mantle/crust + iron-rich excavated rock
RHO_MERC_BULK = 5427.0
A_MERC_0 = 0.387 * AU
A_VENUS = 0.723 * AU

# Quaoar (same parameters as opus/scripts/mercury_fast_opus.py)
M_QUAOAR, QUAOAR_BEND, QUAOAR_LOOP = 1.2e21, 0.92e3, 5.9

# Mars & Galilean moons (same parameters as opus/scripts/big_mars_opus.py)
M_MARS = 6.42e23
RHO_MARS = 3933.0
A_MARS_0 = 1.524 * AU
A_MARS_1 = 1.200 * AU
Q_JUP = 5.20 * AU
MU_J = 1.267e17
MOONS = {
    "Io":       (8.93e22, 3528, 0.00, 4.217e8),
    "Europa":   (4.80e22, 3013, 0.08, 6.709e8),
    "Ganymede": (1.48e23, 1936, 0.45, 1.070e9),
    "Callisto": (1.08e23, 1834, 0.45, 1.883e9),
}
JUP_ROCK = sum(m * (1 - ice) for m, _, ice, _ in MOONS.values())
JUP_ICE = sum(m * ice for m, _, ice, _ in MOONS.values())

# Venus
M_VENUS = 4.87e24
R_VENUS = 6.052e6
A_V = 4 * math.pi * R_VENUS ** 2
WATER_VENUS = 409 * A_V * 1000.0
H2_VENUS = WATER_VENUS * 4 / 36


def vc(r):
    return math.sqrt(MU_SUN / r)


def hr(title):
    print(f"\n=== {title} " + "=" * max(4, 72 - len(title)))


def integrate_mercury(use_quaoar=True, years=1000, steps=10000):
    """Integrate Mercury spiralling from 0.387 -> 0.723 AU while Mars spirals
    1.524 -> 1.20 AU concurrently over `years`.

    At each step, Mercury fires dm backward onto a retrograde heliocentric
    ellipse with perihelion q = a_merc and aphelion Q = a_mars(frac), so every
    slug meets Mars head-on at aphelion.
    """
    a_m = A_MERC_0
    M = M_MERC
    # Total dv Mercury needs if spiraling slowly: vc(a0) - vc(a1)
    dv_total = vc(A_MERC_0) - vc(A_VENUS)
    dv_quaoar_total = (years / QUAOAR_LOOP) * M_QUAOAR * QUAOAR_BEND / M_MERC if use_quaoar else 0.0

    # Integrate in equal steps of orbital progress s in [0, 1]
    e_launch = 0.0
    e_arr_mars = 0.0
    p_brake_mars = 0.0
    m_fired = 0.0
    v_launch_list = []
    v_rel_mars_list = []
    v_arr_mars_list = []

    # Approximate Mars's instantaneous radius and mass linearly over the 1,000 yr
    m_mars_est_final = M_MARS + JUP_ROCK + 4.3e22

    # Advance Mercury by small dv_step until a_m reaches A_VENUS
    dv_step = dv_total / steps
    for i in range(steps):
        frac = i / steps
        r_mars = A_MARS_0 + frac * (A_MARS_1 - A_MARS_0)
        m_mars_now = M_MARS + frac * (m_mars_est_final - M_MARS)
        r_mars_body = (3 * (m_mars_now / 3900.0) / (4 * math.pi)) ** (1 / 3)
        v_esc_mars = math.sqrt(2 * G * m_mars_now / r_mars_body)

        # Retrograde transfer ellipse: perihelion = a_m, aphelion = r_mars
        v_c_merc = vc(a_m)
        v_peri = math.sqrt(MU_SUN * 2 * r_mars / (a_m * (a_m + r_mars)))
        v_inf_merc = v_c_merc + v_peri

        # Mercury surface escape speed
        r_merc_now = R_MERC * (M / M_MERC) ** (1 / 3)
        v_esc_merc = math.sqrt(2 * G * M / r_merc_now)
        v_muzzle = math.hypot(v_inf_merc, v_esc_merc)

        # Quaoar contributes a small fraction of dv_step
        dv_q = (dv_quaoar_total / steps)
        dv_rail = max(0.0, dv_step - dv_q)

        # Reaction impulse comes from asymptotic exhaust speed v_inf_merc
        dm = M * dv_rail / v_inf_merc
        M -= dm
        m_fired += dm

        # Mass driver kinetic energy (must overcome Mercury's gravity well too)
        e_launch += 0.5 * dm * v_muzzle ** 2

        # Arrival at Mars (head-on at aphelion Q = r_mars)
        v_ap = math.sqrt(MU_SUN * 2 * a_m / (r_mars * (a_m + r_mars)))
        v_rel_mars = vc(r_mars) + v_ap
        v_arr_mars = math.hypot(v_rel_mars, v_esc_mars)

        p_brake_mars += dm * v_rel_mars
        e_arr_mars += 0.5 * dm * v_arr_mars ** 2

        v_launch_list.append(v_muzzle)
        v_rel_mars_list.append(v_rel_mars)
        v_arr_mars_list.append(v_arr_mars)

        # Update Mercury's orbit
        v_next = v_c_merc - dv_step
        a_m = MU_SUN / (v_next ** 2)

    return {
        "a_end_au": a_m / AU,
        "m_end": M,
        "m_fired": m_fired,
        "frac_lost": m_fired / M_MERC,
        "e_launch": e_launch,
        "p_launch": e_launch / (years * YEAR),
        "e_arr_mars": e_arr_mars,
        "p_arr_mars": e_arr_mars / (years * YEAR),
        "p_brake_mars": p_brake_mars,
        "v_launch_start": v_launch_list[0],
        "v_launch_end": v_launch_list[-1],
        "v_launch_avg": sum(v_launch_list) / len(v_launch_list),
        "v_rel_start": v_rel_mars_list[0],
        "v_rel_end": v_rel_mars_list[-1],
        "v_rel_avg": sum(v_rel_mars_list) / len(v_rel_mars_list),
        "v_arr_start": v_arr_mars_list[0],
        "v_arr_end": v_arr_mars_list[-1],
        "v_arr_avg": sum(v_arr_mars_list) / len(v_arr_mars_list),
        "dv_quaoar": dv_quaoar_total,
    }


hr("1. Mercury mass drivers firing rock retrograde toward Mars (0.387 -> 0.723 AU)")
for label, use_q in (("With Quaoar (~4% assist, 169 passes)", True),
                     ("Mercury mass drivers ONLY (no Quaoar)", False)):
    res = integrate_mercury(use_quaoar=use_q, years=1000)
    print(f"\n[{label}]")
    print(f"  Rock fired:       {res['m_fired']:.3e} kg ({res['frac_lost']*100:.2f}% of Mercury)")
    print(f"  Mass flow rate:   {res['m_fired']/(1000*YEAR)/1e12:.2f} billion t/s "
          f"(compare Jovian Stream: {JUP_ROCK/(1000*YEAR)/1e12:.2f} billion t/s)")
    print(f"  Muzzle speed:     {res['v_launch_start']/1e3:.1f} -> {res['v_launch_end']/1e3:.1f} km/s "
          f"(avg {res['v_launch_avg']/1e3:.1f} km/s)")
    print(f"  Launch energy:    {res['e_launch']:.2e} J  ({res['p_launch']:.2e} W over 1,000 yr "
          f"= {res['p_launch']/L_SUN:.2e} L_Sun)")
    print(f"  Mars head-on rel: {res['v_rel_start']/1e3:.1f} -> {res['v_rel_end']/1e3:.1f} km/s "
          f"(avg {res['v_rel_avg']/1e3:.1f} km/s)")
    print(f"  Mars arrival spd: {res['v_arr_start']/1e3:.1f} -> {res['v_arr_end']/1e3:.1f} km/s "
          f"(avg {res['v_arr_avg']/1e3:.1f} km/s)")
    print(f"  Mars Ring catch:  {res['e_arr_mars']:.2e} J  ({res['p_arr_mars']:.2e} W over 1,000 yr)")

# Use the Quaoar-assisted baseline (canon keeps Quaoar at ~4%)
base = integrate_mercury(use_quaoar=True, years=1000)
merc_rock = base["m_fired"]

hr("2. Mercury after arriving at Venus (~Year 1,500): eclipses & tides")
# Excavating silicate mantle/crust (3500 kg/m^3) leaves Mercury slightly denser
vol_merc_0 = (4 / 3) * math.pi * R_MERC ** 3
vol_lost = merc_rock / RHO_MERC_CRUST
r_merc_new = (3 * (vol_merc_0 - vol_lost) / (4 * math.pi)) ** (1 / 3)
d_orbit = 3.0e8   # 300,000 km orbit around Venus
ang_merc_deg = math.degrees(2 * r_merc_new / d_orbit)
ang_sun_deg = math.degrees(2 * 6.957e8 / A_VENUS)
tide_ratio = (base["m_end"] / 7.35e22) * (3.844e8 / d_orbit) ** 3
print(f"Mercury remaining mass: {base['m_end']:.3e} kg ({(1-base['frac_lost'])*100:.1f}% of original)")
print(f"Mercury new radius:     {r_merc_new/1e3:,.0f} km (was {R_MERC/1e3:,.0f} km; mean depth mined ~{(R_MERC-r_merc_new)/1e3:.0f} km)")
print(f"Angular size at 300,000 km from Venus: {ang_merc_deg:.2f} deg vs Sun {ang_sun_deg:.2f} deg "
      f"-> {'TOTAL ECLIPSES STILL WORK!' if ang_merc_deg > ang_sun_deg else 'too small'}")
print(f"Tides raised on Venus:  {tide_ratio:.1f}x Earth's Moon")

hr("3. New Mars: mass, radius, gravity & braking momentum synergy!")
M_mars_new = M_MARS + JUP_ROCK + merc_rock
V_mars_new = M_MARS / RHO_MARS + JUP_ROCK / 3400.0 + merc_rock / RHO_MERC_CRUST
R_mars_new = (3 * V_mars_new / (4 * math.pi)) ** (1 / 3)
A_mars_new = 4 * math.pi * R_mars_new ** 2
g_mars_new = G * M_mars_new / (R_mars_new ** 2)
v_esc_mars_new = math.sqrt(2 * G * M_mars_new / R_mars_new)
burial_km = (R_mars_new - 3.390e6) / 1e3

print(f"Old Mars:           {M_MARS:.3e} kg, 3,390 km, 0.378 g")
print(f"  + Jovian rock:   +{JUP_ROCK:.3e} kg (Io, Europa, stripped Ganymede & Callisto)")
print(f"  + Mercury rock:  +{merc_rock:.3e} kg (iron-rich retrograde stream)")
print(f"New Mars:           {M_mars_new:.3e} kg (x{M_mars_new/M_MARS:.2f}), "
      f"radius {R_mars_new/1e3:,.0f} km, gravity {g_mars_new/9.81:.3f} g")
print(f"Olympus Mons buried {burial_km:.0f} km deep (was ~490 km)")

# Momentum to move Mars from 1.524 -> 1.20 AU
dv_mars_orbit = vc(A_MARS_1) - vc(A_MARS_0)
# Account for growing Mars mass during the spiral (average mass ~ midpoint)
m_mars_eff = 0.5 * (M_MARS + M_mars_new)
p_need_mid = m_mars_eff * dv_mars_orbit
p_need_final = M_mars_new * dv_mars_orbit
print(f"\nMars orbital braking 1.524 -> 1.20 AU (dv = {dv_mars_orbit/1e3:.2f} km/s):")
print(f"  Momentum needed (at final mass):  {p_need_final:.2e} kg m/s")
print(f"  Momentum needed (at avg mass):    {p_need_mid:.2e} kg m/s")
print(f"  Mercury rock supplies:            {base['p_brake_mars']:.2e} kg m/s "
      f"({base['p_brake_mars']/p_need_final*100:.0f}% of final-mass budget, "
      f"{base['p_brake_mars']/p_need_mid*100:.0f}% of avg-mass budget!)")

hr("4. HUGE BONUS: Jovian Stream perihelion & Mars Ring radiator budget")
# Check what perihelion q_jup the Jovian Stream needs to supply the remaining braking!
r_m_avg = 0.5 * (A_MARS_0 + A_MARS_1)
v_mars_avg = vc(r_m_avg)
v_jup = vc(Q_JUP)
p_rem = max(0.0, p_need_final - base["p_brake_mars"])

print(f"Remaining braking needed from Jovian Stream ({JUP_ROCK:.2e} kg): {p_rem:.2e} kg m/s "
      f"({p_rem/JUP_ROCK/1e3:.2f} km/s per kg)")
print(f"\n{'q_jup':>8} {'v_inf@Jup':>10} {'jup_brake':>10} {'total_p':>9} "
      f"{'jup_arr':>8} {'Jup_E':>10} {'Tot_P_1kyr':>11} {'1500K_Rad':>10}")
for q_au in (0.25, 0.40, 0.55, 0.65, 0.75, 0.85, 1.00):
    q = q_au * AU
    a_tr = (q + Q_JUP) / 2
    h = math.sqrt(MU_SUN * 2 * q * Q_JUP / (q + Q_JUP))
    v_ap_j = h / Q_JUP
    v_inf_j = v_jup - v_ap_j
    vt_m = h / r_m_avg
    v_m = math.sqrt(MU_SUN * (2 / r_m_avg - 1 / a_tr))
    vr_m = math.sqrt(max(0.0, v_m ** 2 - vt_m ** 2))
    rel_j = math.hypot(vt_m - v_mars_avg, vr_m)
    arr_j = math.hypot(rel_j, v_esc_mars_new)
    p_jup = JUP_ROCK * (v_mars_avg - vt_m)
    tot_p_pct = (base["p_brake_mars"] + p_jup) / p_need_final * 100
    e_jup = 0.5 * JUP_ROCK * arr_j ** 2
    p_tot = (e_jup + base["e_arr_mars"]) / (1000 * YEAR)
    rad_area = p_tot / (2 * SIGMA * 1500 ** 4)
    print(f"{q_au:6.2f}AU {v_inf_j/1e3:8.1f}km/s {p_jup/JUP_ROCK/1e3:8.2f}km/s {tot_p_pct:7.0f}% "
          f"{arr_j/1e3:6.1f}km/s {e_jup:10.2e} {p_tot:10.2e}W {rad_area/A_mars_new:8.1f}x")


def coupled_mars_spiral(q_jup_au, use_quaoar=True, years=1000, steps=5000):
    """Exact coupled step-by-step integration of Mercury (0.387 -> 0.723 AU) and
    Mars (1.524 -> a_mars_end) simultaneously receiving both Mercury's retrograde
    rock and Jupiter's Stream (perihelion q_jup_au)."""
    q_jup = q_jup_au * AU
    a_merc = A_MERC_0
    M_merc = M_MERC
    a_mars = A_MARS_0
    M_mars = M_MARS
    V_mars = M_MARS / RHO_MARS

    dv_merc_tot = vc(A_MERC_0) - vc(A_VENUS)
    dv_q_tot = (years / QUAOAR_LOOP) * M_QUAOAR * QUAOAR_BEND / M_MERC if use_quaoar else 0.0
    dv_step = dv_merc_tot / steps
    dm_jup = JUP_ROCK / steps

    e_merc_launch = 0.0
    e_mars_catch_merc = 0.0
    e_mars_catch_jup = 0.0
    m_merc_fired = 0.0

    for _ in range(steps):
        # 1. Mercury fires dm_merc retrograde to Mars's CURRENT orbital radius a_mars
        v_c_merc = vc(a_merc)
        v_peri = math.sqrt(MU_SUN * 2 * a_mars / (a_merc * (a_merc + a_mars)))
        v_inf_merc = v_c_merc + v_peri
        r_merc_now = R_MERC * (M_merc / M_MERC) ** (1 / 3)
        v_muzzle = math.hypot(v_inf_merc, math.sqrt(2 * G * M_merc / r_merc_now))

        dv_rail = max(0.0, dv_step - dv_q_tot / steps)
        dm_merc = M_merc * dv_rail / v_inf_merc
        M_merc -= dm_merc
        m_merc_fired += dm_merc
        e_merc_launch += 0.5 * dm_merc * v_muzzle ** 2
        a_merc = MU_SUN / ((v_c_merc - dv_step) ** 2)

        # 2. Both streams arrive at Mars's current orbit a_mars
        v_c_mars = vc(a_mars)
        R_mars_now = (3 * V_mars / (4 * math.pi)) ** (1 / 3)
        v_esc_mars = math.sqrt(2 * G * M_mars / R_mars_now)

        # Mercury rock arrives head-on at aphelion a_mars
        v_ap_merc = math.sqrt(MU_SUN * 2 * a_merc / (a_mars * (a_merc + a_mars)))
        v_rel_merc = v_c_mars + v_ap_merc
        v_arr_merc = math.hypot(v_rel_merc, v_esc_mars)
        e_mars_catch_merc += 0.5 * dm_merc * v_arr_merc ** 2

        # Jovian rock arrives at a_mars on orbit (q_jup, Q_JUP)
        a_tr = (q_jup + Q_JUP) / 2
        h_j = math.sqrt(MU_SUN * 2 * q_jup * Q_JUP / (q_jup + Q_JUP))
        vt_j = h_j / a_mars
        v_j = math.sqrt(MU_SUN * (2 / a_mars - 1 / a_tr))
        vr_j = math.sqrt(max(0.0, v_j ** 2 - vt_j ** 2))
        v_rel_j = math.hypot(vt_j - v_c_mars, vr_j)
        v_arr_j = math.hypot(v_rel_j, v_esc_mars)
        e_mars_catch_jup += 0.5 * dm_jup * v_arr_j ** 2

        # Tangential braking impulse increases Mars's circular orbital speed (inward spiral)
        dp_brake = dm_merc * v_rel_merc + dm_jup * (v_c_mars - vt_j)
        M_mars += dm_merc + dm_jup
        V_mars += dm_merc / RHO_MERC_CRUST + dm_jup / 3400.0
        v_c_mars_new = v_c_mars + dp_brake / M_mars
        a_mars = MU_SUN / (v_c_mars_new ** 2)

    R_final = (3 * V_mars / (4 * math.pi)) ** (1 / 3)
    A_final = 4 * math.pi * R_final ** 2
    p_ring = (e_mars_catch_merc + e_mars_catch_jup) / (years * YEAR)
    rad_mult = p_ring / (2 * SIGMA * 1500 ** 4) / A_final
    return {
        "a_mars_au": a_mars / AU,
        "m_merc_fired": m_merc_fired,
        "e_merc_launch": e_merc_launch,
        "p_merc_launch": e_merc_launch / (years * YEAR),
        "p_ring": p_ring,
        "rad_mult": rad_mult,
        "M_mars": M_mars,
        "R_mars_km": R_final / 1e3,
        "g_mars": G * M_mars / (R_final ** 2) / 9.81,
    }


# Binary-search the exact Jovian Stream perihelion q_jup that lands Mars at 1.200 AU
lo, hi = 0.20, 1.15
for _ in range(40):
    mid = (lo + hi) / 2
    if coupled_mars_spiral(mid)["a_mars_au"] < 1.200:
        lo = mid
    else:
        hi = mid
exact = coupled_mars_spiral(mid)
q_opt = mid * AU
h_opt = math.sqrt(MU_SUN * 2 * q_opt * Q_JUP / (q_opt + Q_JUP))
v_inf_j_opt = v_jup - h_opt / Q_JUP
e_launch_jup_opt = sum(
    0.5 * m * (1 - ice) * (v_inf_j_opt ** 2 + 2 * MU_J / r - MU_J / r)
    for m, _, ice, r in MOONS.values()
)
q_old = 0.25 * AU
h_old = math.sqrt(MU_SUN * 2 * q_old * Q_JUP / (q_old + Q_JUP))
v_inf_j_old = v_jup - h_old / Q_JUP
e_launch_jup_old = sum(
    0.5 * m * (1 - ice) * (v_inf_j_old ** 2 + 2 * MU_J / r - MU_J / r)
    for m, _, ice, r in MOONS.values()
)
print(f"\nExact coupled 2-planet spiral solution (Mercury 0.387->0.723 AU, Mars 1.524->1.200 AU):")
print(f"  Jovian Stream perihelion relaxes: 0.25 AU -> {mid:.2f} AU!")
print(f"  Mercury rock fired:   {exact['m_merc_fired']:.3e} kg ({exact['m_merc_fired']/M_MERC*100:.2f}% of Mercury)")
print(f"  Mercury power swarm:  {exact['p_merc_launch']:.2e} W ({exact['p_merc_launch']/L_SUN:.2e} L_Sun)")
print(f"  Mars Ring catch load: {exact['p_ring']:.2e} W -> 1,500 K radiators = {exact['rad_mult']:.1f}x Mars area (was 32x!)")
print(f"  Final Mars:           {exact['R_mars_km']:,.0f} km radius, {exact['g_mars']:.3f} g, at {exact['a_mars_au']:.3f} AU")
print(f"  Jovian launch energy: {e_launch_jup_old:.2e} J (old 0.25 AU) -> {e_launch_jup_opt:.2e} J "
      f"({(1 - e_launch_jup_opt/e_launch_jup_old)*100:.0f}% LESS at Jupiter!)")

hr("5. Conserved Jovian ice & Venus hydrogen delivery (2.1e19 kg H2)")
print(f"Conserved Jovian ice (Ganymede + Callisto + Europa): {JUP_ICE:.2e} kg")
print(f"  (Previously 7.3e22 kg = 64% was burned into the Sun as the ice river -> NOW 100% SAVED!)")
print(f"Venus ocean water needed: {WATER_VENUS:.2e} kg -> H2 needed: {H2_VENUS:.2e} kg")
print(f"Option A (Tiny conserved-ice streamlet split at Mercury/Venus):")
print(f"  Uses only {WATER_VENUS/JUP_ICE*100:.2f}% of conserved Jovian ice ({WATER_VENUS:.2e} kg); "
      f"zero ice wasted into the Sun.")
print(f"  Electrolysis energy: {WATER_VENUS/0.018*2.86e5:.2e} J "
      f"(only {WATER_VENUS/0.018*2.86e5/base['p_launch']/86400:.0f} days of Mercury's power swarm).")
print(f"Option B (Jupiter Dippers supply BOTH Mars and Venus):")
print(f"  Total H2 = {2*H2_VENUS:.2e} kg (2x current Dippers; still self-powered 10x over by Jupiter's deuterium).")
print(f"  Shipped directly as frozen H2 capsules to Mars Snowbank & Venus skyhooks (or via Mercury relay).")
print(f"  100% of Jovian ice stays untouched for Mars oceans, habitats, and orbital reserves.")
