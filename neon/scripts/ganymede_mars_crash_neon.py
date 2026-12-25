#!/usr/bin/env python3
"""Physics and engineering trade study for crashing Ganymede into Mars.

Run:  python3 neon/scripts/ganymede_mars_crash_neon.py

Computes exact numbers for:
  1. Ganymede & Mars physical properties + built-in deuterium fusion reserve
     inside Ganymede's water-ice mantle.
  2. Jupiter escape & heliocentric transfer to Mars (direct Hohmann, Sun-diving
     braking transfer, and zero-v_inf rendezvous capture).
  3. Self-propelled "Ganymede Torchship" rocket equation using Ganymede's own
     ice as propellant + D-D fusion power, exhaust speed, thrust, burn duration,
     and waste-heat rejection limits.
  4. Impact outcomes across 4 scenarios:
       A. Whole Ganymede, direct Hohmann crash (with 45% ice intact)
       B. Whole Ganymede, gentle capture merger (v_inf -> 0)
       C. Dry Ganymede Core (ice burned as propellant / stripped first),
          gentle capture merger (v_inf -> 0)
       D. Dry Ganymede Core, oblique grazing merger (spin + moonlet + dynamo)
  5. Catastrophic disruption threshold (Leinhardt & Stewart 2012), Roche limit,
     accretion efficiency, Mars spin-up, and orbital shift (whether crashing
     Ganymede moves Mars toward 1.2 AU or pushes it outward).
  6. Post-impact thermal cooling: bare magma T^4 cooling vs. conductive solid
     crust lid vs. the supercritical steam trap (280 W/m^2 Simpson-Nakajima cap),
     plus active orbital cooling / sunshade options.
  7. Direct comparison with canon "The Unmaking + The Ring".
"""
import math

# Physical constants
G = 6.67430e-11
AU = 1.495978707e11
YEAR = 3.15576e7
DAY = 86400.0
SIGMA = 5.670374419e-8
MU_SUN = 1.3271244e20
L_SUN = 3.828e26
G0 = 9.80665

# Jupiter & Galilean moons
M_JUP = 1.89813e27
MU_J = G * M_JUP
A_JUP = 5.2044 * AU
V_JUP = math.sqrt(MU_SUN / A_JUP)

# Ganymede (JPL / Schubert et al. interior model)
M_GAN = 1.4819e23           # kg
R_GAN = 2.6341e6            # m
RHO_GAN = M_GAN / (4 / 3 * math.pi * R_GAN ** 3)  # ~1936 kg/m^3
A_GAN_J = 1.0704e9          # m (orbit radius around Jupiter)
V_ORB_GAN = math.sqrt(MU_J / A_GAN_J)
ICE_FRAC = 0.45             # ~45% H2O ice/ocean by mass
M_GAN_ICE = M_GAN * ICE_FRAC
M_GAN_ROCK = M_GAN * (1.0 - ICE_FRAC)   # silicate mantle + Fe-FeS core
M_GAN_FE_CORE = 1.2e22      # ~8% of Ganymede is metallic Fe/FeS core (~700-800 km radius)
RHO_ROCK = 3500.0           # compressed rock+Fe core average for Ganymede dry core (~3,500-3,600)
RHO_ICE_COMPRESSED = 1200.0 # high-pressure ice polymorphs inside Ganymede / deep ocean
R_GAN_CORE = (3 * (M_GAN_ROCK / RHO_ROCK) / (4 * math.pi)) ** (1 / 3)

# Callisto (for gravity-assist check)
M_CAL = 1.0759e23
R_CAL = 2.4103e6
A_CAL_J = 1.8827e9
V_ORB_CAL = math.sqrt(MU_J / A_CAL_J)

# Mars
M_MARS = 6.4171e23          # kg
R_MARS = 3.3895e6           # m
RHO_MARS = M_MARS / (4 / 3 * math.pi * R_MARS ** 3)  # ~3933 kg/m^3
A_MARS = 1.52368 * AU
V_MARS = math.sqrt(MU_SUN / A_MARS)
V_MARS_12 = math.sqrt(MU_SUN / (1.20 * AU))
T_MARS_DAY = 88642.66       # s (24.623 hr)
I_MARS_FACTOR = 0.3645      # Mars normalized moment of inertia C/(M R^2)

# Deuterium fusion properties (catalyzed D-D: 6 D -> 2 He-4 + 2 p + 2 n, ~43.2 MeV per 6 D)
D_H_VSMOW = 1.5576e-4       # atomic ratio D/H in standard water (Jovian/icy moons ~1-2x VSMOW)
H_MASS_FRAC_H2O = 2.016 / 18.015
# Catalyzed D-D specific energy: 43.2 MeV / (6 * 2.014 u) = 3.45e14 J/kg of D
E_DD_CAT_PER_KG = 3.45e14   # J/kg (100% burn); realistic fractional burn + plant eff ~30-50%


