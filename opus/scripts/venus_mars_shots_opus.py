#!/usr/bin/env python3
"""Search for railgun shots from Venus that HIT MARS while doing useful work.

A good shot must:
  1. push Venus OUTWARD  -> the pellet leaves with a backward (retrograde)
                            component relative to Venus, so Venus recoils forward
  2. brake Mars          -> the pellet arrives moving slower than Mars along its
                            orbit (or even backwards), so catching it pulls Mars
                            sunward

Model: circular, coplanar orbits; Lambert's problem solved with universal
variables (Curtis, "Orbital Mechanics for Engineering Students", alg. 5.2).
Both prograde transfers and RETROGRADE transfers (pellet orbits the Sun
backwards) are searched.

Run:  python3 venus_mars_shots_opus.py
"""
import math

MU = 1.327e11            # km^3/s^2
AU = 1.496e8             # km
R_V, R_M = 0.723 * AU, 1.524 * AU
M_VENUS, M_MARS = 4.87e24, 6.42e23
VESC_VENUS, VESC_MARS = 10.36, 5.03          # km/s
DV_VENUS, DV_MARS = 2.7, 3.1                 # km/s, from orbital_calcs_opus.py
DAY, YEAR = 86400.0, 3.156e7

V_V = math.sqrt(MU / R_V)
V_M = math.sqrt(MU / R_M)
N_V, N_M = V_V / R_V, V_M / R_M              # mean motions (rad/s)
SYNODIC = 2 * math.pi / (N_V - N_M)


# --- Stumpff functions & Lambert solver -------------------------------------
def stumpff_c(z):
    if z > 1e-8:
        return (1 - math.cos(math.sqrt(z))) / z
    if z < -1e-8:
        return (math.cosh(math.sqrt(-z)) - 1) / (-z)
    return 0.5


def stumpff_s(z):
    if z > 1e-8:
        s = math.sqrt(z)
        return (s - math.sin(s)) / s ** 3
    if z < -1e-8:
        s = math.sqrt(-z)
        return (math.sinh(s) - s) / s ** 3
    return 1 / 6


def lambert(r1, r2, tof, prograde=True):
    """Return (v1, v2) heliocentric velocity vectors, or None."""
    r1n, r2n = math.hypot(*r1), math.hypot(*r2)
    cross_z = r1[0] * r2[1] - r1[1] * r2[0]
    dth = math.acos(max(-1, min(1, (r1[0] * r2[0] + r1[1] * r2[1]) / (r1n * r2n))))
    if prograde and cross_z < 0:
        dth = 2 * math.pi - dth
    if not prograde and cross_z >= 0:
        dth = 2 * math.pi - dth
    A = math.sin(dth) * math.sqrt(r1n * r2n / (1 - math.cos(dth)))

    def y(z):
        return r1n + r2n + A * (z * stumpff_s(z) - 1) / math.sqrt(stumpff_c(z))

    def F(z):
        yz = y(z)
        if yz < 0:
            return None
        return (yz / stumpff_c(z)) ** 1.5 * stumpff_s(z) + A * math.sqrt(yz) - math.sqrt(MU) * tof

    lo, hi = -400.0, 4 * math.pi ** 2 - 1e-6
    while F(lo) is None and lo < hi:          # move up until y(z) > 0
        lo += 0.5
    flo, fhi = F(lo), F(hi)
    if flo is None or fhi is None or flo * fhi > 0:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        fm = F(mid)
        if fm is None or fm * flo > 0:
            lo, flo = mid, fm if fm is not None else flo
        else:
            hi = mid
    z = (lo + hi) / 2
    yz = y(z)
    f = 1 - yz / r1n
    g = A * math.sqrt(yz / MU)
    gdot = 1 - yz / r2n
    v1 = ((r2[0] - f * r1[0]) / g, (r2[1] - f * r1[1]) / g)
    v2 = ((gdot * r2[0] - r1[0]) / g, (gdot * r2[1] - r1[1]) / g)
    return v1, v2


# --- evaluate one shot --------------------------------------------------------
def shot(phase_deg, tof_days, prograde):
    """Venus at angle 0 at launch; Mars leads by phase_deg."""
    t = tof_days * DAY
    r1 = (R_V, 0.0)
    th_m = math.radians(phase_deg) + N_M * t
    r2 = (R_M * math.cos(th_m), R_M * math.sin(th_m))
    sol = lambert(r1, r2, t, prograde)
    if sol is None:
        return None
    v1, v2 = sol
    vv = (0.0, V_V)                                       # Venus velocity
    vm = (-V_M * math.sin(th_m), V_M * math.cos(th_m))    # Mars velocity
    dep = (v1[0] - vv[0], v1[1] - vv[1])                  # v_inf leaving Venus
    arr = (v2[0] - vm[0], v2[1] - vm[1])                  # v_inf at Mars
    push = -dep[1]                                        # Venus recoils forward
    t_hat_m = (-math.sin(th_m), math.cos(th_m))
    brake = -(arr[0] * t_hat_m[0] + arr[1] * t_hat_m[1])  # Mars slowed
    vinf_dep, vinf_arr = math.hypot(*dep), math.hypot(*arr)
    return dict(
        phase=phase_deg, tof=tof_days, dir="pro" if prograde else "RETRO",
        push=push, brake=brake,
        muzzle=math.hypot(vinf_dep, VESC_VENUS),
        arrive=vinf_arr,
        impact=math.hypot(vinf_arr, VESC_MARS),
    )


