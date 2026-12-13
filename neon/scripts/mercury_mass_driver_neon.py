#!/usr/bin/env python3
"""Engineering physics for bootstrapping & commissioning the first mass driver
on Mercury ("First Shot at the Terminator", Year +25, Era I — The Forge).

Run:  python3 neon/scripts/mercury_mass_driver_neon.py

Calculates:
  1. Mercury landing environment: gravity, escape/orbital speed, propulsive
     descent mass ratio (zero atmosphere!), solar flux (mean vs. perihelion),
     dayside/shadow thermal cliff, and sunrise terminator crawl speed.
  2. Prototype #1 ("Test Track One", 12 km, 1-tonne slug @ 10 km/s) vs.
     Full-scale Canon Forge Mass Drivers (108.4 km/s retrograde to Mars):
     acceleration, transit time, kinetic energy, average & peak GW pulse power,
     and bedrock recoil thrust.
  3. Real-world failure modes:
     - Thermal rail expansion & constrained buckling stress (sunlight leak!)
     - Stored energy release in a catastrophic superconducting coil quench (t TNT)
     - 10 km/s timing margins (microseconds per coil stage)
"""
import math

G = 6.674e-11
AU = 1.496e11
SIGMA = 5.67e-8
G0 = 9.80665

# Mercury physical constants
M_MERC = 3.301e23
R_MERC = 2.4397e6
A_MEAN_AU = 0.3871
A_PERI_AU = 0.3075
A_APH_AU = 0.4667
SOLAR_DAY_DAYS = 175.97         # Mercury synodic (solar) day in Earth days
SOLAR_CONST_1AU = 1361.0        # W/m^2

# Structural steel / iron-alloy rail properties
E_STEEL = 200e9                 # Young's modulus (Pa)
YIELD_STEEL = 400e6             # Yield strength (Pa)
ALPHA_STEEL = 12e-6             # Thermal expansion coeff (1/K)
TNT_J = 4.184e9                 # J per tonne of TNT


def hr(title: str) -> None:
    print(f"\n=== {title} " + "=" * max(4, 72 - len(title)))


hr("1. Mercury Landing Environment (Zero Atmosphere, 600 K Thermal Cliff)")
g_merc = G * M_MERC / R_MERC ** 2
v_esc = math.sqrt(2 * G * M_MERC / R_MERC)
v_orb_100 = math.sqrt(G * M_MERC / (R_MERC + 100e3))
dv_land = v_orb_100 * 1.15      # +15% gravity & hover losses for propulsive descent

print(f"Surface gravity:       {g_merc:.2f} m/s^2 ({g_merc/G0:.3f} g)")
print(f"Escape speed:          {v_esc/1e3:.2f} km/s | 100-km circular orbit: {v_orb_100/1e3:.2f} km/s")
print(f"Propulsive landing dv: {dv_land/1e3:.2f} km/s (zero air => zero aerobraking!)")
for prop, isp in (("Methalox (CH4/LOX)", 380.0), ("Hydrolox (LH2/LOX)", 455.0)):
    mr = math.exp(dv_land / (isp * G0))
    # Land a 500-tonne seed smelter + structural payload (dry lander = 12% of wet)
    payload_t = 500.0
    # m_wet = payload / (1/mr - 0.10)
    m_wet = payload_t / (1.0 / mr - 0.10)
    print(f"  {prop:20s} (Isp {isp:.0f}s): mass ratio {mr:.2f} -> landing 500 t payload needs {m_wet:,.0f} t in LMO")

for label, a_au in (("Aphelion (0.467 AU)", A_APH_AU),
                    ("Mean     (0.387 AU)", A_MEAN_AU),
                    ("Perihelion (0.308 AU)", A_PERI_AU)):
    flux = SOLAR_CONST_1AU / (a_au ** 2)
    # Subsolar blackbody equilibrium (albedo ~0.088, emissivity ~0.95)
    t_sub = (flux * (1 - 0.088) / (0.95 * SIGMA)) ** 0.25
    print(f"  {label}: {flux:6,.0f} W/m^2 ({flux/SOLAR_CONST_1AU:4.1f}x Earth) -> subsolar rock ~{t_sub:.0f} K ({t_sub-273:.0f} C)")

v_term_eq = 2 * math.pi * R_MERC / (SOLAR_DAY_DAYS * 86400.0)
for lat_deg in (0, 60, 75, 82):
    v_lat = v_term_eq * math.cos(math.radians(lat_deg))
    print(f"  Sunrise terminator crawl at {lat_deg:2d} deg lat: {v_lat:.2f} m/s ({v_lat*3.6:.2f} km/h)")

