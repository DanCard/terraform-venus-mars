#!/usr/bin/env python3
"""A fast Mercury: ice Stream from Jupiter + railguns + Quaoar, captured by Venus.

Run:  python3 mercury_fast_opus.py
Idea: Ganymede's and Callisto's ice (stripped during the Unmaking, see
big_mars_opus.py) dives sunward and overtakes Mercury from BEHIND, pushing it
forward = outward. Railguns finish the job. Mercury is captured by Venus at
Venus' current orbit (0.723 AU); the Herd then moves the pair to 0.85 AU.
"""
import math

G, AU, YEAR, MU_SUN = 6.674e-11, 1.496e11, 3.156e7, 1.327e20
L_SUN = 3.828e26
M_MERC, R_MERC = 3.30e23, 2.44e6
M_VENUS = 4.87e24
ICE = 0.45 * (1.48e23 + 1.08e23)        # Ganymede + Callisto ice
Q_JUP = 5.2 * AU
M_QUAOAR, QUAOAR_BEND, QUAOAR_LOOP = 1.2e21, 0.92e3, 5.9


def vc(a):
    return math.sqrt(MU_SUN / a)


def hr(t):
    print(f"\n=== {t} " + "=" * (70 - len(t)))


a0, a1 = 0.387 * AU, 0.723 * AU
print(f"Spiral dv 0.387 -> 0.723 AU: {(vc(a0)-vc(a1))/1e3:.2f} km/s "
      f"(to 0.85 AU: {(vc(a0)-vc(0.85*AU))/1e3:.2f} km/s)")

hr("1. The ice Stream: Jovian ice overtakes Mercury from behind")
# Ice leaves Jupiter on an orbit whose perihelion = Mercury's current distance,
# and catches it at perihelion moving faster than Mercury: a push forward.
M, a, steps = M_MERC, a0, 20000
dm = ICE / steps
e_arr = 0.0
for _ in range(steps):
    vp = math.sqrt(MU_SUN * 2 * Q_JUP / (a * (a + Q_JUP)))
    rel = vp - vc(a)
    vesc = math.sqrt(2 * G * M / R_MERC)
    e_arr += 0.5 * dm * (rel ** 2 + vesc ** 2)
    # tangential push dv moves a slow spiral by d(vc) = -dv
    dv = dm * rel / M
    a = MU_SUN / (vc(a) - dv) ** 2
a_ice = a
v_inf_jup = vc(Q_JUP) - math.sqrt(MU_SUN * 2 * a0 / (Q_JUP * (a0 + Q_JUP)))
print(f"Ice: {ICE:.1e} kg; leaves Jupiter at v_inf ~{v_inf_jup/1e3:.1f} km/s; "
      f"overtakes Mercury at ~{(math.sqrt(MU_SUN*2*Q_JUP/(a0*(a0+Q_JUP)))-vc(a0))/1e3:.1f} km/s")
print(f"Ice alone moves Mercury 0.387 -> {a_ice/AU:.3f} AU "
      f"({(vc(a0)-vc(a_ice))/1e3:.2f} km/s of the {(vc(a0)-vc(a1))/1e3:.2f})")
print(f"Arrival energy {e_arr:.1e} J: caught by a Ring at Mercury and used to drive the railguns")

hr("2. Quaoar and the railguns finish the job")
for years in (1000, 1600):
    n = years / QUAOAR_LOOP
    dv_q = n * M_QUAOAR * QUAOAR_BEND / M_MERC
    a_q = MU_SUN / (vc(a_ice) - dv_q) ** 2
    need = vc(a_q) - vc(a1)
    print(f"\nQuaoar, {years:,} yr of dives ({n:.0f} passes): +{dv_q/1e3:.2f} km/s -> {a_q/AU:.3f} AU; "
          f"railguns must supply {need/1e3:.2f} km/s")
    ve_avg = 40.5e3   # exhaust tuned to Mercury's orbital speed, 47.9 -> 35.0 km/s
    for ve in (ve_avg, 50e3, 100e3, 200e3):
        lost = 1 - math.exp(-need / ve)
        E = 0.5 * lost * M_MERC * ve ** 2
        print(f"   railgun exhaust {ve/1e3:4.0f} km/s: Mercury loses {lost*100:4.1f}% of its mass; "
              f"energy {E:.1e} J = {E/(years*YEAR):.1e} W over {years:,} yr "
              f"({E/(years*YEAR)/L_SUN:.0e} of the Sun); ice-catch pays {min(1,e_arr/E)*100:.0f}%")

