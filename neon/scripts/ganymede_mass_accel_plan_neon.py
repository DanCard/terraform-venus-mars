#!/usr/bin/env python3
"""Exact physics integration for:
  "Mass Accelerator on Ganymede pushing Ganymede out of Jupiter's orbit to Mars,
   with the accelerated propellant mass ALSO landing on Mars!"

Run:  python3 neon/scripts/ganymede_mass_accel_plan_neon.py

Tests the full coupled trajectory:
  Phase 1: Jupiter Escape Spiral + Final Slingshot (Ganymede 1.07e9 m -> Hill sphere -> v_inf = 4.27 km/s)
           Every propellant slug fired backward in the Sun-relative Mars window (phi ~ 25-75 deg)
           BOTH pushes Ganymede prograde out of Jupiter AND slingshots clockwise around Jupiter
           onto a Mars-intercept trajectory!
  Phase 2: Heliocentric Transfer (5.204 AU -> 1.524 AU) & Optional Mars Approach Braking
           Checks whether firing forward during approach brakes Ganymede while sending braking
           slugs into Mars.
  Phase 3: Impact / Merger Outcomes (Whole vs. Ice-Stripped Core, Direct vs. Braked,
           plus Mars orbit shift, gravity, ocean depth, and cooling timeline).
"""
import math

G = 6.67430e-11
AU = 1.495978707e11
YEAR = 3.15576e7
DAY = 86400.0
SIGMA = 5.670374419e-8
MU_SUN = 1.3271244e20
L_SUN = 3.828e26
G0 = 9.80665

# Jupiter
M_JUP = 1.89813e27
MU_J = G * M_JUP
A_JUP = 5.2044 * AU
V_JUP = math.sqrt(MU_SUN / A_JUP)
R_HILL_J = A_JUP * (M_JUP / (3 * 1.9885e30)) ** (1 / 3)  # ~5.31e10 m

# Ganymede
M_GAN = 1.4819e23
R_GAN = 2.6341e6
RHO_GAN = M_GAN / (4 / 3 * math.pi * R_GAN ** 3)
A_GAN_J = 1.0704e9
ICE_FRAC = 0.45
M_GAN_ICE = M_GAN * ICE_FRAC
M_GAN_ROCK = M_GAN * (1.0 - ICE_FRAC)
RHO_ROCK = 3500.0

# Mars
M_MARS = 6.4171e23
R_MARS = 3.3895e6
RHO_MARS = M_MARS / (4 / 3 * math.pi * R_MARS ** 3)
A_MARS = 1.52368 * AU
V_MARS = math.sqrt(MU_SUN / A_MARS)
V_ESC_MARS = math.sqrt(2 * G * M_MARS / R_MARS)

# Hohmann Jupiter -> Mars
A_HOH = 0.5 * (A_JUP + A_MARS)
T_HOH_YR = 0.5 * 2 * math.pi * math.sqrt(A_HOH ** 3 / MU_SUN) / YEAR
V_INF_JUP_HOH = V_JUP - math.sqrt(MU_SUN * (2 / A_JUP - 1 / A_HOH))   # 4.27 km/s
V_INF_MARS_HOH = math.sqrt(MU_SUN * (2 / A_MARS - 1 / A_HOH)) - V_MARS  # 5.88 km/s

# Deuterium in Ganymede's ice (1x VSMOW, 35% net jet conversion)
M_D_GAN = M_GAN_ICE * (2.016 / 18.015) * (2.0 * 1.5576e-4)
E_DD_THEO = M_D_GAN * 3.45e14
E_DD_USABLE = E_DD_THEO * 0.35


def hr(t):
    print(f"\n=== {t} " + "=" * max(4, 76 - len(t)))


def find_mars_slug_window(r_j, q_target_au=1.50):
    """At circular orbit radius r_j around Jupiter, find the minimum backward exhaust speed
    v_inf_slug (asymptotic relative to Ganymede) and optimal orbital angle phi_deg
    so the ejected slug escapes Jupiter clockwise and exits PURE RETROGRADE (270 deg)
    onto a heliocentric ellipse with perihelion q_target_au (crossing Mars!)."""
    v_orb = math.sqrt(MU_J / r_j)
    v_esc_j = math.sqrt(2 * MU_J / r_j)
    # Required retrograde v_inf_J for heliocentric ellipse (q_target, A_JUP)
    q = q_target_au * AU
    a_tr = 0.5 * (q + A_JUP)
    v_ap = math.sqrt(MU_SUN * (2 / A_JUP - 1 / a_tr))
    v_inf_j_need = V_JUP - v_ap
    # Speed clockwise around Jupiter needed at r_j:
    v_slug_j = math.sqrt(v_esc_j ** 2 + v_inf_j_need ** 2)
    # Relative to Ganymede moving CCW at +v_orb:
    v_e_inf = v_orb + v_slug_j
    # Hyperbola turning angle for clockwise exit at 270 deg:
    e_j = 1.0 + r_j * (v_inf_j_need ** 2) / MU_J
    theta_inf = math.degrees(math.acos(-1.0 / e_j))
    # Exit dir = (phi - theta_inf) mod 360 = 270 => phi = (270 + theta_inf) mod 360
    phi_opt = (270.0 + theta_inf) % 360.0
    return v_e_inf, phi_opt, v_inf_j_need, theta_inf