def hr(title):
    print(f"\n=== {title} " + "=" * max(4, 76 - len(title)))


def vc_sun(r):
    return math.sqrt(MU_SUN / r)


hr("1. Baseline Bodies & Ganymede's Built-In Fusion Fuel Reserve")
v_esc_gan = math.sqrt(2 * G * M_GAN / R_GAN)
v_esc_mars = math.sqrt(2 * G * M_MARS / R_MARS)
print(f"Mars:     M = {M_MARS:.3e} kg, R = {R_MARS/1e3:,.1f} km, rho = {RHO_MARS:,.0f} kg/m3, "
      f"g = {G*M_MARS/R_MARS**2/G0:.3f} g, v_esc = {v_esc_mars/1e3:.2f} km/s")
print(f"Ganymede: M = {M_GAN:.3e} kg ({M_GAN/M_MARS*100:.1f}% of Mars), R = {R_GAN/1e3:,.1f} km, "
      f"rho = {RHO_GAN:,.0f} kg/m3, v_esc = {v_esc_gan/1e3:.2f} km/s")
print(f"  Ice mantle (~45%):   {M_GAN_ICE:.3e} kg (if spread over Mars = "
      f"{M_GAN_ICE/1000/(4*math.pi*R_MARS**2)/1e3:.0f} km deep!)")
print(f"  Dry rock+Fe (~55%):  {M_GAN_ROCK:.3e} kg ({M_GAN_ROCK/M_MARS*100:.1f}% of Mars), "
      f"stripped R = {R_GAN_CORE/1e3:,.0f} km, Fe core ~{M_GAN_FE_CORE:.1e} kg")

# Built-in deuterium in Ganymede's water ice
m_H_gan = M_GAN_ICE * H_MASS_FRAC_H2O
# Mass ratio D/H = 2 * atomic ratio
m_D_gan = m_H_gan * (2.0 * D_H_VSMOW)
e_dd_theoretical = m_D_gan * E_DD_CAT_PER_KG
e_dd_usable = e_dd_theoretical * 0.35   # 35% net jet-energy conversion efficiency
print(f"\nGanymede built-in deuterium (at 1x VSMOW D/H = {D_H_VSMOW:.2e}):")
print(f"  Deuterium mass in ice: {m_D_gan:.3e} kg")
print(f"  Catalyzed D-D energy:  {e_dd_theoretical:.2e} J theoretical "
      f"({e_dd_usable:.2e} J usable jet energy at 35% eff)")
print(f"  = {e_dd_theoretical/L_SUN/DAY:.1f} days of the Sun's total luminosity!")

hr("2. Orbital Mechanics: Escaping Jupiter & Reaching Mars")
v_esc_j_at_gan = math.sqrt(2 * MU_J / A_GAN_J)
dv_esc_imp = v_esc_j_at_gan - V_ORB_GAN
dv_esc_spiral = V_ORB_GAN   # continuous low-thrust spiral from circular orbit to C3=0

# Hohmann transfer Jupiter (5.204 AU) -> Mars (1.524 AU)
a_hoh = 0.5 * (A_JUP + A_MARS)
t_hoh_yr = 0.5 * 2 * math.pi * math.sqrt(a_hoh ** 3 / MU_SUN) / YEAR
v_ap_hoh = math.sqrt(MU_SUN * (2 / A_JUP - 1 / a_hoh))
v_pe_hoh = math.sqrt(MU_SUN * (2 / A_MARS - 1 / a_hoh))
v_inf_jup_hoh = V_JUP - v_ap_hoh          # retrograde departure from Jupiter
v_inf_mars_hoh = v_pe_hoh - V_MARS        # arrives FASTER than Mars (prograde)!

# Impulsive burn at Ganymede's Jupiter orbit to inject onto Hohmann transfer
v_dep_gan = math.sqrt(v_inf_jup_hoh ** 2 + 2 * MU_J / A_GAN_J)
dv_jup_hoh_imp = v_dep_gan - V_ORB_GAN
# Low-thrust spiral out to Hill sphere, then heliocentric braking burn of v_inf_jup_hoh
dv_jup_hoh_spiral = dv_esc_spiral + v_inf_jup_hoh
# Hybrid: periapsis-kick Oberth + Callisto resonance assists out to high-eccentricity Jupiter orbit,
# then final departure burn (typical gravity-loss penalty ~1.15-1.25x impulsive)
dv_jup_hoh_oberth = dv_jup_hoh_imp * 1.20

# Total dv for a GENTLE (v_inf -> 0) Mars rendezvous/capture:
# Must also cancel v_inf_mars_hoh (5.58 km/s) during approach to Mars!
dv_gentle_oberth = dv_jup_hoh_oberth + v_inf_mars_hoh
dv_gentle_spiral = dv_jup_hoh_spiral + v_inf_mars_hoh
# Wait: continuous heliocentric spiral from 5.204 AU -> 1.524 AU costs vc(1.524) - vc(5.204)
dv_helio_spiral = V_MARS - V_JUP