hr("3. Capture by Venus, then the pair moves together")
r_hill = 0.723 * AU * (M_VENUS / (3 * 1.989e30)) ** (1 / 3)
print(f"Venus' Hill radius at 0.723 AU: {r_hill/1e3:,.0f} km; stable moon orbits within "
      f"~{r_hill/3/1e3:,.0f} km")
print("Mercury spirals up to Venus' orbit, matches speed (railgun trim), and is placed into orbit")
print(f"Mercury adds {M_MERC*0.9/M_VENUS*100:.0f}% to the mass the Herd must move -> "
      f"Venus' move takes ~{1+M_MERC*0.9/M_VENUS:.2f}x as long")

hr("4. Adopted: fire the CAUGHT ICE backward, not Mercury's crust")
# Each kg of ice pushes twice: once when the Lesser Ring catches it (it arrives
# faster than Mercury), and again when the railguns fire it backward at
# Mercury's own orbital speed (so it falls into the Sun: the 'ice river').
WATER_VENUS = 1.88e20                      # Venus' seas, split off as the dowry
quaoar_dv = 169 * M_QUAOAR * QUAOAR_BEND / M_MERC


def run(fire_frac, ice=ICE):
    M, a, steps = M_MERC, a0, 20000
    dm = ice / steps
    fired = e_fire = 0.0
    for i in range(steps):
        vp = math.sqrt(MU_SUN * 2 * Q_JUP / (a * (a + Q_JUP)))
        v = vc(a) - (dm * (vp - vc(a)) + quaoar_dv * M / steps) / M     # catch + Quaoar
        a = MU_SUN / v ** 2
        M += dm
        f = dm * fire_frac
        ve = vc(a)
        v = vc(a) - f * ve / M                                       # fire backward
        a = MU_SUN / v ** 2
        M -= f
        fired += f
        e_fire += 0.5 * f * ve ** 2
    return a, M, fired, e_fire


lo, hi = 0.0, 1.0
for _ in range(50):
    mid = (lo + hi) / 2
    if run(mid)[0] < a1:
        lo = mid
    else:
        hi = mid
a_end, M_end, fired, e_fire = run(lo)
kept = ICE - fired
print(f"Fire {lo*100:.0f}% of the caught ice -> Mercury reaches {a_end/AU:.3f} AU")
print(f"Ice fired: {fired:.1e} kg; ice left over: {kept:.1e} kg "
      f"(Venus' seas need {WATER_VENUS:.1e} kg = {WATER_VENUS/kept*100:.2f}% of it)")
print(f"Mercury's own crust spent: none (was ~15%); Mercury + stored ice = {M_end:.2e} kg")
print(f"Railgun energy {e_fire:.1e} J; the Lesser Ring captures {e_arr:.1e} J "
      f"({e_arr/e_fire*100:.0f}%); over 1,000 yr the rest is {(e_fire-e_arr)/(1000*YEAR):.1e} W")
print("Storing that spare ice on Mercury would bury it ~700 km deep, so send less instead:")
lo, hi = 0.3 * ICE, ICE
for _ in range(50):
    mid = (lo + hi) / 2
    if run(1.0, mid)[0] < a1:
        lo = mid
    else:
        hi = mid
a_end, M_end, fired, e_fire = run(1.0, hi)
e_catch = e_arr * hi / ICE
print(f"ADOPTED: send {hi:.1e} kg of ice ({hi/ICE*100:.0f}% of Ganymede's + Callisto's), fire all of it")
print(f"  plus the dowry: {WATER_VENUS:.1e} kg more, split for Venus' hydrogen")
print(f"  Mercury ends at {a_end/AU:.3f} AU with its crust intact; railgun energy {e_fire:.1e} J "
      f"({e_fire/(1000*YEAR):.1e} W over 1,000 yr), Lesser Ring recovers ~{e_catch/e_fire*100:.0f}%")
print(f"  {ICE-hi:.1e} kg of ice stays parked at Jupiter as a reserve")