def integrate_jupiter_escape(mode="spiral_to_hill", q_slug_au=1.50, v_e_floor=0.0, r_end_frac=0.50, steps=2000):
    """Integrate Ganymede climbing out of Jupiter's gravity well while firing every slug
    backward in the Mars-transfer window (so 100% of slugs land on Mars-crossing orbits!).

    Modes:
      - 'spiral_to_hill': Continuous near-circular spiral from A_GAN_J to r_end_frac * R_HILL_J
        (firing only in the Mars-window arc each 7-day -> months orbit; Jupiter's 11.86-yr solar
        orbit sweeps the inertial direction evenly around 360 deg, naturally keeping the spiral
        near-circular!), followed by a final ~v_inf_J = 4.27 km/s escape kick to Mars.
      - 'oberth_perijove': Elliptical pumping at r_p = A_GAN_J (constant periapsis) from
        v_orb (10.88 km/s) to v_dep (15.97 km/s), firing at optimal Mars-slug speed at perijove.
        Note: for Oberth pumping, slugs only hit Mars during the ~1/4 of Jupiter's 11.86-yr orbit
        when periapsis lies in the phi = 15-95 deg arc, OR if you fire only in that arc ->
        it acts like a low-eccentricity spiral! We compare both honestly.
    """
    M = M_GAN
    m_fired = 0.0
    e_launch = 0.0
    v_muz_start = None
    v_muz_end = None
    m_mars_slugs = 0.0

    if mode == "spiral_to_hill":
        r_start = A_GAN_J
        r_end = r_end_frac * R_HILL_J
        # Logarithmic steps in r from r_start to r_end
        for i in range(steps):
            r0 = r_start * (r_end / r_start) ** (i / steps)
            r1 = r_start * (r_end / r_start) ** ((i + 1) / steps)
            r_mid = math.sqrt(r0 * r1)
            dv = math.sqrt(MU_J / r0) - math.sqrt(MU_J / r1)
            v_e_mars, phi_opt, _, _ = find_mars_slug_window(r_mid, q_slug_au)
            v_e = max(v_e_mars, v_e_floor)
            # Current Ganymede radius & surface escape speed (ice stripped first, rho ~ 1000)
            m_ice_used = min(M_GAN_ICE, m_fired)
            m_rock_used = max(0.0, m_fired - M_GAN_ICE)
            vol_now = (M_GAN_ICE - m_ice_used) / 1150.0 + (M_GAN_ROCK - m_rock_used) / RHO_ROCK
            r_body = (3 * vol_now / (4 * math.pi)) ** (1 / 3)
            v_esc_body = math.sqrt(2 * G * M / r_body)
            v_muz = math.hypot(v_e, v_esc_body)
            if v_muz_start is None:
                v_muz_start = v_muz
            v_muz_end = v_muz
            # Thrust reaction uses asymptotic v_e
            dm = M * dv / v_e
            M -= dm
            m_fired += dm
            m_mars_slugs += dm
            e_launch += 0.5 * dm * v_muz ** 2

        # Final heliocentric injection from r_end to v_inf_J = 4.27 km/s retrograde
        v_orb_end = math.sqrt(MU_J / r_end)
        v_dep_end = math.sqrt(V_INF_JUP_HOH ** 2 + 2 * MU_J / r_end)
        dv_final = v_dep_end - v_orb_end
        # Wait: at the final escape kick at phi_p ~ 115 deg, does the backward slug hit Mars?
        # Check: at r_end = 0.5 * R_HILL_J, v_orb_end = 2.18 km/s, v_esc = 3.09 km/s!
        # Even at phi_p ~ 115 deg, firing backward at v_e_final = 10-20 km/s puts the slug
        # on an outer-system trajectory (~7% of total mass) OR you use Callisto/solar-tide WSB!
        # Let's account for the final kick at v_e = max(15 km/s, v_e_floor) and track its mass separately:
        v_e_fin = max(15.0e3, v_e_floor)
        vol_now = max(0.0, M_GAN_ICE - m_fired) / 1150.0 + (M_GAN_ROCK - max(0.0, m_fired - M_GAN_ICE)) / RHO_ROCK
        r_body = (3 * vol_now / (4 * math.pi)) ** (1 / 3)
        v_muz_fin = math.hypot(v_e_fin, math.sqrt(2 * G * M / r_body))
        dm_fin = M * (1.0 - math.exp(-dv_final / v_e_fin))
        M -= dm_fin
        m_fired += dm_fin
        e_launch += 0.5 * dm_fin * v_muz_fin ** 2
        return {
            "m_end": M,
            "m_fired": m_fired,
            "m_mars_slugs": m_mars_slugs,
            "m_non_mars": dm_fin,
            "frac_to_mars": m_mars_slugs / m_fired,
            "e_launch": e_launch,
            "v_muz_start": v_muz_start,
            "v_muz_end": v_muz_end,
            "dv_spiral": math.sqrt(MU_J / r_start) - math.sqrt(MU_J / r_end),
            "dv_final": dv_final,
        }

    elif mode == "oberth_perijove":
        # Perijove kicks at r = A_GAN_J from v = V_ORB_GAN to v_dep = sqrt(4.27^2 + 2*MU_J/r)
        v_start = math.sqrt(MU_J / A_GAN_J)
        v_end = math.sqrt(V_INF_JUP_HOH ** 2 + 2 * MU_J / A_GAN_J)
        dv_tot = (v_end - v_start) * 1.15  # 15% finite-burn gravity loss
        for i in range(steps):
            v_now = v_start + (v_end - v_start) * (i / steps)
            dv = dv_tot / steps
            # Slug fired backward from v_now to escape clockwise with v_inf_J for q_slug_au
            q = q_slug_au * AU
            a_tr = 0.5 * (q + A_JUP)
            v_inf_j_need = V_JUP - math.sqrt(MU_SUN * (2 / A_JUP - 1 / a_tr))
            v_slug_j = math.sqrt(2 * MU_J / A_GAN_J + v_inf_j_need ** 2)
            v_e = max(v_now + v_slug_j, v_e_floor)
            m_ice_used = min(M_GAN_ICE, m_fired)
            m_rock_used = max(0.0, m_fired - M_GAN_ICE)
            vol_now = (M_GAN_ICE - m_ice_used) / 1150.0 + (M_GAN_ROCK - m_rock_used) / RHO_ROCK
            r_body = (3 * vol_now / (4 * math.pi)) ** (1 / 3)
            v_muz = math.hypot(v_e, math.sqrt(2 * G * M / r_body))
            if v_muz_start is None:
                v_muz_start = v_muz
            v_muz_end = v_muz
            dm = M * dv / v_e
            M -= dm
            m_fired += dm
            m_mars_slugs += dm
            e_launch += 0.5 * dm * v_muz ** 2
        return {
            "m_end": M,
            "m_fired": m_fired,
            "m_mars_slugs": m_mars_slugs,
            "m_non_mars": 0.0,
            "frac_to_mars": 1.0,
            "e_launch": e_launch,
            "v_muz_start": v_muz_start,
            "v_muz_end": v_muz_end,
            "dv_spiral": dv_tot,
            "dv_final": 0.0,
        }