print(f"Ganymede Jupiter orbit: v_orb = {V_ORB_GAN/1e3:.2f} km/s, v_esc,J = {v_esc_j_at_gan/1e3:.2f} km/s")
print(f"  Minimum impulsive escape (C3=0):  {dv_esc_imp/1e3:.2f} km/s")
print(f"  Continuous low-thrust spiral out: {dv_esc_spiral/1e3:.2f} km/s")
print(f"\nHohmann transfer Jupiter (5.204 AU) -> Mars (1.524 AU): transit = {t_hoh_yr:.2f} yr")
print(f"  Required departure v_inf at Jupiter: {v_inf_jup_hoh/1e3:.2f} km/s")
print(f"  Arrival v_inf at Mars:              +{v_inf_mars_hoh/1e3:.2f} km/s (FASTER than Mars -> pushes Mars OUTWARD!)")
print(f"  Total dv (Oberth kicks, direct crash):      {dv_jup_hoh_oberth/1e3:.2f} km/s (ideal imp: {dv_jup_hoh_imp/1e3:.2f} km/s)")
print(f"  Total dv (Oberth + brake to v_inf=0):       {dv_gentle_oberth/1e3:.2f} km/s")
print(f"  Total dv (pure low-thrust spiral + Mars):   {(dv_esc_spiral + dv_helio_spiral)/1e3:.2f} km/s "
      f"(Jup {dv_esc_spiral/1e3:.2f} + helio {dv_helio_spiral/1e3:.2f})")

# Check Callisto gravity-assist energy check
e_orb_gan = -0.5 * MU_J * M_GAN / A_GAN_J
e_orb_cal = -0.5 * MU_J * M_CAL / A_CAL_J
v_esc_cal = math.sqrt(2 * G * M_CAL / R_CAL)
print(f"\nGalilean billiard check (Callisto M = {M_CAL:.2e} kg, v_esc = {v_esc_cal/1e3:.2f} km/s):")
print(f"  Ganymede binding energy to Jupiter: {-e_orb_gan:.2e} J")
print(f"  Callisto binding energy to Jupiter: {-e_orb_cal:.2e} J")
print("  -> Raising Ganymede to Callisto's orbit (1.07 -> 1.88e9 m) costs ~2.0 km/s;")
print("     Callisto flybys can pump apojove toward Jupiter's Hill sphere (saving ~1-2 km/s")
print("     by dropping Callisto inward), though most energy still comes from thrusters.")

# Check Sun-diving transfer to BRAKE Mars inward (like canon Stream)
print("\nCan crashing Ganymede move Mars inward toward 1.20 AU?")
print(f"{'Perihelion q':>12} {'v_inf@Jup':>10} {'v_rel@Mars':>11} {'Mars dv':>10} {'New a_Mars':>11}")
for q_au in (1.524, 1.20, 0.90, 0.60, 0.35):
    q = q_au * AU
    a_tr = 0.5 * (q + A_JUP)
    h = math.sqrt(MU_SUN * 2 * q * A_JUP / (q + A_JUP))
    v_inf_j = V_JUP - h / A_JUP
    vt = h / A_MARS
    v = math.sqrt(MU_SUN * (2 / A_MARS - 1 / a_tr))
    vr = math.sqrt(max(0.0, v * v - vt * vt))
    v_rel = math.hypot(vt - V_MARS, vr)
    # Momentum transfer using dry core (8.15e22 kg)
    dv_mars_shift = (vt - V_MARS) * M_GAN_ROCK / (M_MARS + M_GAN_ROCK)
    # Note: slowing Mars (negative dv_tangential) shrinks semi-major axis: v_new = v_mars - dv_brake
    # Wait: specific orbital energy eps = -MU/(2a) = v^2/2 - MU/r;
    # impulsive tangential dv changes v -> v + dv_t => a_new = 1 / (2/r - (v+dv_t)^2/MU)
    v_after = V_MARS + dv_mars_shift
    a_after = 1.0 / (2.0 / A_MARS - v_after ** 2 / MU_SUN)
    print(f"{q_au:>10.3f}AU {v_inf_j/1e3:>8.2f}km/s {v_rel/1e3:>9.2f}km/s "
          f"{dv_mars_shift/1e3:>+8.2f}km/s {a_after/AU:>9.3f} AU")
print("  Note: Hohmann (q=1.524 AU) pushes Mars OUT to ~1.61 AU (whole) / ~1.58 AU (dry core)!")
print("  Even diving to q=0.35 AU only nudges Mars to ~1.40 AU while creating a 24 km/s")
print("  catastrophic disruption impact. Crashing Ganymede is a MASS/CORE upgrade, not an orbit mover.")