hr("2. Prototype #1 ('Test Track One') vs. Full-Scale Canon Forge Drivers")
# Prototype #1: 12 km coilgun firing a 1,000 kg sintered iron test billet at 10 km/s
L_proto = 12e3
v_proto = 10e3
m_proto = 1000.0
eta_coil = 0.85
a_proto = v_proto ** 2 / (2 * L_proto)
t_proto = v_proto / a_proto
ke_proto = 0.5 * m_proto * v_proto ** 2
e_elec_proto = ke_proto / eta_coil
p_avg_proto = e_elec_proto / t_proto
f_recoil_proto = m_proto * a_proto
p_peak_proto = f_recoil_proto * v_proto / eta_coil
v_inf_proto = math.sqrt(v_proto ** 2 - v_esc ** 2)

print("[Prototype #1 — Year +25, Polar Crater Rim Trench]")
print(f"  Track length:    {L_proto/1e3:.1f} km | Slug mass: {m_proto:,.0f} kg | Muzzle speed: {v_proto/1e3:.1f} km/s")
print(f"  Post-escape v_inf: {v_inf_proto/1e3:.2f} km/s (clears Mercury easily, enters heliocentric orbit)")
print(f"  Acceleration:    {a_proto:,.0f} m/s^2 ({a_proto/G0:,.0f} g) | Transit time: {t_proto:.2f} s")
print(f"  Kinetic energy:  {ke_proto/1e9:.1f} GJ | Electrical pulse (@85%): {e_elec_proto/1e9:.1f} GJ ({e_elec_proto/TNT_J:.1f} t TNT equiv)")
print(f"  Pulse power:     avg {p_avg_proto/1e9:.1f} GW | peak at muzzle {p_peak_proto/1e9:.1f} GW")
print(f"  Recoil thrust:   {f_recoil_proto/1e6:.2f} MN ({f_recoil_proto/G0/1e3:,.0f} tonnes-force along bedrock anchors)")
print(f"  Stage timing:    at 10 km/s, 10 cm coil spacing passes in {0.10/v_proto*1e6:.1f} microseconds!")

print("\n[Full-Scale Canon Forge Mass Drivers — 108.4 km/s Retrograde to Mars]")
v_full = 108.4e3
for g_load in (1000, 3000, 5000, 10000):
    a = g_load * G0
    L = v_full ** 2 / (2 * a)
    t = v_full / a
    print(f"  At {g_load:5,d} g: track length = {L/1e3:6.1f} km, transit time = {t:4.2f} s")

hr("3. Failure Mode: Sunlight Leak -> Thermal Rail Buckling (Sector 7)")
# Suppose a torn aluminized Mylar sun-foil exposes a 500 m or 1,000 m rail section to +400 K swing (100 K -> 500 K)
dT_leak = 400.0
for span_m in (100.0, 500.0, 1000.0):
    dL = span_m * ALPHA_STEEL * dT_leak
    stress = E_STEEL * ALPHA_STEEL * dT_leak
    # If pinned at both ends, small-bow lateral deflection of a buckled arc:
    # arc length s = L + dL, bow height h ~ sqrt(3/8 * L * dL)
    bow_m = math.sqrt(3.0 / 8.0 * span_m * dL)
    print(f"  Exposed {span_m:6.0f} m rail (+{dT_leak:.0f} K): free expansion = {dL*100:6.1f} cm ({dL:.2f} m)")
    print(f"    Constrained stress = {stress/1e6:.0f} MPa ({stress/YIELD_STEEL:.1f}x steel yield!) -> lateral bow ~{bow_m:.2f} m!")

# Even a tiny +15 K gradient across a 10 m segment:
dL_10 = 10.0 * ALPHA_STEEL * 15.0
bow_10 = math.sqrt(3.0 / 8.0 * 10.0 * dL_10)
print(f"  Even a +15 K warm spot over 10 m bows the rail by {bow_10*1e3:.1f} mm (sabot air-gap is only ~5 mm!)")

hr("4. Failure Mode: Superconducting Quench Energy & Vacuum Flashover")
# Stored energy in the 12 km capacitor/flywheel bank + active coil magnetic energy
print(f"Total shot energy in capacitor bank: {e_elec_proto/1e9:.1f} GJ = {e_elec_proto/TNT_J:.1f} tonnes of TNT")
print(f"Just 10% dumped into a quenched 20 m rail section = {0.10*e_elec_proto/TNT_J:.2f} tonnes TNT (instant rail vaporization)")
# Liquid nitrogen needed to emergency-chill 200 tonnes of overheated steel rail by 250 K:
# steel cp ~ 480 J/kg/K; LN2 latent + sensible cooling (~199 kJ/kg + 1040*(300-77) ~ 431 kJ/kg)
m_rail_hot = 200e3          # 200 t of steel in a 500 m rail section
q_cool = m_rail_hot * 480.0 * 250.0
m_ln2 = q_cool / 431e3
print(f"Emergency LN2 quench-cool of 200 t rail (-250 K): removes {q_cool/1e9:.1f} GJ -> needs {m_ln2/1e3:.1f} tonnes of LN2")