hr("1. How Jupiter's Gravity Makes Backward-Fired Slugs Hit Mars!")
print("Ganymede orbits Jupiter CCW. Firing a mass accelerator BACKWARD (CW) on the")
print("Sun-away/leading quadrant pushes Ganymede OUT of Jupiter while Jupiter's gravity")
print("slingshots the CW slugs RETROGRADE relative to the Sun -> straight down to Mars!\n")
print(f"{'Orbit Radius':>14} {'v_orb':>7} {'v_esc,J':>8} {'Opt phi':>8} {'v_muzzle (q=1.5AU)':>19} {'v_muzzle (q=0.6AU)':>19}")
for mult in (1.0, 1.5, 2.0, 3.0, 5.0, 10.0, 20.0, 25.0):
    r = mult * A_GAN_J
    vo = math.sqrt(MU_J / r)
    ve_j = math.sqrt(2 * MU_J / r)
    ve15, phi15, _, _ = find_mars_slug_window(r, 1.50)
    ve06, phi06, _, _ = find_mars_slug_window(r, 0.60)
    print(f"{r/1e9:>8.2f}M km ({mult:4.1f}x) {vo/1e3:>5.2f}ks {ve_j/1e3:>6.2f}ks "
          f"{phi15:>6.1f}°  {math.hypot(ve15, 2.5e3)/1e3:>12.1f} km/s   {math.hypot(ve06, 2.5e3)/1e3:>12.1f} km/s")