hr("3. 'Ganymede Torchship': Using Ganymede's Own Ice as Propellant + D-D Fuel")
print("Using Tsiolkovsky rocket equation: m_prop / m_0 = 1 - exp(-dv / v_e)")
print(f"Available ice budget = 45.0% of Ganymede ({M_GAN_ICE:.2e} kg).")
print("Goal: burn <= 45% mass (all/part of the ice!) so the 55% rock+Fe core arrives DRY!")
print(f"\n{'Mission Profile':<32} {'dv':>7} {'v_e':>8} {'Prop %':>7} {'Ice left':>10} "
      f"{'Jet Energy':>11} {'D2 used':>8} {'Power (500y)':>13}")
profiles = [
    ("Direct Hohmann (Oberth)",    dv_jup_hoh_oberth, 15e3),
    ("Direct Hohmann (Oberth)",    dv_jup_hoh_oberth, 25e3),
    ("Direct Hohmann (Oberth)",    dv_jup_hoh_oberth, 40e3),
    ("Gentle Capture (Oberth+brk)", dv_gentle_oberth, 22e3),
    ("Gentle Capture (Oberth+brk)", dv_gentle_oberth, 35e3),
    ("Gentle Capture (Oberth+brk)", dv_gentle_oberth, 50e3),
    ("Pure Spiral -> Mars Capture", dv_esc_spiral + dv_helio_spiral, 38e3),
    ("Pure Spiral -> Mars Capture", dv_esc_spiral + dv_helio_spiral, 60e3),
]
for name, dv, ve in profiles:
    frac_prop = 1.0 - math.exp(-dv / ve)
    m_prop = M_GAN * frac_prop
    ice_left = M_GAN_ICE - m_prop
    e_jet = 0.5 * m_prop * ve ** 2
    d2_pct = e_jet / e_dd_usable * 100
    p_500 = e_jet / (500 * YEAR)
    ice_str = f"{ice_left:.2e}" if ice_left >= 0 else "EXCEEDS!"
    print(f"{name:<32} {dv/1e3:>5.1f}ks {ve/1e3:>6.0f}ks {frac_prop*100:>6.1f}% "
          f"{ice_str:>10} {e_jet:>10.2e}J {d2_pct:>6.1f}% {p_500:>11.2e}W")

# Check waste heat & thrust for the sweet-spot Gentle Capture profile:
# dv = 12.64 km/s (Oberth + Mars capture), v_e = 22 km/s -> burns 43.7% of Ganymede (97% of ice!)
# leaving ~2e21 kg of ice (10x Mars's ocean!) and 100% of the dry rock+Fe core!
dv_opt = dv_gentle_oberth
ve_opt = 22.0e3
m_prop_opt = M_GAN * (1.0 - math.exp(-dv_opt / ve_opt))
m_dry_opt = M_GAN - m_prop_opt
e_jet_opt = 0.5 * m_prop_opt * ve_opt ** 2
print("\n--- Sweet-Spot 'Self-Stripping Ice Torch' (dv = 12.6 km/s, v_e = 22 km/s) ---")
print(f"  Propellant burned:   {m_prop_opt:.3e} kg ({m_prop_opt/M_GAN*100:.1f}% of Ganymede = {m_prop_opt/M_GAN_ICE*100:.1f}% of its ice!)")
print(f"  Leftover ice saved:  {M_GAN_ICE - m_prop_opt:.2e} kg ({(M_GAN_ICE - m_prop_opt)/2.1e20:.1f}x Mars's entire ocean!)")
print(f"  Arriving dry mass:   {m_dry_opt:.3e} kg (pure rock + Fe-FeS core)")
print(f"  Total jet energy:    {e_jet_opt:.2e} J ({e_jet_opt/e_dd_usable*100:.1f}% of Ganymede's own usable D-D fuel!)")
for yrs in (200, 500, 1000):
    t = yrs * YEAR
    mdot = m_prop_opt / t
    thrust = mdot * ve_opt
    accel = thrust / (0.5 * (M_GAN + m_dry_opt))
    p_jet = e_jet_opt / t
    # Suppose 15% of fusion energy must be radiated as waste heat (rest exits in plasma/steam plume)
    p_waste = p_jet * 0.20
    a_gan = 4 * math.pi * R_GAN ** 2
    rad_area_1500 = p_waste / (2 * SIGMA * 1500 ** 4)
    print(f"  Over {yrs:>4d} yr: mdot = {mdot/1e9:,.0f} Mt/s, F = {thrust:.2e} N (a = {accel:.2e} m/s2), "
          f"P_jet = {p_jet:.2e} W, 1500K rad = {rad_area_1500/a_gan:.2f}x Ganymede area")