def main():
    print(f"Venus {V_V:.1f} km/s, Mars {V_M:.1f} km/s, "
          f"Venus-Mars synodic period {SYNODIC/DAY:.0f} days")
    print(f"Momentum budget: Venus needs {M_VENUS*DV_VENUS*1e3:.1e} kg m/s, "
          f"Mars needs {M_MARS*DV_MARS*1e3:.1e} kg m/s "
          f"({M_VENUS*DV_VENUS/(M_MARS*DV_MARS):.1f}x more for Venus)\n")

    shots = []
    for phase in range(0, 360, 5):
        for tof in list(range(20, 120, 5)) + list(range(120, 700, 20)):
            for pro in (True, False):
                s = shot(phase, tof, pro)
                if s and s["push"] > 0 and s["brake"] > 0 and s["muzzle"] < 120:
                    shots.append(s)

    # --- can we fire all the time? -----------------------------------------
    phases_ok = sorted({s["phase"] for s in shots})
    print(f"Phases with at least one good shot: {len(phases_ok)}/72 "
          f"-> {'fire continuously' if len(phases_ok)==72 else 'launch windows only'}\n")

    # --- the cheapest good shot at each phase, every 30 degrees ------------
    print("Cheapest dual-purpose shot by phase (Mars ahead of Venus by phase):")
    print(f"{'phase':>5} {'dir':>5} {'days':>5} {'muzzle':>7} {'Venus push':>10} "
          f"{'Mars brake':>10} {'impact':>7}  (km/s)")
    for ph in range(0, 360, 30):
        cand = [s for s in shots if s["phase"] == ph]
        if not cand:
            print(f"{ph:5d}   -- no good shot --")
            continue
        s = min(cand, key=lambda s: s["muzzle"])
        print(f"{ph:5d} {s['dir']:>5} {s['tof']:5.0f} {s['muzzle']:7.1f} "
              f"{s['push']:10.1f} {s['brake']:10.1f} {s['impact']:7.1f}")

    # --- tradeoff: muzzle speed vs. Venus push per kg ---------------------
    print("\nBest Venus push achievable for a given muzzle-speed limit:")
    print(f"{'max muzzle':>10} {'push':>6} {'brake':>6} {'impact':>7} {'dir':>5} "
          f"{'mass to move Venus':>19} {'= Mars masses':>13}")
    for cap in (30, 40, 50, 60, 80, 100, 120):
        cand = [s for s in shots if s["muzzle"] <= cap]
        if not cand:
            print(f"{cap:10d}  none")
            continue
        s = max(cand, key=lambda s: s["push"])
        m_needed = M_VENUS * DV_VENUS / s["push"]
        print(f"{cap:10d} {s['push']:6.1f} {s['brake']:6.1f} {s['impact']:7.1f} "
              f"{s['dir']:>5} {m_needed:19.1e} {m_needed/M_MARS:13.2f}")

    # --- the thermal problem -------------------------------------------------
    print("\nTHE HEAT PROBLEM (if pellets strike Mars' surface):")
    mars_area = 4 * math.pi * 3390e3 ** 2
    sun_on_mars = 1361 / 1.524 ** 2 / 4     # global-average sunlight, W/m^2
    for label, mass, v in [("Mars-only job (3.2e23 kg @ 10 km/s)", 3.2e23, 10),
                           ("Venus job (2e23 kg @ 30 km/s)", 2.0e23, 30),
                           ("Just lowering mass gently (3.2e23 kg, 5 km/s)", 3.2e23, 5.03)]:
        E = 0.5 * mass * (v * 1e3) ** 2
        for yrs in (1e4, 1e6, 1e7):
            flux = E / (yrs * YEAR) / mars_area
            print(f"  {label:46s} over {yrs:8.0e} yr: "
                  f"{flux:9.1f} W/m^2 = {flux/sun_on_mars:8.2f}x Mars sunlight")

    # --- guidance ------------------------------------------------------------
    print("\nAIMING: miss distance at Mars per 1 mm/s muzzle error (unguided):")
    for tof in (60, 200, 400):
        print(f"  {tof:3d}-day flight: ~{1e-6 * tof * DAY:.0f} km")
    print(f"  Mars radius 3390 km; a catcher ~1 km -> needs mid-course guidance")


if __name__ == "__main__":
    main()