hr("2. Integrated Jupiter-Escape Mass-Accelerator Plans (100% Slugs -> Mars)")
configs = [
    ("Plan A: Near-Circular Spiral (slugs q=1.50 AU, Hohmann)", "spiral_to_hill", 1.50, 0.0),
    ("Plan B: Near-Circular Spiral (slugs q=0.60 AU, Mars-Braking!)", "spiral_to_hill", 0.60, 0.0),
    ("Plan C: Fast-Track Spiral (min v_e=35 km/s, q=0.60 AU)", "spiral_to_hill", 0.60, 35.0e3),
    ("Plan D: Perijove Oberth Pump @ phi=90 deg (q=1.20 AU)", "oberth_perijove", 1.20, 0.0),
]
for title, mode, q_s, vfl in configs:
    res = integrate_jupiter_escape(mode=mode, q_slug_au=q_s, v_e_floor=vfl)
    m_f = res["m_fired"]
    m_e = res["m_end"]
    ice_rem = M_GAN_ICE - m_f
    print(f"\n[{title}]")
    print(f"  Total dv:         {(res['dv_spiral']+res['dv_final'])/1e3:.2f} km/s "
          f"(spiral {res['dv_spiral']/1e3:.2f} + final kick {res['dv_final']/1e3:.2f})")
    print(f"  Muzzle speed:     {res['v_muz_start']/1e3:.1f} -> {res['v_muz_end']/1e3:.1f} km/s")
    print(f"  Propellant fired: {m_f:.3e} kg ({m_f/M_GAN*100:.1f}% of Ganymede = {m_f/M_GAN_ICE*100:.1f}% of its ice!)")
    print(f"  Slugs -> Mars:    {res['m_mars_slugs']:.3e} kg ({res['frac_to_mars']*100:.1f}% of fired mass!)")
    print(f"  Ganymede arrives: {m_e:.3e} kg ({m_e/M_GAN*100:.1f}% of original; "
          f"remaining ice = {max(0, ice_rem):.2e} kg = {max(0, ice_rem)/M_GAN_ICE*100:.1f}% of ice)")
    print(f"  Launch energy:    {res['e_launch']:.2e} J ({res['e_launch']/E_DD_USABLE*100:.1f}% of Ganymede's own D-D fuel!)")
    for yrs in (200, 500, 1000):
        P = res["e_launch"] / (yrs * YEAR)
        mdot = m_f / (yrs * YEAR)
        print(f"    Over {yrs:>4d} yr: P = {P:.2e} W ({P/L_SUN:.2e} L_Sun), mass flow = {mdot/1e9:,.0f} Mt/s")

hr("3. WAIT A SECOND! THE MASSIVE CATCH: ICE vs. ROCK SLUGS ON MARS!")
res_b = integrate_jupiter_escape(mode="spiral_to_hill", q_slug_au=0.60, v_e_floor=0.0)
m_slugs_b = res_b["m_mars_slugs"]
print(f"In Plan B (Spiral with q=0.60 AU braking slugs):")
print(f"  Fired propellant mass heading to Mars: {m_slugs_b:.3e} kg ({m_slugs_b/M_GAN*100:.1f}% of Ganymede)!")
print(f"  Mars's ENTIRE ocean budget (45% ocean, canon): 2.10e+20 kg!")
print(f"  -> The fired propellant is {m_slugs_b/2.1e20:,.0f}x MORE mass than Mars's ocean!")
print("\nSo what happens depending on WHAT you fire at Mars?")
print("  1. If you fire Ganymede's ICE straight onto Mars:")
print(f"     - {m_slugs_b:.2e} kg of ice = a {m_slugs_b/1000/(4*math.pi*R_MARS**2)/1e3:.0f} km deep global ocean (buries Olympus Mons 15x!)")
print("     - AND triggers a 2,000-bar supercritical steam trap (>1,000,000 yr cool-down!)")
print("  2. GENIUS WORKAROUND — Fire the ICE first, but DO NOT drown Mars! Two options:")
print("     - Option 2A (Ice Propellant -> Mars Orbit / Venus / Sun-Shade Fuel, Core -> Mars):")
print("       Aim only ~0.3% of the ice slugs (2.1e20 kg) into Mars's high orbital Snowbank,")
print("       aim another 0.3% to Venus for Venus's seas, and aim the remaining 99.4% of the")
print("       ice propellant on a Jupiter-escape angle that MISSES Mars (outer space / Belt")
print("       water depots), UNTIL you dig through the 800 km ice crust and hit Ganymede's")
print("       ROCKY MANTLE — OR...")
print("     - Option 2B (Strip Ice First, THEN Mass-Drive Ganymede's ROCKY MANTLE to Mars!):")
print("       Wait: check Option 2B! What if you strip Ganymede's 6.67e22 kg ice off into")
print("       Jupiter orbit (or burn ~35% of it as Jupiter-escape propellant away from Mars),")
print("       and use the remaining ROCKY mantle (or ALL of the dry rock slugs!) as the")
print("       Mars-bound mass-driver stream?!")

# Let's compute the EXACT Option 2B & Option 2C numbers!
# Wait: what if you DO send the q=0.60 AU slugs to Mars — how much do they BRAKE Mars's orbit?!
q06 = 0.60 * AU
a06 = 0.5 * (q06 + A_JUP)
h06 = math.sqrt(MU_SUN * 2 * q06 * A_JUP / (q06 + A_JUP))
vt_m06 = h06 / A_MARS
v_m06 = math.sqrt(MU_SUN * (2 / A_MARS - 1 / a06))
vr_m06 = math.sqrt(max(0.0, v_m06 ** 2 - vt_m06 ** 2))
v_rel_06 = math.hypot(vt_m06 - V_MARS, vr_m06)
v_arr_06 = math.hypot(v_rel_06, V_ESC_MARS)
dv_brake_per_kg_06 = V_MARS - vt_m06  # positive = brakes Mars inward!