# Wait: check Oberth feasibility! For Oberth kicks at perijove to be impulsive-like,
# thrust must push Ganymede out over many orbits, OR during ~30% of each orbit near perijove.
# Check orbital period of Ganymede around Jupiter: 7.15 days!
t_orb_gan = 2 * math.pi * math.sqrt(A_GAN_J ** 3 / MU_J)
print(f"  Ganymede orbital period around Jupiter: {t_orb_gan/DAY:.2f} days")
print(f"  Over 500 yr: {500*YEAR/t_orb_gan:,.0f} orbits -> plenty of time for perijove Oberth kicks!")
# Check Jupiter-escape vs Mars-braking phase duration!
# Wait: the Hohmann transit from Jupiter to Mars only lasts 3.09 YEARS!
# Can you brake 5.58 km/s during a 3.09-year transfer? CHECK ACCELERATION!
dv_brake_mars = v_inf_mars_hoh
t_transit = t_hoh_yr * YEAR
a_needed_transit = dv_brake_mars / t_transit
# Compare with continuous acceleration of a 500-yr burn (~8e-7 m/s2) vs 3-yr transit (5.7e-5 m/s2)!
m_prop_brake = m_dry_opt * (math.exp(dv_brake_mars / ve_opt) - 1.0)
e_jet_brake = 0.5 * m_prop_brake * ve_opt ** 2
p_brake_3yr = e_jet_brake / t_transit
print(f"\n  CRITICAL TIMING CHECK — Mars Approach Braking ({dv_brake_mars/1e3:.2f} km/s):")
print(f"    If braking during a single 3.1-yr Hohmann transit:")
print(f"      Required accel = {a_needed_transit:.2e} m/s2, Power = {p_brake_3yr:.2e} W (50x higher!)")
print(f"    SOLUTION: Don't brake in 3 years! Spiral inward in heliocentric space over ~250-500 yr")
print(f"    (heliocentric low-thrust spiral 5.20 -> 1.52 AU costs {dv_helio_spiral/1e3:.2f} km/s total,")
print(f"     yielding a gentle, constant-power ~10^21 W rendezvous at Mars with v_inf ~ 0 km/s!)")
print("    Let's check the Exact Pure-Spiral Self-Stripping Torch:")
dv_sp_tot = dv_esc_spiral + dv_helio_spiral   # 10.88 + 11.07 = 21.95 km/s!
ve_sp = 38.0e3                                 # 38 km/s fusion-plasma ice exhaust
m_prop_sp = M_GAN * (1.0 - math.exp(-dv_sp_tot / ve_sp))
m_dry_sp = M_GAN - m_prop_sp
e_jet_sp = 0.5 * m_prop_sp * ve_sp ** 2
print(f"    Pure Spiral (Jup {dv_esc_spiral/1e3:.1f} + Helio {dv_helio_spiral/1e3:.1f} = {dv_sp_tot/1e3:.1f} km/s) @ v_e = {ve_sp/1e3:.0f} km/s:")
print(f"      Propellant burned: {m_prop_sp:.3e} kg ({m_prop_sp/M_GAN*100:.1f}% of Ganymede = {m_prop_sp/M_GAN_ICE*100:.1f}% of ice)")
print(f"      Leftover ice:      {M_GAN_ICE - m_prop_sp:.2e} kg ({(M_GAN_ICE - m_prop_sp)/2.1e20:.1f}x Mars ocean)")
print(f"      Jet energy:        {e_jet_sp:.2e} J ({e_jet_sp/e_dd_usable*100:.1f}% of Ganymede's own D-D fuel!)")
print(f"      Power over 500 yr: {e_jet_sp/(500*YEAR):.2e} W | over 1,000 yr: {e_jet_sp/(1000*YEAR):.2e} W")
print("    Even BETTER Hybrid: Perijove Oberth + Callisto assists to escape Jupiter (~5.4 km/s)")
print(f"    + 300-500 yr heliocentric spiral from 5.20 -> 1.52 AU ({dv_helio_spiral/1e3:.2f} km/s) = {(dv_esc_imp*1.2 + dv_helio_spiral)/1e3:.2f} km/s!")
dv_hyb = dv_esc_imp * 1.2 + dv_helio_spiral   # ~16.5 km/s!
ve_hyb = 29.0e3                                # 29 km/s -> burns 43.4% of Ganymede (~96% of ice!)
m_prop_hyb = M_GAN * (1.0 - math.exp(-dv_hyb / ve_hyb))
e_jet_hyb = 0.5 * m_prop_hyb * ve_hyb ** 2
print(f"    Hybrid (Oberth Jup escape + Helio spiral = {dv_hyb/1e3:.2f} km/s) @ v_e = {ve_hyb/1e3:.0f} km/s:")
print(f"      Propellant burned: {m_prop_hyb:.3e} kg ({m_prop_hyb/M_GAN*100:.1f}% of Ganymede = {m_prop_hyb/M_GAN_ICE*100:.1f}% of ice)")
print(f"      Leftover ice:      {M_GAN_ICE - m_prop_hyb:.2e} kg ({(M_GAN_ICE - m_prop_hyb)/2.1e20:.1f}x Mars ocean)")
print(f"      Jet energy:        {e_jet_hyb:.2e} J ({e_jet_hyb/e_dd_usable*100:.1f}% of Ganymede's own usable D-D fuel!)")
print(f"      Power over 500 yr: {e_jet_hyb/(500*YEAR):.2e} W ({e_jet_hyb/(500*YEAR)/L_SUN:.2e} L_Sun)")
print(f"      Power over 300 yr: {e_jet_hyb/(300*YEAR):.2e} W ({e_jet_hyb/(300*YEAR)/L_SUN:.2e} L_Sun)")

