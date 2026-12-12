#!/usr/bin/env python3
"""The Hammer's Gambit: what can one mistimed Titan pass do to Mercury, Venus's moon?

Titan passes Venus at 20 Venus radii (~121,000 km), inside Mercury's orbit (~300,000 km).
Normally each pass is timed to stay far from Mercury. Here: what if it isn't?

Run:  python3 gambit_opus.py
"""
import math

G = 6.674e-11
M_V, R_V = 4.87e24, 6.052e6
MU_V = G * M_V
M_T, R_T = 1.35e23, 2.575e6            # Titan
M_M, R_M = 3.30e23 * 0.85, 2.44e6      # Mercury after the Forge
A_M = 3.0e8                            # Mercury's orbit around Venus
L1 = 1.0e9                             # shade at Venus-Sun L1 (~1 million km)
VINF = 11.4e3                          # Titan's arrival speed at Venus (venus_fast_opus.py)
RP = 20 * R_V                          # adopted pass distance


def hr(t):
    print(f"\n=== {t} " + "=" * (70 - len(t)))


v_circ = math.sqrt(MU_V / A_M)
v_titan = math.sqrt(VINF ** 2 + 2 * MU_V / A_M)   # Titan's speed at Mercury's distance
v_rel = v_titan                                     # order of magnitude: Mercury moves only ~1 km/s

hr("1. Mercury's orbit around Venus")
print(f"Mercury at {A_M/1e3:,.0f} km: orbital speed {v_circ:,.0f} m/s, "
      f"period {2*math.pi*A_M/v_circ/86400:.1f} days")
print(f"Titan crosses Mercury's orbit at ~{v_rel/1e3:.1f} km/s relative")

hr("2. The kick from a close Titan encounter (impulse approximation)")
contact = R_T + R_M
for b in (100e6, 50e6, 20e6, 10e6):
    dv = 2 * G * M_T / (b * v_rel)
    print(f"  Titan passes {b/1e3:7,.0f} km from Mercury: kick ~{dv:4.0f} m/s "
          f"({dv/v_circ*100:4.1f}% of Mercury's orbital speed)")
print(f"  (surfaces touch at {contact/1e3:,.0f} km; tides tear at a few times that)")
print("  Normal passes stay far away: a few m/s, trimmed out by Mercury's railguns.")


def peri_apo_after(dv_tangential):
    """Mercury at A_M, speed changed tangentially by dv: return periapsis, apoapsis."""
    v = v_circ + dv_tangential
    a = 1 / (2 / A_M - v ** 2 / MU_V)
    if a <= 0:
        return None, None
    other = 2 * a - A_M
    return min(A_M, other), max(A_M, other)


hr("3. How big a kick does each disaster need?")
# grazing Venus: periapsis at Venus's surface
a_g = (A_M + R_V) / 2
dv_graze = v_circ - math.sqrt(MU_V * (2 / A_M - 1 / a_g))
a_s = (A_M + L1) / 2
dv_shade = math.sqrt(MU_V * (2 / A_M - 1 / a_s)) - v_circ
dv_escape = (math.sqrt(2) - 1) * v_circ
print(f"  Drop Mercury onto a grazing path at Venus (the Hammer's dream): {dv_graze:5.0f} m/s backward")
print(f"  Swing Mercury out to the shade's distance (~1 million km):      {dv_shade:5.0f} m/s forward")
print(f"  Free Mercury from Venus entirely:                               {dv_escape:5.0f} m/s forward")

hr("4. The realistic Gambit: an eccentric Mercury")
for b in (50e6, 20e6, 10e6):
    dv = 2 * G * M_T / (b * v_rel)                  # worst case: all of it backward
    p, a = peri_apo_after(-dv)
    tide_now = 9.0                                  # x the Moon's tide on Earth, at 300,000 km
    tide_p = tide_now * (A_M / p) ** 3
    print(f"  Titan at {b/1e3:6,.0f} km, kick {dv:4.0f} m/s: Mercury swings in to {p/1e3:7,.0f} km; "
          f"tides there {tide_p:4.0f}x the Moon's (now {tide_now:.0f}x)")
print("\nVerdict: one close pass can't drop Mercury on Venus (that needs ~800 m/s).")
print("It can make Mercury's orbit eccentric: tides several times worse every 21-day orbit,")
print("until the Forgers' railguns spend years circularising it again.")
print("Done with Titan's own Shepherd Tides on the same night, the coasts take both.")
