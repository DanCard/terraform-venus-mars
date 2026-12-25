#!/usr/bin/env python3
"""Exact 2D orbital mechanics check: Can a mass accelerator on Ganymede
push Ganymede out of Jupiter's orbit toward Mars WHILE ALSO sending the
accelerated propellant slugs to Mars?

Run:  python3 neon/scripts/ganymede_mass_driver_check_neon.py
"""
import math

G = 6.67430e-11
AU = 1.495978707e11
YEAR = 3.15576e7
MU_SUN = 1.3271244e20
M_JUP = 1.89813e27
MU_J = G * M_JUP
A_JUP = 5.2044 * AU
V_JUP = math.sqrt(MU_SUN / A_JUP)

A_MARS = 1.52368 * AU
V_MARS = math.sqrt(MU_SUN / A_MARS)

M_GAN = 1.4819e23
R_GAN = 2.6341e6
A_GAN_J = 1.0704e9
V_ORB_GAN = math.sqrt(MU_J / A_GAN_J)
V_ESC_GAN = math.sqrt(2 * G * M_GAN / R_GAN)
V_ESC_J_GAN = math.sqrt(2 * MU_J / A_GAN_J)

# Coordinate convention around Jupiter (at heliocentric angle 0, on +x axis):
#   +x (0 deg)   = radially AWAY from Sun
#   +y (90 deg)  = PROGRADE along Jupiter's heliocentric orbit (v_Jup = +13.06 km/s along +y)
#   -x (180 deg) = radially TOWARD Sun
#   -y (270 deg) = RETROGRADE against Jupiter's heliocentric orbit
# Ganymede orbits Jupiter counter-clockwise (prograde).

def helio_perihelion(vx_inf, vy_inf):
    """Given hyperbolic excess velocity (vx_inf, vy_inf) leaving Jupiter at r = A_JUP along +x,
    compute heliocentric orbit (q, Q, e, crosses_mars, v_rel_mars)."""
    vr = vx_inf
    vt = V_JUP + vy_inf
    v2 = vr * vr + vt * vt
    eps = 0.5 * v2 - MU_SUN / A_JUP
    h = A_JUP * vt
    if eps >= 0:
        return None  # escapes Sun
    a = -MU_SUN / (2 * eps)
    e = math.sqrt(max(0.0, 1.0 + 2 * eps * h * h / (MU_SUN ** 2)))
    q = a * (1 - e)
    Q = a * (1 + e)
    crosses = q <= A_MARS <= Q
    v_rel = None
    dv_t = None
    if crosses:
        vt_m = h / A_MARS
        v_m2 = 2 * (eps + MU_SUN / A_MARS)
        vr_m = math.sqrt(max(0.0, v_m2 - vt_m * vt_m))
        v_rel = math.hypot(vt_m - V_MARS, vr_m)
        dv_t = vt_m - V_MARS
    return {"a_au": a / AU, "e": e, "q_au": q / AU, "Q_au": Q / AU,
            "crosses": crosses, "v_rel": v_rel, "dv_t": dv_t}


def slug_escape_from_orbit(phi_deg, v_gan_speed, v_inf_muzzle):
    """Ganymede is at angle phi_deg around Jupiter (radius A_GAN_J), moving CCW at v_gan_speed
    (tangential to circle/periapsis, direction phi_deg + 90).
    Mass driver fires BACKWARD (direction phi_deg - 90) at asymptotic speed v_inf_muzzle
    relative to Ganymede (so actual muzzle speed = hypot(v_inf_muzzle, V_ESC_GAN)).
    Returns slug's hyperbolic escape around Jupiter & resulting heliocentric orbit."""
    # Slug velocity around Jupiter at r = A_GAN_J:
    # Tangential velocity = v_gan_speed - v_inf_muzzle (if negative -> clockwise around Jupiter!)
    vt_slug = v_gan_speed - v_inf_muzzle
    v_slug = abs(vt_slug)
    if v_slug <= V_ESC_J_GAN:
        return None  # slug stays bound to Jupiter!
    v_inf_j = math.sqrt(v_slug ** 2 - V_ESC_J_GAN ** 2)
    e_j = 1.0 + A_GAN_J * (v_inf_j ** 2) / MU_J
    theta_inf = math.degrees(math.acos(-1.0 / e_j))
    # Since vt_slug < 0, slug orbits CLOCKWISE (decreasing phi) from periapsis at phi_deg!
    sign = 1.0 if vt_slug > 0 else -1.0
    dir_deg = (phi_deg + sign * theta_inf) % 360.0
    vx_inf = v_inf_j * math.cos(math.radians(dir_deg))
    vy_inf = v_inf_j * math.sin(math.radians(dir_deg))
    helio = helio_perihelion(vx_inf, vy_inf)
    return {
        "v_muzzle": math.hypot(v_inf_muzzle, V_ESC_GAN),
        "v_inf_j": v_inf_j,
        "theta_inf": theta_inf,
        "dir_deg": dir_deg,
        "helio": helio,
    }


print("=== CHECK 1: Firing backward during Jupiter orbital-pumping burns ===")
print("When Ganymede is at angle phi around Jupiter, firing backward pushes Ganymede")
print("CCW (prograde around Jupiter -> raises Ganymede's orbit toward escape!).")
print("Which angles phi send the FIRED SLUGS straight onto Mars-crossing orbits?\n")