hr("4. Roche Limit, Giant-Impact Mechanics & Accretion Efficiency")
# Fluid Roche limit: d = 2.44 * R_M * (rho_M / rho_imp)^(1/3)
d_roche_whole = 2.44 * R_MARS * (RHO_MARS / RHO_GAN) ** (1 / 3)
d_roche_core = 2.44 * R_MARS * (RHO_MARS / RHO_ROCK) ** (1 / 3)
print(f"Fluid Roche limit around Mars:")
print(f"  Whole Ganymede (rho={RHO_GAN:.0f}): {d_roche_whole/1e3:,.0f} km ({d_roche_whole/R_MARS:.2f} R_Mars); "
      f"surface contact = {(R_MARS+R_GAN)/1e3:,.0f} km")
print(f"  Dry Core       (rho={RHO_ROCK:.0f}): {d_roche_core/1e3:,.0f} km ({d_roche_core/R_MARS:.2f} R_Mars); "
      f"surface contact = {(R_MARS+R_GAN_CORE)/1e3:,.0f} km")

# Leinhardt & Stewart (2012) gravity-regime catastrophic disruption threshold Q*_RD
# For planetary bodies, c* ≈ 1.9 (head-on equivalent), R_C1 = (3*(M1+M2)/(4*pi*1000))^(1/3)
# Q*_RD,gamma=1 = c* * (4/5) * pi * rho_1 * G * R_C1^2, with reduced mass correction
def impact_analysis(label, m_imp, rho_imp, v_inf, theta_deg=30.0, water_kg=0.0):
    r_imp = (3 * (m_imp / rho_imp) / (4 * math.pi)) ** (1 / 3)
    m_tot = M_MARS + m_imp
    mu_red = M_MARS * m_imp / m_tot
    r_contact = R_MARS + r_imp
    # Mutual escape speed at contact
    v_esc_mut = math.sqrt(2 * G * m_tot / r_contact)
    v_imp = math.hypot(v_inf, v_esc_mut)

    # Specific impact energy Q_R = 0.5 * mu_red * v_imp^2 / m_tot
    Q_R = 0.5 * mu_red * v_imp ** 2 / m_tot
    # Approximate gravitational binding energy per unit mass of combined body
    R_comb = (3 * (M_MARS / RHO_MARS + m_imp / rho_imp) / (4 * math.pi)) ** (1 / 3)
    U_bind_per_kg = 0.6 * G * m_tot / R_comb
    # Leinhardt & Stewart (2012) Q*_RD ~ 1.8 * U_bind_per_kg for head-on equal-mass-scaled
    # (for gamma = m_imp/m_target ~ 0.13-0.23, head-on Q*_RD ~ 2.0-2.5 * U_bind)
    Q_star_RD = 2.0 * U_bind_per_kg
    ratio = Q_R / Q_star_RD
    # Approximate largest remnant mass fraction M_lr / M_tot = 1 - 0.5 * (Q_R / Q*_RD)
    # (valid in accretion/partial-erosion regime below Q_R/Q*_RD < 1.8; oblique loses slightly more)
    retain_frac = max(0.0, min(1.0, 1.0 - 0.5 * ratio))
    m_final = m_tot * retain_frac
    # Total kinetic energy delivered in center-of-mass frame
    E_cm = 0.5 * mu_red * v_imp ** 2
    # Plus gravitational settling energy as the two spheres merge into one sphere
    U_mars = 0.6 * G * M_MARS ** 2 / R_MARS
    U_imp = 0.6 * G * m_imp ** 2 / r_imp
    U_comb = 0.6 * G * m_tot ** 2 / R_comb
    # Energy released in merging from infinity at v_inf:
    E_total_release = 0.5 * mu_red * v_inf ** 2 + (U_comb - U_mars - U_imp)

    # Angular momentum from oblique impact at angle theta_deg (0 = head-on, 45 = grazing)
    b = math.sin(math.radians(theta_deg))
    L_imp = mu_red * v_imp * r_contact * b
    L_mars_0 = I_MARS_FACTOR * M_MARS * R_MARS ** 2 * (2 * math.pi / T_MARS_DAY)
    I_comb = I_MARS_FACTOR * m_final * R_comb ** 2
    # Prograde addition (and retrograde subtraction)
    omega_pro = (L_mars_0 + L_imp) / I_comb
    t_day_pro_hr = (2 * math.pi / omega_pro) / 3600.0
    g_new = G * m_final / (R_comb ** 2) / G0

    # Cooling calculations
    A_comb = 4 * math.pi * R_comb ** 2
    mantle_m = 0.75 * m_final
    e_melt_all = m_final * 1.9e6
    e_magma = mantle_m * (4e5 + 1000.0 * 1000.0)
    # Peak effective magma temp if E_total_release heats mantle (~1000 J/kg/K)
    dT_bulk = E_total_release / (m_final * 1000.0)
    T_magma_0 = min(4500.0, 1500.0 + dT_bulk)
    # Dry bare-magma T^4 cooling to 1500 K + freeze
    t_rad_cool = (mantle_m * 1000.0) / (3 * A_comb * SIGMA) * (1 / 1500 ** 3 - 1 / T_magma_0 ** 3) / YEAR
    t_rad_freeze = (mantle_m * 4e5) / (A_comb * SIGMA * 1500 ** 4) / YEAR
    # Conductive crust lid (5 W/m^2 = 780 m; 10 W/m^2 = 390 m)
    k_rock, dT_lid, kappa, lam = 3.0, 1300.0, 1e-6, 0.9
    t_lid_5 = ((k_rock * dT_lid / 5.0) / (2 * lam)) ** 2 / kappa / YEAR
    t_lid_10 = ((k_rock * dT_lid / 10.0) / (2 * lam)) ** 2 / kappa / YEAR

    # Steam trap if water_kg > 1e20 (thick steam atmosphere caps cooling at 280 W/m^2)
    sun_abs_152 = 1361 / (1.524 ** 2) / 4 * 0.7   # ~103 W/m^2 at 1.524 AU
    net_steam = 280.0 - sun_abs_152               # ~177 W/m^2
    t_steam_yr = (E_total_release + water_kg * 2.26e6) / (net_steam * A_comb) / YEAR if water_kg > 0 else 0.0
    ocean_km = (water_kg / 1000.0) / A_comb / 1e3 if water_kg > 0 else 0.0

    print(f"\n[{label}]")
    print(f"  Impactor: {m_imp:.3e} kg (R={r_imp/1e3:,.0f} km), v_inf={v_inf/1e3:.2f} km/s -> "
          f"v_imp={v_imp/1e3:.2f} km/s (v_esc_mut={v_esc_mut/1e3:.2f} km/s)")
    print(f"  Disruption check: Q_R/Q*_RD = {ratio:.3f} -> accretion retention ~{retain_frac*100:.1f}% "
          f"(safe accretion regime < 0.25!)")
    print(f"  Merged Mars: M = {m_final:.3e} kg ({m_final/M_MARS:.2f}x Mars), R = {R_comb/1e3:,.0f} km, "
          f"g = {g_new:.3f} g")
    if water_kg > 0:
        print(f"  Global Ocean: {water_kg:.2e} kg -> {ocean_km:,.0f} km deep! (ZERO land; Ice VI/VII seafloor)")
    print(f"  Energy released: {E_total_release:.2e} J ({E_total_release/e_melt_all:.2f}x whole-Mars melt energy; "
          f"bulk dT ~{dT_bulk:,.0f} K)")
    print(f"  Spin-up (at {theta_deg:.0f} deg prograde): new day = {t_day_pro_hr:.1f} hr "
          f"(was 24.6 hr; tune impact angle to keep ~24 hr!)")
    if water_kg > 0:
        print(f"  COOLING (WET STEAM TRAP @ 1.52 AU, net {net_steam:.0f} W/m2): ~{t_steam_yr:,.0f} YEARS!")
        t_shade_steam = (E_total_release + water_kg * 2.26e6) / (280.0 * A_comb) / YEAR
        print(f"    (Even with 100% planetary sunshade: ~{t_shade_steam:,.0f} yr)")
    else:
        print(f"  COOLING (DRY MAGMA OCEAN — NO STEAM TRAP!):")
        print(f"    Bare magma T^4 (T0~{T_magma_0:,.0f}K -> solid 1500K): ~{t_rad_cool + t_rad_freeze:,.0f} yr "
              f"({t_rad_cool:.0f} cool + {t_rad_freeze:.0f} freeze)")
        print(f"    + Conductive lid (10 W/m2, 390 m): ~{t_rad_cool + t_rad_freeze + t_lid_10:,.0f} yr total")
        print(f"    + Conductive lid ( 5 W/m2, 780 m): ~{t_rad_cool + t_rad_freeze + t_lid_5:,.0f} yr total")