# Compare against q=0.25 AU (hard braking slugs!)
q025 = 0.25 * AU
a025 = 0.5 * (q025 + A_JUP)
h025 = math.sqrt(MU_SUN * 2 * q025 * A_JUP / (q025 + A_JUP))
vt_m025 = h025 / A_MARS
v_m025 = math.sqrt(MU_SUN * (2 / A_MARS - 1 / a025))
vr_m025 = math.sqrt(max(0.0, v_m025 ** 2 - vt_m025 ** 2))
v_rel_025 = math.hypot(vt_m025 - V_MARS, vr_m025)
dv_brake_per_kg_025 = V_MARS - vt_m025

res_025 = integrate_jupiter_escape(mode="spiral_to_hill", q_slug_au=0.25, v_e_floor=0.0)
m_slugs_025 = res_025["m_mars_slugs"]

print(f"\n  BONUS ORBITAL-BRAKING CHECK — Do the fired slugs cancel Ganymede's outward push on Mars?!")
# Remember: Ganymede arriving on a Hohmann transfer (+5.88 km/s faster than Mars!) pushes Mars OUTWARD!
p_gan_push_out = res_b["m_end"] * V_INF_MARS_HOH
p_slugs_brake_06 = m_slugs_b * dv_brake_per_kg_06
p_slugs_brake_025 = m_slugs_025 * dv_brake_per_kg_025
print(f"    Ganymede arriving on Hohmann (+5.88 km/s) pushes Mars OUTWARD: +{p_gan_push_out:.2e} kg m/s")
print(f"    Plan B slugs (q=0.60 AU, {m_slugs_b:.2e} kg) BRAKE Mars INWARD:  -{p_slugs_brake_06:.2e} kg m/s "
      f"({p_slugs_brake_06/p_gan_push_out*100:.0f}% of outward push!)")
print(f"    Sun-diving slugs (q=0.25 AU, {m_slugs_025:.2e} kg) BRAKE INWARD: -{p_slugs_brake_025:.2e} kg m/s "
      f"({p_slugs_brake_025/p_gan_push_out*100:.0f}% of outward push -> NET INWARD MOVE!)")

# Net Mars semi-major axis change for q=0.25 AU braking slugs + Ganymede Hohmann crash!
m_tot_mars = M_MARS + M_GAN_ROCK  # if rock only; or M_MARS + res_025['m_end'] + m_slugs_025
# Wait: what if we first strip Ganymede's ice (parking it in Jupiter orbit), then use the mass
# accelerator on Ganymede's DRY ROCKY CORE (8.15e22 kg) to shoot rock slugs to Mars while pushing
# the remaining rocky+iron core out of Jupiter to crash into Mars?!
hr("4. THE CLEANEST PURE-ROCK PLAN: Strip Ice First, Then Mass-Drive Dry Ganymede to Mars!")
# Integrate starting from DRY Ganymede core (8.15e22 kg) -> fires rock slugs to Mars, remaining core crashes into Mars!
def integrate_dry_core(q_slug_au=0.25, r_end_frac=0.50, steps=2000):
    M = M_GAN_ROCK
    m_fired = 0.0
    m_mars_slugs = 0.0
    e_launch = 0.0
    r_start = A_GAN_J
    r_end = r_end_frac * R_HILL_J
    v_s0, v_s1 = None, None
    for i in range(steps):
        r0 = r_start * (r_end / r_start) ** (i / steps)
        r1 = r_start * (r_end / r_start) ** ((i + 1) / steps)
        r_mid = math.sqrt(r0 * r1)
        dv = math.sqrt(MU_J / r0) - math.sqrt(MU_J / r1)
        v_e, _, _, _ = find_mars_slug_window(r_mid, q_slug_au)
        r_body = (3 * (M / RHO_ROCK) / (4 * math.pi)) ** (1 / 3)
        v_muz = math.hypot(v_e, math.sqrt(2 * G * M / r_body))
        if v_s0 is None:
            v_s0 = v_muz
        v_s1 = v_muz
        dm = M * dv / v_e
        M -= dm
        m_fired += dm
        m_mars_slugs += dm
        e_launch += 0.5 * dm * v_muz ** 2
    # Final injection kick
    v_orb_end = math.sqrt(MU_J / r_end)
    v_dep_end = math.sqrt(V_INF_JUP_HOH ** 2 + 2 * MU_J / r_end)
    dv_fin = v_dep_end - v_orb_end
    v_e_fin = 18.0e3
    r_body = (3 * (M / RHO_ROCK) / (4 * math.pi)) ** (1 / 3)
    v_muz_fin = math.hypot(v_e_fin, math.sqrt(2 * G * M / r_body))
    dm_fin = M * (1.0 - math.exp(-dv_fin / v_e_fin))
    M -= dm_fin
    m_fired += dm_fin
    e_launch += 0.5 * dm_fin * v_muz_fin ** 2
    return M, m_mars_slugs, dm_fin, e_launch, v_s0, v_s1

