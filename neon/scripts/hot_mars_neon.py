#!/usr/bin/env python3
"""Physics of "Hot Mars": crashing the Jovian Stream + Mercury retrograde rock
directly onto Mars without orbital Ring catchers.

Run:  python3 neon/scripts/hot_mars_neon.py

Quantifies:
  1. Surface heat flux & blackbody equilibrium temperature during bombardment
     (1,000 to 20,000 yr delivery windows).
  2. Brightness of glowing molten Mars as seen from Earth (at 0.20 AU opposition).
  3. Impact erosion risk: slug specific kinetic energy vs. Mars gravitational
     binding energy, plus thermal velocity of silicate rock vapor (SiO) vs.
     Mars escape speed.
  4. Post-bombardment cool-down: whole-mantle magma solidification, conductive
     solid-crust lid thickness for safe oceans (<5 W/m^2 leak), and the steam
     atmosphere trap (~280 W/m^2 Simpson-Nakajima runaway ceiling).
  5. Direct comparison: Hot Mars (no catchers) vs. Cold Mars (The Ring).
"""
import math

G = 6.674e-11
AU = 1.496e11
YEAR = 3.156e7
SIGMA = 5.67e-8
L_SUN = 3.828e26
K_B = 1.380649e-23
AMU = 1.660539e-27

# Mars parameters (matching neon/scripts/mercury_rock_mars_neon.py & opus/scripts/big_mars_opus.py)
M_MARS_0, R_MARS_0 = 6.420e23, 3.390e6
M_JUP_ROCK = 2.743e23       # Io + Europa + ice-stripped Ganymede & Callisto
M_MERC_ROCK = 4.203e22      # Mercury retrograde iron-rich rock (coupled spiral)
M_ADDED = M_JUP_ROCK + M_MERC_ROCK
M_MARS_1 = M_MARS_0 + M_ADDED
R_MARS_1 = 3.938e6
A_AVG = 4 * math.pi * ((R_MARS_0 + R_MARS_1) / 2) ** 2
A_NEW = 4 * math.pi * R_MARS_1 ** 2

# Arrival speeds & kinetic energy from coupled 2-planet spiral (q_jup = 0.64 AU)
V_ARR_JUP = 22.1e3          # m/s (Jovian Stream at q = 0.64 AU + Mars escape)
V_ARR_MERC = 45.0e3         # m/s (Mercury retrograde head-on average + Mars escape)
E_JUP = 0.5 * M_JUP_ROCK * V_ARR_JUP ** 2
E_MERC = 0.5 * M_MERC_ROCK * V_ARR_MERC ** 2
E_TOTAL = E_JUP + E_MERC    # ~1.10e32 J (matches 3.50e21 W * 1,000 yr)

# Melt / magma properties (matching opus/scripts/big_mars_opus.py)
E_MELT_PER_KG = 1.9e6       # J/kg to heat & melt silicate rock (c_p*dT + L_f)
E_BURIED = M_ADDED * E_MELT_PER_KG
E_MELT_ALL = M_MARS_1 * E_MELT_PER_KG


def hr(title):
    print(f"\n=== {title} " + "=" * max(4, 72 - len(title)))


hr("1. Impact Energy & Surface Temperature (No Ring Catchers)")
print(f"Combined rock delivered: {M_ADDED:.3e} kg "
      f"(Jovian {M_JUP_ROCK:.2e} kg @ {V_ARR_JUP/1e3:.1f} km/s + "
      f"Mercury {M_MERC_ROCK:.2e} kg @ {V_ARR_MERC/1e3:.1f} km/s)")
print(f"Total kinetic energy:    {E_TOTAL:.2e} J  "
      f"({E_TOTAL/E_MELT_ALL:.0f}x the energy to melt ALL of new Mars!)")
print(f"Absorbed heating added rock to magma: {E_BURIED:.2e} J ({E_BURIED/E_TOTAL*100:.2f}% of E_total)")
print(f"\n{'Window':>10} {'Power':>11} {'Surf Flux':>13} {'T_surf':>8} {'State':>20} {'vs Full Moon':>14}")
for yrs in (1000, 2000, 5000, 10000, 20000):
    t = yrs * YEAR
    P = (E_TOTAL - E_BURIED) / t
    flux = P / A_AVG
    T = (flux / SIGMA) ** 0.25
    # Brightness from Earth at 0.20 AU opposition (Full Moon = 1/400,000 of Sun at 1 AU)
    moon_ratio = (P / (0.20 ** 2)) / L_SUN * 4e5
    if T > 3000:
        state = "Rock vapor / starlike"
    elif T > 1800:
        state = "Boiling magma ocean"
    else:
        state = "Global lava ocean"
    print(f"{yrs:>7,} yr {P:>10.2e}W {flux/1e3:>10,.0f} kW/m2 {T:>6,.0f} K {state:>20} {moon_ratio:>12.1f}x")

hr("2. Hypervelocity Impact Erosion & Rock-Vapor Escape")
v_esc_0 = math.sqrt(2 * G * M_MARS_0 / R_MARS_0)
v_esc_1 = math.sqrt(2 * G * M_MARS_1 / R_MARS_1)
e_bind_1 = 0.5 * v_esc_1 ** 2
print(f"Mars escape velocity: {v_esc_0/1e3:.2f} -> {v_esc_1/1e3:.2f} km/s "
      f"(binding energy {e_bind_1/1e6:.1f} MJ/kg at final mass)")