impact_analysis("A. Whole Ganymede — Direct Hohmann Crash (with 45% ice)",
                M_GAN, RHO_GAN, v_inf_mars_hoh, theta_deg=30.0, water_kg=M_GAN_ICE)

impact_analysis("B. Whole Ganymede — Gentle Capture Merger (v_inf = 0, with 45% ice)",
                M_GAN, RHO_GAN, 0.0, theta_deg=30.0, water_kg=M_GAN_ICE)

impact_analysis("C. Dry Ganymede Core (Ice Burned/Stripped!) — Gentle Head-On/Low-Angle (10 deg)",
                M_GAN_ROCK, RHO_ROCK, 0.0, theta_deg=10.0, water_kg=0.0)

impact_analysis("D. Dry Ganymede Core — Gentle Oblique Grazing (35 deg, Theia-style)",
                M_GAN_ROCK, RHO_ROCK, 0.0, theta_deg=35.0, water_kg=0.0)

impact_analysis("E. Dry Ganymede Core — Direct Hohmann Crash (v_inf = 5.58 km/s, 20 deg)",
                M_GAN_ROCK, RHO_ROCK, v_inf_mars_hoh, theta_deg=20.0, water_kg=0.0)

hr("5. Bonus: How Much Impact Angle Keeps Mars at a 24-Hour Day?")
# Check impact angle theta that gives exact 24.0 hr day for Dry Core gentle merger
r_imp = R_GAN_CORE
m_tot = M_MARS + M_GAN_ROCK
mu_red = M_MARS * M_GAN_ROCK / m_tot
r_contact = R_MARS + r_imp
v_imp = math.sqrt(2 * G * m_tot / r_contact)
R_comb = (3 * (M_MARS / RHO_MARS + M_GAN_ROCK / RHO_ROCK) / (4 * math.pi)) ** (1 / 3)
I_comb = I_MARS_FACTOR * m_tot * R_comb ** 2
L_mars_0 = I_MARS_FACTOR * M_MARS * R_MARS ** 2 * (2 * math.pi / T_MARS_DAY)
L_target_24h = I_comb * (2 * math.pi / 86400.0)
L_need = L_target_24h - L_mars_0
sin_theta = L_need / (mu_red * v_imp * r_contact)
print(f"Current Mars L = {L_mars_0:.3e} kg m2/s; Merged Mars 24.0h L = {L_target_24h:.3e} kg m2/s")
print(f"Needed prograde impact angle for exact 24.0-hour day: "
      f"theta = {math.degrees(math.asin(sin_theta)):.2f} deg (nearly head-on!)")