print(f"{'phi_deg':>8} {'v_muzzle':>9} {'v_inf_J':>8} {'exit_dir':>9} {'q_helio':>8} {'Q_helio':>8} {'Mars?':>6} {'v_rel@M':>8} {'dv_t@M':>8}")
for phi_deg in range(0, 360, 15):
    best = None
    for v_e_kms in range(25, 46):
        res = slug_escape_from_orbit(phi_deg, V_ORB_GAN, v_e_kms * 1e3)
        if res and res["helio"] and res["helio"]["crosses"]:
            # Prefer slugs with perihelion near Mars (0.8 - 1.52 AU) and lowest muzzle speed
            if 0.6 <= res["helio"]["q_au"] <= 1.524:
                best = res
                break
    if best:
        h = best["helio"]
        print(f"{phi_deg:>7d}° {best['v_muzzle']/1e3:>7.1f}ks {best['v_inf_j']/1e3:>6.2f}ks "
              f"{best['dir_deg']:>8.1f}° {h['q_au']:>7.2f}AU {h['Q_au']:>7.2f}AU "
              f"{'YES':>6} {h['v_rel']/1e3:>6.1f}ks {h['dv_t']/1e3:>+6.1f}ks")
    else:
        print(f"{phi_deg:>7d}°       --       --        --       --       --     no       --       --")

print("\n=== CHECK 2: Exact Jupiter-Escape Phase Matching! ===")
print("Wait: if Ganymede fires at phi_p, its apojove grows at phi_p + 180 deg.")
print("When Ganymede finally reaches escape (v_inf = 4.27 km/s, e = 1.154, theta_inf = 150.1 deg),")
print("what periapsis angle phi_p sends GANYMEDE to Mars (q = 1.524 AU), and where do")
print("the slugs go at THAT exact periapsis angle?\n")

# Ganymede wants to exit Jupiter at dir_G = 270 deg (pure retrograde) -> phi_p = 270 - 150.1 = 119.9 deg!
# Wait: what if Ganymede exits at a slightly different angle (non-tangential escape from Jupiter
# still hits Mars with slightly higher v_inf_j)? Let's sweep phi_p from 0 to 180 deg!
print(f"{'phi_p':>6} {'G_v_inf':>8} {'G_dir':>7} {'G_q_AU':>7} | {'Slug_v_muz':>10} {'S_dir':>7} {'S_q_AU':>7} {'S_v_rel@M':>10}")
for phi_p in range(0, 130, 10):
    # Find minimum v_inf_J for Ganymede leaving from periapsis phi_p to reach q <= 1.524 AU
    g_hit = None
    for vj_10 in range(42, 130):
        vj = vj_10 * 100.0
        ej = 1.0 + A_GAN_J * vj ** 2 / MU_J
        th = math.degrees(math.acos(-1.0 / ej))
        g_dir = (phi_p + th) % 360.0
        h_g = helio_perihelion(vj * math.cos(math.radians(g_dir)),
                               vj * math.sin(math.radians(g_dir)))
        if h_g and h_g["q_au"] <= 1.524:
            g_hit = (vj, g_dir, h_g)
            break
    # Now check if slugs fired backward at THAT SAME phi_p (when Ganymede is moving at v_orb -> v_esc) hit Mars!
    s_hit = None
    for v_e_kms in range(25, 50):
        # Test at average Ganymede periapsis speed ~ 13.0 km/s (midway from circular 10.88 to escape 15.97)
        s = slug_escape_from_orbit(phi_p, 13.0e3, v_e_kms * 1e3)
        if s and s["helio"] and 0.3 <= s["helio"]["q_au"] <= 1.524:
            s_hit = s
            break
    g_str = f"{g_hit[0]/1e3:6.2f}ks {g_hit[1]:6.1f}° {g_hit[2]['q_au']:6.2f}" if g_hit else "   no Mars hit     "
    s_str = (f"{s_hit['v_muzzle']/1e3:8.1f}ks {s_hit['dir_deg']:6.1f}° "
             f"{s_hit['helio']['q_au']:6.2f} {s_hit['helio']['v_rel']/1e3:8.1f}ks") if s_hit else "         no Mars hit"
    print(f"{phi_p:>5d}° {g_str} | {s_str}")

print("\n=== CHECK 3: What about Stage 2 — Braking Ganymede during Heliocentric Spiral to Mars? ===")
print("Wait: once Ganymede escapes Jupiter and approaches Mars on a Hohmann/elliptical transfer,")
print("Ganymede arrives +5.88 km/s FASTER than Mars. To BRAKE Ganymede into Mars capture,")
print("the mass accelerator fires FORWARD along Ganymede's velocity — DIRECTLY AT MARS!")
print("Wait: check where a slug fired FORWARD at +15..+30 km/s goes when Ganymede is near Mars!")
print("  - If fired too early (far from Mars, >0.5 AU away), a +20 km/s forward slug goes onto a")
print("    hyperbolic/high-Q heliocentric orbit and misses Mars unless aimed at the exact intercept point!")
print("  - If fired DURING THE FINAL APPROACH (last few weeks/months before Mars, aimed straight")
print("    into Mars's gravity well / Ring catchers!), 100% of the braking slugs hit Mars directly!")
print("  - Wait: what about during the JUPITER ESCAPE phase? Let's check exact phi_p = 40..90 deg above!")