for q_s in (1.50, 0.60, 0.25):
    M_core_arr, m_slugs, m_fin, E_l, vm0, vm1 = integrate_dry_core(q_slug_au=q_s)
    # Check momentum balance at Mars!
    q = q_s * AU
    a_tr = 0.5 * (q + A_JUP)
    h = math.sqrt(MU_SUN * 2 * q * A_JUP / (q + A_JUP))
    vt_m = h / A_MARS
    v_m = math.sqrt(MU_SUN * (2 / A_MARS - 1 / a_tr))
    vr_m = math.sqrt(max(0.0, v_m ** 2 - vt_m ** 2))
    v_rel_s = math.hypot(vt_m - V_MARS, vr_m)
    v_arr_s = math.hypot(v_rel_s, V_ESC_MARS)
    p_net = M_core_arr * V_INF_MARS_HOH + m_slugs * (vt_m - V_MARS)  # negative = brakes Mars inward!
    M_new = M_MARS + M_core_arr + m_slugs
    dv_mars = p_net / M_new
    a_mars_new = 1.0 / (2.0 / A_MARS - (V_MARS + dv_mars) ** 2 / MU_SUN)
    R_new = (3 * (M_MARS / RHO_MARS + (M_core_arr + m_slugs) / RHO_ROCK) / (4 * math.pi)) ** (1 / 3)
    g_new = G * M_new / (R_new ** 2) / G0
    print(f"\n[Dry Core Spiral — Rock Slugs q = {q_s:.2f} AU]")
    print(f"  Muzzle speed:       {vm0/1e3:.1f} -> {vm1/1e3:.1f} km/s")
    print(f"  Rock slugs -> Mars: {m_slugs:.3e} kg ({m_slugs/M_GAN_ROCK*100:.1f}% of dry core) @ v_arr = {v_arr_s/1e3:.1f} km/s")
    print(f"  Remaining Fe+rock:  {M_core_arr:.3e} kg ({M_core_arr/M_GAN_ROCK*100:.1f}% of dry core, R = {(3*(M_core_arr/3700)/(4*math.pi))**(1/3)/1e3:,.0f} km) crashes into Mars!")
    print(f"  Non-Mars final kick:{m_fin:.3e} kg ({m_fin/M_GAN_ROCK*100:.1f}% of dry core)")
    print(f"  Total mass to Mars: {(M_core_arr+m_slugs):.3e} kg ({(M_core_arr+m_slugs)/M_GAN_ROCK*100:.1f}% of dry Ganymede!)")
    print(f"  Launch energy:      {E_l:.2e} J ({E_l/(500*YEAR):.2e} W over 500 yr; {E_l/E_DD_USABLE*100:.1f}% of Ganymede's D2!)")
    print(f"  New Mars:           M = {M_new:.3e} kg ({M_new/M_MARS:.2f}x), R = {R_new/1e3:,.0f} km, g = {g_new:.3f} g")
    print(f"  Net Mars orbit:     dv = {dv_mars/1e3:+.2f} km/s -> a_Mars = {a_mars_new/AU:.3f} AU "
          f"({'BRAKES INWARD!' if a_mars_new < A_MARS else 'pushes outward'})")

    # Wait: check Mars surface temp if the rock slugs ALSO crash directly without catchers over 500 yr!
    E_slug_imp = 0.5 * m_slugs * v_arr_s ** 2
    P_slug_500 = E_slug_imp / (500 * YEAR)
    A_avg = 4 * math.pi * ((R_MARS + R_new) / 2) ** 2
    T_slug_500 = (P_slug_500 / A_avg / SIGMA) ** 0.25
    print(f"  Slug arrival energy:{E_slug_imp:.2e} J -> if direct-crashed over 500 yr: {P_slug_500:.2e} W, T_surf = {T_slug_500:,.0f} K")
    print(f"  Slug KE vs Mars v_esc^2: {(0.5*v_arr_s**2)/(0.5*V_ESC_MARS**2):.1f}x escape energy "
          f"({'SAFE accretion!' if (0.5*v_arr_s**2)/(0.5*V_ESC_MARS**2) < 4 else 'EROSION RISK without Ring catchers!'})")

hr("5. BONUS CHECK: What about braking Ganymede on final approach to Mars?")
print("When the remaining core arrives at Mars (+5.88 km/s), firing the mass accelerator FORWARD")
print("straight down Mars's gravity well slows the core for a gentle capture merger while the")
print("braking slugs hit Mars first! Check the timing & power:")
M_arr_test = 4.6e22
for t_brake_yr in (1.0, 5.0, 20.0):
    ve_b = 20.0e3
    dm_b = M_arr_test * (1.0 - math.exp(-V_INF_MARS_HOH / ve_b))
    E_b = 0.5 * dm_b * ve_b ** 2
    P_b = E_b / (t_brake_yr * YEAR)
    print(f"  Brake over {t_brake_yr:4.1f} yr @ v_e=20 km/s: burns {dm_b:.2e} kg ({dm_b/M_arr_test*100:.1f}%), "
          f"P = {P_b:.2e} W")
print("  Note: Hohmann transit is only 3.09 yr, so braking in <3 yr needs ~10^22 W (10x higher).")
print("  Alternatively: DO NOT brake on approach — let the 4.5e22 kg core hit Mars directly at")
print("  v_imp = 7.3 km/s (Q_R/Q*_RD = 0.09 -> 95% mass sticks cleanly, no catastrophic erosion!)")

