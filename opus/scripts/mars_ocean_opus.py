#!/usr/bin/env python3
"""How much water floods how much of Mars? Uses NASA's MOLA topography.

Data: MGS MOLA MEGDR 4 pixels/degree grid (megt90n000cb.img, 720 x 1440,
big-endian int16 metres relative to the areoid), from the PDS Geosciences Node:
https://pds-geosciences.wustl.edu/mgs/mgs-m-mola-5-megdr-l3-v1/mgsl_300x/meg004/

A copy lives in opus/data/mola/ (with its PDS label, megt90n000cb.lbl).

Run:  python3 mars_ocean_opus.py            (uses ../data/mola/megt90n000cb.img)
      python3 mars_ocean_opus.py /other/path/megt90n000cb.img

Simplifications: no crustal flexing under the water's weight, no ice caps,
and every basin below sea level fills (even enclosed ones like Hellas).
"""
import array
import bisect
import math
import os
import sys

DEFAULT_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "..", "data", "mola", "megt90n000cb.img")

ROWS, COLS = 720, 1440
R_MARS = 3.390e6
AREA = 4 * math.pi * R_MARS ** 2
GEL_PER_KG = 1 / (1000 * AREA)          # metres of global-equivalent layer per kg


def load(path):
    a = array.array("h")
    with open(path, "rb") as f:
        a.fromfile(f, ROWS * COLS)
    if sys.byteorder == "little":
        a.byteswap()                     # file is big-endian (MSB_INTEGER)
    # cell area ~ cos(latitude); rows run from +90 to -90
    cells = []
    for r in range(ROWS):
        lat = math.radians(90 - (r + 0.5) * 180 / ROWS)
        w = math.cos(lat)
        row = a[r * COLS:(r + 1) * COLS]
        cells.extend((h, w) for h in row)
    cells.sort()
    total_w = sum(w for _, w in cells)
    heights = [h for h, _ in cells]
    frac = []                            # cumulative area fraction below each cell
    vol = []                             # cumulative sum of area * height
    fw = fh = 0.0
    for h, w in cells:
        fw += w / total_w
        fh += h * w / total_w
        frac.append(fw)
        vol.append(fh)
    return heights, frac, vol


def at_level(level, heights, frac, vol):
    """Return (area fraction flooded, global-equivalent depth in m)."""
    i = bisect.bisect_left(heights, level)
    if i == 0:
        return 0.0, 0.0
    f = frac[i - 1]
    gel = level * f - vol[i - 1]         # sum over flooded cells of (level - h)*area
    return f, gel


def level_for(target, key, heights, frac, vol):
    lo, hi = -9000.0, 22000.0
    for _ in range(60):
        mid = (lo + hi) / 2
        f, g = at_level(mid, heights, frac, vol)
        if (f if key == "frac" else g) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def main():
    heights, frac, vol = load(sys.argv[1] if len(sys.argv) > 1 else DEFAULT_DATA)
    print(f"Elevation range {heights[0]} to {heights[-1]} m; "
          f"median {heights[len(heights)//2]} m (by cell, not area)")
    print("\nSea covering a chosen share of Mars:")
    print(f"{'cover':>6} {'sea level':>10} {'global-eq. depth':>17} {'water':>10} "
          f"{'Venus CO2 needed':>17} {'(+25% crust loss)':>18}")
    for cover in (0.25, 0.33, 0.40, 0.45, 0.50):
        lvl = level_for(cover, "frac", heights, frac, vol)
        f, gel = at_level(lvl, heights, frac, vol)
        water = gel / GEL_PER_KG
        co2 = water * 44 / 36
        print(f"{cover*100:5.0f}% {lvl:8.0f} m {gel:14.0f} m {water:10.1e} "
              f"{co2/4.6e20*100:15.0f}% {co2/0.75/4.6e20*100:17.0f}%")
    print("\nWhat earlier plans would have flooded:")
    for label, gel in (("northern-ocean plan", 330), ("50% of Venus' CO2", 1303),
                       ("50% of CO2, 25% lost to crust", 977)):
        lvl = level_for(gel, "gel", heights, frac, vol)
        f, _ = at_level(lvl, heights, frac, vol)
        print(f"  {label:32s} {gel:5d} m global-eq. -> sea level {lvl:6.0f} m, "
              f"covers {f*100:4.0f}% of Mars")


if __name__ == "__main__":
    main()