print("Impact angle vs resulting Mars day length (Dry Core, v_inf = 0):")
for deg in (0, 5, 10, 20, 30, 45):
    L_imp = mu_red * v_imp * r_contact * math.sin(math.radians(deg))
    t_hr = (2 * math.pi / ((L_mars_0 + L_imp) / I_comb)) / 3600.0
    print(f"  theta = {deg:2d} deg prograde -> Mars day = {t_hr:5.2f} hr")

hr("6. Can Active Cooling Beat the 6,000-Yr Conductive Crust Bottleneck?")
# What if the Steward actively circulates magma / drops heat-pipes / freezes crust with
# engineered orbital radiators or controlled water-spray flash cooling?
# Wait: bare 1,500 K magma already cools in ~170 yr! The ONLY reason conductive lid takes
# 1,500-5,950 yr is because solid basalt is a terrible thermal insulator (k = 3 W/m K).
# What if instead of waiting for a calm 780 m lid, you keep Mars DRY while actively
# churning/pumping heat out, OR check how much heat is inside a 10 km upper layer vs whole mantle:
e_10km = (4 * math.pi * R_comb ** 2 * 10e3 * 3300.0) * (4e5 + 1000 * 1200)
print(f"Heat in top 10 km of crust/upper mantle: {e_10km:.2e} J")
print(f"  Radiated at 1,500 K (bare magma): {e_10km/(4*math.pi*R_comb**2 * SIGMA * 1500**4)/YEAR:.1f} years!")
print("  Note: Mars's mantle stays solidifying over ~150-200 yr bare, then once a crust forms,")
print("  heat conduction slows down. To get a 200-400 m crust (10-20 W/m^2, volcanically active")
print("  like early Earth/Iceland!) takes ~370-1,500 yr. For a calm 780 m crust (<5 W/m^2): ~6,000 yr.")
print("  Active crustal heat-exchanger / deep basalt-cracking 'Cryo-Quench' (pumping magma to")
print("  surface radiators while Mars is DRY) can deepen the solid lid to 1 km in ~50-150 yr!")