print(f"  Jovian slug  ({V_ARR_JUP/1e3:4.1f} km/s): {0.5*V_ARR_JUP**2/1e6:6.1f} MJ/kg = "
      f"{0.5*V_ARR_JUP**2/e_bind_1:4.1f}x Mars escape energy per kg")
print(f"  Mercury slug ({V_ARR_MERC/1e3:4.1f} km/s): {0.5*V_ARR_MERC**2/1e6:6.1f} MJ/kg = "
      f"{0.5*V_ARR_MERC**2/e_bind_1:4.1f}x Mars escape energy per kg")

# Thermal speed & Jeans escape parameter lambda = (v_esc / v_mp)^2 for SiO (44 amu) and H2O (18 amu)
T_1k = ((E_TOTAL - E_BURIED) / (1000 * YEAR) / A_AVG / SIGMA) ** 0.25
print(f"\nThermal escape check at T = {T_1k:,.0f} K (Jeans parameter < 6 => rapid hydrodynamic blowoff):")
for species, mass_amu in (("SiO rock vapor", 44), ("O2 gas", 32), ("H2O steam", 18)):
    v_mp = math.sqrt(2 * K_B * T_1k / (mass_amu * AMU))
    lam = (v_esc_1 / v_mp) ** 2
    print(f"  {species:16s} ({mass_amu:2d} amu): v_mp = {v_mp/1e3:.2f} km/s, "
          f"v_esc/v_mp = {v_esc_1/v_mp:.2f}, Jeans lambda = {lam:.1f}")

hr("3. Post-Bombardment Cool-Down Time (After the Last Slug Hits)")
mantle_mass = 0.75 * M_MARS_1
cp_rock = 1000.0
latent_rock = 4e5
e_magma = mantle_mass * (latent_rock + cp_rock * 1000)   # freeze + cool ~1,000 K (same formula as Opus)

# Bare-magma T^4 radiative cooling (while dense solid basalt sinks/founders and exposes hot lava)
# dT/dt = -A*sigma*T^4 / (M_mantle*cp) => t = (M*cp)/(3*A*sigma) * (1/T2^3 - 1/T1^3)
t_rad_cool = (mantle_mass * cp_rock) / (3 * A_NEW * SIGMA) * (1 / 1500 ** 3 - 1 / T_1k ** 3) / YEAR
t_rad_freeze = (mantle_mass * latent_rock) / (A_NEW * SIGMA * 1500 ** 4) / YEAR
t_bare_total = t_rad_cool + t_rad_freeze

# Conductive solid crust lid once a stable rock shell stops T^4 from seeing the 1,500 K interior:
# q = k*dT/d, t = (d / (2*lam))^2 / kappa (Stefan problem, Opus §6)
k_rock, dT, kappa, lam_stefan = 3.0, 1300.0, 1e-6, 0.9

# If water hits molten rock -> steam cloud top radiates at T_eff = (280/sigma)^0.25 = 265 K, NOT 1,500 K!
t_eff_steam = (280.0 / SIGMA) ** 0.25
sun_abs_12 = 1361 / (1.20 ** 2) / 4 * 0.7
net_steam = 280.0 - sun_abs_12
t_steam_magma = e_magma / (net_steam * A_NEW) / YEAR
t_steam_gross = e_magma / (280.0 * A_NEW) / YEAR

print(f"Whole-mantle magma ocean heat (~75% of new Mars): {e_magma:.2e} J")
print(f"  Phase A — Bare magma T^4 cooling (4,358->1,500 K): ~{t_rad_cool:,.0f} yr + latent freeze ~{t_rad_freeze:,.0f} yr "
      f"= ~{t_bare_total:,.0f} yr")
print("  Phase B — Conductive solid crust lid (once T^4 sees cool rock instead of 1,500 K lava):")
print(f"    {'Allowed leak q':>15} {'Crust thickness d':>19} {'Conductive wait':>17} {'Total dry (A+B)':>17}")
for q_allow in (5, 10, 20, 50):
    d_q = k_rock * dT / q_allow
    t_q = (d_q / (2 * lam_stefan)) ** 2 / kappa / YEAR
    print(f"    {q_allow:>10d} W/m2 {d_q:>16,.0f} m {t_q:>14,.0f} yr {t_bare_total + t_q:>14,.0f} yr")
print(f"  Phase C — Wet steam trap (clouds radiate at T_eff = {t_eff_steam:.1f} K => 280 W/m^2 cap, "
      f"net {net_steam:.0f} W/m^2 at 1.2 AU):")
print(f"    ~{t_steam_magma:,.0f} yr (or ~{t_steam_gross:,.0f} yr even under a full-planet sunshade)")

hr("4. Bonus Opportunity Cost: Lost Energy & Unsculpted Terrain")
print(f"Ring electromagnetic recovery available over 1,000 yr: {E_TOTAL/(1000*YEAR):.2e} W")
print(f"  = {E_TOTAL/1.75e32*100:.0f}% of Mercury's entire mass-driver energy, OR "
      f"{E_TOTAL/3.10e31:.1f}x Jupiter's entire Unmaking launch energy!")
print("  Crashing rocks throws 100% of that energy away as destructive heat.")