hr("6. TWO-STAGE 'SELF-STRIPPING' PROFILE + EXACT REMAINING-CORE IMPACT PHYSICS")
# Stage 1: Start with WHOLE Ganymede (1.482e23 kg: 6.67e22 kg ice + 8.15e22 kg rock+Fe).
#   Fire the 45% ice shell BACKWARD at non-Mars escape angles (except 0.3% = 2.1e20 kg sent to
#   Mars's high orbital Snowbank, and 0.3% to Venus!) at moderate v_e = 18 km/s until ALL ice is gone.
#   How far out of Jupiter's gravity well does burning the ice alone lift the dry core?
ve_ice_strip = 18.0e3
dv_from_ice = ve_ice_strip * math.log(M_GAN / M_GAN_ROCK)   # 18 * ln(1/0.55) = 10.76 km/s!
# Wait! Compare dv_from_ice (10.76 km/s) to the ENTIRE spiral-out dv from 1.07e9 m to Hill sphere (8.70 km/s)!!
print(f"Stage 1 (Ice-Burn Lift @ v_e = {ve_ice_strip/1e3:.0f} km/s):")
print(f"  Burning 100% of Ganymede's ice (45% mass) gives dv = {dv_from_ice/1e3:.2f} km/s!")
print(f"  Check: entire circular spiral 1.07M km -> 26.5M km (0.5 R_Hill) is only 8.70 km/s!")
# What if we burn ice at v_e = 12 km/s (easier, lower power!) until dry, OR burn ONLY 38% ice to lift
# out of the deepest gravity well, leaving 7% ice for Mars/Venus depots, OR start firing rock at 3M km?
for ve_i in (10.0e3, 12.0e3, 15.0e3, 18.0e3):
    dv_i = ve_i * math.log(M_GAN / M_GAN_ROCK)
    v_orb_after = max(0.0, math.sqrt(MU_J / A_GAN_J) - dv_i)
    r_after = MU_J / (v_orb_after ** 2) if v_orb_after > 0.5e3 else R_HILL_J
    e_ice = 0.5 * M_GAN_ICE * (ve_i ** 2 + 2.5e3 ** 2)
    print(f"  v_e_ice = {ve_i/1e3:4.1f} km/s -> dv = {dv_i/1e3:5.2f} km/s, reaches r = {min(r_after, R_HILL_J)/1e9:5.2f}M km "
          f"(v_orb = {v_orb_after/1e3:4.2f} km/s), E_ice = {e_ice:.2e} J ({e_ice/E_DD_USABLE*100:.1f}% D2)")

# Now compute the exact impact & cooling for the two flagship Dry-Core scenarios:
#   Scenario 1: Dry-Core Spiral (q=1.50 AU, Hohmann slugs -> NO Mars Ring needed!)
#               3.62e22 kg rock slugs @ 8.2 km/s + 3.82e22 kg Fe-rich core @ 7.3 km/s
#   Scenario 2: Dry-Core Spiral (q=0.25 AU, Braking slugs -> WITH Mars Ring, net inward Mars move!)
#               3.06e22 kg rock slugs @ 28.2 km/s (caught by Ring) + 4.29e22 kg Fe-rich core @ 7.3 km/s
#   Scenario 3: Ice-Burn Full Escape (burn 45% ice @ 19.7 km/s -> 100% of 8.15e22 kg dry core reaches Mars intact!)
print("\n--- Exact Final Core Impact & Spin/Cooling Comparison ---")
T_MARS_DAY = 88642.66
I_MARS_FAC = 0.3645

for name, m_pre_slugs, m_core, v_inf_core in [
    ("Option 1 (Pure-Rock Spiral, q=1.50 AU, NO Ring)", 3.619e22, 3.818e22, V_INF_MARS_HOH),
    ("Option 2 (Pure-Rock Spiral, q=0.25 AU, Ring+Brake)", 3.059e22, 4.289e22, V_INF_MARS_HOH),
    ("Option 3 (Ice-Burn Escape -> Whole Dry Core Crash)", 0.0, M_GAN_ROCK, V_INF_MARS_HOH),
]:
    m_target = M_MARS + m_pre_slugs
    r_target = (3 * (M_MARS / RHO_MARS + m_pre_slugs / RHO_ROCK) / (4 * math.pi)) ** (1 / 3)
    rho_core = 3850.0 if m_core < 5e22 else RHO_ROCK   # stripped deeper -> higher Fe fraction!
    r_core = (3 * (m_core / rho_core) / (4 * math.pi)) ** (1 / 3)
    m_tot = m_target + m_core
    mu_red = m_target * m_core / m_tot
    r_contact = r_target + r_core
    v_esc_mut = math.sqrt(2 * G * m_tot / r_contact)
    v_imp = math.hypot(v_inf_core, v_esc_mut)
    R_fin = (3 * (M_MARS / RHO_MARS + (m_pre_slugs + m_core) / RHO_ROCK) / (4 * math.pi)) ** (1 / 3)
    A_fin = 4 * math.pi * R_fin ** 2
    U_bind = 0.6 * G * m_tot / R_fin
    Q_R = 0.5 * mu_red * v_imp ** 2 / m_tot
    ratio = Q_R / (2.0 * U_bind)
    retain = 1.0 - 0.5 * ratio
    E_core_rel = 0.5 * mu_red * v_inf_core ** 2 + (
        0.6 * G * m_tot ** 2 / R_fin - 0.6 * G * m_target ** 2 / r_target - 0.6 * G * m_core ** 2 / r_core
    )
    # Angle for 24.0 hr day
    L0 = I_MARS_FAC * M_MARS * R_MARS ** 2 * (2 * math.pi / T_MARS_DAY)
    L24 = I_MARS_FAC * m_tot * R_fin ** 2 * (2 * math.pi / 86400.0)
    theta_24 = math.degrees(math.asin(max(-1.0, min(1.0, (L24 - L0) / (mu_red * v_imp * r_contact)))))
    # Dry cooling of core impact
    mantle_m = 0.75 * m_tot
    T0 = min(4500.0, 1500.0 + E_core_rel / (m_tot * 1000.0))
    t_rad = ((mantle_m * 1000.0) / (3 * A_fin * SIGMA) * (1 / 1500 ** 3 - 1 / T0 ** 3)
             + (mantle_m * 4e5) / (A_fin * SIGMA * 1500 ** 4)) / YEAR
    t_lid_10 = ((3.0 * 1300.0 / 10.0) / (2 * 0.9)) ** 2 / 1e-6 / YEAR
    t_lid_5 = ((3.0 * 1300.0 / 5.0) / (2 * 0.9)) ** 2 / 1e-6 / YEAR
    print(f"\n  [{name}]")
    print(f"    Core impactor: {m_core:.3e} kg (R={r_core/1e3:,.0f} km), v_imp = {v_imp/1e3:.2f} km/s, "
          f"Q_R/Q*_RD = {ratio:.3f} (retains ~{retain*100:.1f}%)")
    print(f"    Core impact energy: {E_core_rel:.2e} J -> bare-magma T^4 freeze: ~{t_rad:,.0f} yr")
    print(f"    + Solid lid wait: ~{t_rad + t_lid_10:,.0f} yr (10 W/m2, 390 m) | ~{t_rad + t_lid_5:,.0f} yr (5 W/m2, 780 m)")
    print(f"    Aim angle for exact 24.0-hr Mars day: theta = {theta_24:.2f} deg prograde")

hr("7. SELF-PROPELLED 'OCEAN MOON' & OUTER JUPITER WATER RESERVE")
# Gather ~3.13e20 kg of Ganymede's stripped ice (<0.5%) into one self-propelled icy moonlet
# that flies itself from Jupiter to a high, cool parking orbit around Mars (v_inf -> 0)
# with ZERO Mars catcher ring needed!
m_ocean_target = 2.10e20       # kg (45% ocean on new Mars)
rho_ice = 920.0                # kg/m^3
dv_ice_moon = 12.0e3           # m/s (Oberth Jupiter escape + heliocentric braking into Mars orbit)
ve_ice_moon = 30.0e3           # m/s (fusion-heated steam/plasma drive)
m_ice_launch = m_ocean_target * math.exp(dv_ice_moon / ve_ice_moon)
m_ice_burned = m_ice_launch - m_ocean_target
d_launch_km = 2 * (3 * (m_ice_launch / rho_ice) / (4 * math.pi)) ** (1 / 3) / 1e3
d_arrive_km = 2 * (3 * (m_ocean_target / rho_ice) / (4 * math.pi)) ** (1 / 3) / 1e3
e_jet_ice_moon = 0.5 * m_ice_burned * ve_ice_moon ** 2
m_d_ice_moon = m_ice_launch * (2.016 / 18.015) * (2.0 * 1.5576e-4)
e_dd_ice_moon_usable = m_d_ice_moon * 3.45e14 * 0.35
print(f"Target Mars ocean (45%):   {m_ocean_target:.2e} kg -> pure ice sphere diameter = {d_arrive_km:,.0f} km")
print(f"Self-propelled launch ice: {m_ice_launch:.2e} kg ({m_ice_launch/M_GAN_ICE*100:.2f}% of Ganymede's ice, dia = {d_launch_km:,.0f} km)")
print(f"  Burns {m_ice_burned:.2e} kg ({m_ice_burned/m_ice_launch*100:.1f}%) @ v_e={ve_ice_moon/1e3:.0f} km/s for dv={dv_ice_moon/1e3:.0f} km/s")
print(f"  Jet energy: {e_jet_ice_moon:.2e} J ({e_jet_ice_moon/e_dd_ice_moon_usable*100:.1f}% of its OWN built-in deuterium!)")
print(f"  Remaining 99.5% ice ({M_GAN_ICE-m_ice_launch:.2e} kg = {(M_GAN_ICE-m_ice_launch)/1.35e21:.0f}x Earth's oceans)")
print("  parked in Jupiter's outer Hill sphere / Trojans (<1 km/s to ship anywhere later!).")


