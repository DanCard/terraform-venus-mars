#!/usr/bin/env python3
"""Render a theatrical 1920x1080 24fps labeled Solar System zoom-in animation into Mars.

Pure CPU rendering (NumPy + Pillow -> ffmpeg) so it never competes with GPU jobs.
Resolves all paths relative to this script's location (neon/scripts/ -> neon/).

Output:
  neon/clips/clip_00_solar_zoom.mp4
"""

from __future__ import annotations

import argparse
import math
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

NEON_DIR = Path(__file__).resolve().parent.parent
CLIPS_DIR = NEON_DIR / "clips"

WIDTH = 1920
HEIGHT = 1080
FPS = 24
DURATION = 5.8
TOTAL_FRAMES = int(round(DURATION * FPS))

FONT_LIGHT = "/usr/share/fonts/truetype/noto/NotoSans-Light.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FONT_FALLBACK = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    path = FONT_BOLD if bold else FONT_LIGHT
    if not Path(path).exists():
        path = FONT_FALLBACK
    return ImageFont.truetype(path, size=size)


def smoothstep(edge0: float, edge1: float, x: float) -> float:
    t = max(0.0, min(1.0, (x - edge0) / max(1e-6, edge1 - edge0)))
    return t * t * (3.0 - 2.0 * t)


def smootherstep(edge0: float, edge1: float, x: float) -> float:
    t = max(0.0, min(1.0, (x - edge0) / max(1e-6, edge1 - edge0)))
    return t * t * t * (t * (t * 6.0 - 15.0) + 10.0)


def make_starfield(seed: int = 42) -> np.ndarray:
    rng = np.random.default_rng(seed)
    bg = np.zeros((HEIGHT, WIDTH, 3), dtype=np.float32)

    # Subtle deep-space radial cosmic glow
    yy, xx = np.mgrid[0:HEIGHT, 0:WIDTH].astype(np.float32)
    nx = (xx - WIDTH * 0.5) / (WIDTH * 0.55)
    ny = (yy - HEIGHT * 0.5) / (HEIGHT * 0.55)
    r2 = nx * nx + ny * ny
    bg[:, :, 0] += 8.0 * np.exp(-r2 * 1.8)
    bg[:, :, 1] += 11.0 * np.exp(-r2 * 1.5)
    bg[:, :, 2] += 18.0 * np.exp(-r2 * 1.2)

    # Star layers
    for count, br_lo, br_hi, radius in ((900, 45, 130, 0), (220, 120, 220, 1), (35, 190, 255, 2)):
        xs = rng.integers(0, WIDTH, size=count)
        ys = rng.integers(0, HEIGHT, size=count)
        br = rng.uniform(br_lo, br_hi, size=count)
        tint = rng.uniform(-18, 22, size=(count, 3))
        for x, y, b, dt in zip(xs, ys, br, tint):
            col = np.clip(np.array([b, b, b]) + dt, 0, 255)
            if radius == 0:
                bg[y, x] = np.maximum(bg[y, x], col)
            else:
                y0, y1 = max(0, y - radius), min(HEIGHT, y + radius + 1)
                x0, x1 = max(0, x - radius), min(WIDTH, x + radius + 1)
                for py in range(y0, y1):
                    for px in range(x0, x1):
                        d = math.hypot(px - x, py - y)
                        if d <= radius + 0.35:
                            w = max(0.0, 1.0 - d / (radius + 0.55))
                            bg[py, px] = np.maximum(bg[py, px], col * w)
    return np.clip(bg, 0, 255).astype(np.uint8)


def add_glow(canvas: np.ndarray, cx: float, cy: float, radius: float, color: tuple[int, int, int], strength: float = 1.0) -> None:
    if radius < 1.0 or strength <= 0.001:
        return
    pad = int(math.ceil(radius * 4.2))
    x0 = max(0, int(cx) - pad)
    x1 = min(WIDTH, int(cx) + pad + 1)
    y0 = max(0, int(cy) - pad)
    y1 = min(HEIGHT, int(cy) + pad + 1)
    if x0 >= x1 or y0 >= y1:
        return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    r_norm = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / radius
    d2 = r_norm * r_norm
    window = np.clip(1.0 - (r_norm / 4.2) ** 4, 0.0, 1.0)
    falloff = (np.exp(-d2 * 1.6) * 0.72 + np.exp(-d2 * 0.42) * 0.28) * window * strength
    patch = canvas[y0:y1, x0:x1].astype(np.float32)
    for c in range(3):
        patch[:, :, c] += falloff * color[c]
    canvas[y0:y1, x0:x1] = np.clip(patch, 0, 255).astype(np.uint8)


def world_to_screen(wx: float, wy: float, cam_x: float, cam_y: float, scale: float, tilt: float) -> tuple[float, float]:
    dx = wx - cam_x
    dy = (wy - cam_y) * tilt
    return WIDTH * 0.5 + dx * scale, HEIGHT * 0.5 + dy * scale


def sample_orbit_points(radius: float, cam_x: float, cam_y: float, scale: float, tilt: float, steps: int = 220) -> list[tuple[float, float]]:
    pts = []
    for i in range(steps + 1):
        a = 2.0 * math.pi * i / steps
        pts.append(world_to_screen(radius * math.cos(a), radius * math.sin(a), cam_x, cam_y, scale, tilt))
    return pts


def draw_dashed_orbit(draw: ImageDraw.ImageDraw, radius: float, cam_x: float, cam_y: float, scale: float, tilt: float, color: tuple[int, int, int, int], width: int = 2) -> None:
    segs = 90
    for i in range(0, segs, 2):
        a0 = 2.0 * math.pi * i / segs
        a1 = 2.0 * math.pi * (i + 1) / segs
        p0 = world_to_screen(radius * math.cos(a0), radius * math.sin(a0), cam_x, cam_y, scale, tilt)
        p1 = world_to_screen(radius * math.cos(a1), radius * math.sin(a1), cam_x, cam_y, scale, tilt)
        draw.line([p0, p1], fill=color, width=width)


def bezier_point(p0, p1, p2, p3, t: float) -> tuple[float, float]:
    u = 1.0 - t
    x = u**3 * p0[0] + 3 * u**2 * t * p1[0] + 3 * u * t**2 * p2[0] + t**3 * p3[0]
    y = u**3 * p0[1] + 3 * u**2 * t * p1[1] + 3 * u * t**2 * p2[1] + t**3 * p3[1]
    return x, y


def draw_planet_sphere(draw: ImageDraw.ImageDraw, cx: float, cy: float, r: float, base_col: tuple[int, int, int], highlight: tuple[int, int, int]) -> None:
    if r < 1.2:
        return
    # Base disc
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=base_col + (255,))
    # Lit crescent highlight toward Sun/upper-left
    hr = r * 0.65
    hx = cx - r * 0.24
    hy = cy - r * 0.22
    draw.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=highlight + (115,))
    # Rim outline
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=highlight + (180,), width=max(1, int(r * 0.06)))


def draw_label(
    draw: ImageDraw.ImageDraw,
    sx: float,
    sy: float,
    dx: float,
    dy: float,
    title: str,
    subtitle: str,
    accent: tuple[int, int, int],
    alpha: float,
    font_main: ImageFont.FreeTypeFont,
    font_sub: ImageFont.FreeTypeFont,
) -> None:
    if alpha <= 0.02:
        return
    a = int(255 * max(0.0, min(1.0, alpha)))
    lx = sx + dx
    ly = sy + dy
    # Leader line
    draw.line([(sx, sy), (lx, ly)], fill=accent + (int(a * 0.65),), width=2)
    draw.ellipse([lx - 3, ly - 3, lx + 3, ly + 3], fill=accent + (a,))

    tx = lx + (12 if dx >= 0 else -12)
    align_right = dx < 0

    tb = draw.textbbox((0, 0), title, font=font_main)
    tw = tb[2] - tb[0]
    sb = draw.textbbox((0, 0), subtitle, font=font_sub)
    sw = sb[2] - sb[0]

    draw_x = tx - tw if align_right else tx
    sub_x = tx - sw if align_right else tx

    # Clean dark backing shadow for crisp legibility
    draw.text((draw_x + 2, ly - 24 + 2), title, font=font_main, fill=(0, 0, 0, int(a * 0.85)))
    draw.text((draw_x, ly - 24), title, font=font_main, fill=(245, 248, 255, a))
    if subtitle:
        draw.text((sub_x + 2, ly + 6 + 2), subtitle, font=font_sub, fill=(0, 0, 0, int(a * 0.8)))
        draw.text((sub_x, ly + 6), subtitle, font=font_sub, fill=accent + (int(a * 0.92),))


def render_frame(frame_idx: int, starfield: np.ndarray, fonts: dict) -> np.ndarray:
    t = frame_idx / FPS
    p = t / DURATION  # 0..1

    # Planet orbital positions (world units, visually spaced to fit inner system + Jupiter cleanly)
    # Place Earth clearly on left-foreground, Mars clearly on right-midground so zoom compares Mars vs Earth!
    a_merc = -0.85 + t * 0.28
    a_venus = 0.62 + t * 0.14
    a_earth = 2.48 + t * 0.08
    a_mars = -0.22 + t * 0.055
    a_jup = -2.25 + t * 0.02

    r_merc = 1.10
    r_venus = 1.90
    r_earth = 2.85
    r_mars_old = 4.45  # 1.52 AU original orbit ghost
    r_mars = 3.72      # 1.20 AU terraforming target orbit
    r_jup = 6.15

    pos_merc = (r_merc * math.cos(a_merc), r_merc * math.sin(a_merc))
    pos_venus = (r_venus * math.cos(a_venus), r_venus * math.sin(a_venus))
    pos_earth = (r_earth * math.cos(a_earth), r_earth * math.sin(a_earth))
    pos_mars = (r_mars * math.cos(a_mars), r_mars * math.sin(a_mars))
    pos_jup = (r_jup * math.cos(a_jup), r_jup * math.sin(a_jup))

    # Camera choreography:
    # 0.0s - 2.1s: sweeping wide Solar System view (all 5 planets labeled)
    # 2.1s - 5.8s: smooth cinematic zoom directly onto MARS (Earth slides gracefully off left!)
    z = smootherstep(2.0, 5.5, t)
    cam_x = pos_mars[0] * z
    cam_y = pos_mars[1] * z
    # Exponential scale interpolation feels like a true optical camera dolly-in
    scale = 128.0 * ((860.0 / 128.0) ** z)
    tilt = 0.45 + 0.14 * z

    frame = starfield.copy()

    # Volumetric glows on NumPy array before vector overlays
    sun_sx, sun_sy = world_to_screen(0.0, 0.0, cam_x, cam_y, scale, tilt)
    add_glow(frame, sun_sx, sun_sy, max(24.0, 0.58 * scale), (255, 200, 110), strength=0.95)
    add_glow(frame, sun_sx, sun_sy, max(10.0, 0.22 * scale), (255, 245, 210), strength=1.0)

    earth_sx, earth_sy = world_to_screen(*pos_earth, cam_x, cam_y, scale, tilt)
    mars_sx, mars_sy = world_to_screen(*pos_mars, cam_x, cam_y, scale, tilt)
    venus_sx, venus_sy = world_to_screen(*pos_venus, cam_x, cam_y, scale, tilt)
    merc_sx, merc_sy = world_to_screen(*pos_merc, cam_x, cam_y, scale, tilt)
    jup_sx, jup_sy = world_to_screen(*pos_jup, cam_x, cam_y, scale, tilt)

    add_glow(frame, earth_sx, earth_sy, max(14.0, 0.24 * scale), (70, 165, 255), strength=0.65)
    add_glow(frame, mars_sx, mars_sy, max(18.0, 0.34 * scale), (235, 95, 50), strength=0.80)
    add_glow(frame, venus_sx, venus_sy, max(12.0, 0.20 * scale), (245, 195, 115), strength=0.55)
    add_glow(frame, jup_sx, jup_sy, max(22.0, 0.35 * scale), (210, 155, 100), strength=0.55)

    # RGBA overlay layer for crisp orbits, trajectories, planets, and HUD typography
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay, "RGBA")

    # Orbits
    orbit_specs = [
        (r_merc, (150, 170, 195, 70), 2),
        (r_venus, (240, 195, 120, 90), 2),
        (r_earth, (90, 180, 255, 145), 3),
        (r_mars, (245, 115, 75, 165), 3),
        (r_jup, (195, 155, 110, 75), 2),
    ]
    for rad, col, lw in orbit_specs:
        pts = sample_orbit_points(rad, cam_x, cam_y, scale, tilt)
        draw.line(pts, fill=col, width=lw)

    # Mars old 1.52 AU ghost orbit (dashed) showing inward shift!
    draw_dashed_orbit(draw, r_mars_old, cam_x, cam_y, scale, tilt, (220, 100, 70, 85), width=2)

    # Animated Transfer Streams:
    # 1. THE LANE (Venus CO2 -> Mars, crossing Earth's orbit!)
    lane_ctrl1 = (pos_venus[0] * 0.4 + pos_mars[0] * 0.55, pos_venus[1] + 1.15)
    lane_ctrl2 = (pos_mars[0] * 0.92, pos_mars[1] + 0.95)
    lane_pts = [
        world_to_screen(*bezier_point(pos_venus, lane_ctrl1, lane_ctrl2, pos_mars, i / 80), cam_x, cam_y, scale, tilt)
        for i in range(81)
    ]
    draw.line(lane_pts, fill=(130, 230, 255, 130), width=3)
    for k in range(7):
        u = ((t * 0.45 + k / 7.0) % 1.0)
        px, py = world_to_screen(*bezier_point(pos_venus, lane_ctrl1, lane_ctrl2, pos_mars, u), cam_x, cam_y, scale, tilt)
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(210, 250, 255, 235))

    # 2. THE STREAM (Jupiter moon rock diving inside inner system -> Mars head-on!)
    st_ctrl1 = (-1.8, -3.4)
    st_ctrl2 = (1.5, -2.5)
    stream_pts = [
        world_to_screen(*bezier_point(pos_jup, st_ctrl1, st_ctrl2, pos_mars, i / 100), cam_x, cam_y, scale, tilt)
        for i in range(101)
    ]
    draw.line(stream_pts, fill=(255, 155, 65, 135), width=3)
    for k in range(10):
        u = ((t * 0.38 + k / 10.0) % 1.0)
        px, py = world_to_screen(*bezier_point(pos_jup, st_ctrl1, st_ctrl2, pos_mars, u), cam_x, cam_y, scale, tilt)
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 215, 135, 240))

    # Draw Sun core
    sun_r = max(12.0, 0.19 * scale)
    draw.ellipse([sun_sx - sun_r, sun_sy - sun_r, sun_sx + sun_r, sun_sy + sun_r], fill=(255, 248, 220, 255))

    # Draw Planets (scaling smoothly as we zoom into Mars!)
    draw_planet_sphere(draw, merc_sx, merc_sy, max(5.0, 0.055 * scale), (165, 170, 180), (225, 230, 240))
    draw_planet_sphere(draw, venus_sx, venus_sy, max(8.0, 0.095 * scale), (220, 175, 100), (255, 232, 175))
    draw_planet_sphere(draw, earth_sx, earth_sy, max(10.0, 0.11 * scale), (38, 125, 225), (145, 215, 255))
    draw_planet_sphere(draw, jup_sx, jup_sy, max(16.0, 0.18 * scale), (195, 145, 95), (242, 210, 165))

    # Draw MARS with its glowing orange orbital Ring (grows crisp & dramatic as camera zooms in!)
    mars_r = max(9.0, 0.115 * scale)
    # Back half of Mars orbital Ring
    ring_rx = mars_r * 1.75
    ring_ry = mars_r * 0.58
    draw.arc(
        [mars_sx - ring_rx, mars_sy - ring_ry, mars_sx + ring_rx, mars_sy + ring_ry],
        start=180,
        end=360,
        fill=(255, 145, 55, int(140 + 100 * z)),
        width=max(2, int(2 + 4 * z)),
    )
    draw_planet_sphere(draw, mars_sx, mars_sy, mars_r, (195, 72, 42), (245, 140, 95))
    # Front half of Mars orbital Ring
    draw.arc(
        [mars_sx - ring_rx, mars_sy - ring_ry, mars_sx + ring_rx, mars_sy + ring_ry],
        start=0,
        end=180,
        fill=(255, 175, 75, int(180 + 75 * z)),
        width=max(2, int(2 + 5 * z)),
    )

    # Crisp tactical target reticle around MARS during zoom
    ret_alpha = int(200 * smoothstep(0.8, 2.0, t) * (1.0 - smoothstep(4.8, 5.6, t)))
    if ret_alpha > 5:
        rr = mars_r * 2.15
        for ang in (20, 110, 200, 290):
            draw.arc([mars_sx - rr, mars_sy - rr, mars_sx + rr, mars_sy + rr], start=ang, end=ang + 50, fill=(255, 130, 80, ret_alpha), width=2)

    # Labels (fade outer-planet labels cleanly as we zoom in; keep EARTH visible until offscreen and MARS crisp!)
    outer_alpha = smoothstep(0.25, 0.9, t) * (1.0 - smoothstep(2.4, 3.4, t))
    earth_alpha = smoothstep(0.25, 0.9, t) * (1.0 - smoothstep(3.2, 4.1, t))
    mars_alpha = smoothstep(0.25, 0.9, t) * (1.0 - smoothstep(5.1, 5.75, t))

    draw_label(draw, merc_sx, merc_sy, 42, -52, "MERCURY", "THE FORGE · 0.39 AU", (190, 210, 235), outer_alpha, fonts["sm_b"], fonts["xs"])
    draw_label(draw, venus_sx, venus_sy, 55, 62, "VENUS", "THE LANE · 0.72 AU", (245, 200, 120), outer_alpha, fonts["sm_b"], fonts["xs"])
    draw_label(draw, earth_sx, earth_sy, -70, 58, "EARTH", "1.00 AU", (110, 200, 255), earth_alpha, fonts["md_b"], fonts["sm"])
    draw_label(draw, jup_sx, jup_sy, -55, -52, "JUPITER", "THE UNMAKING · 5.20 AU", (235, 175, 110), outer_alpha, fonts["sm_b"], fonts["xs"])

    mars_dx = 70 + int(mars_r * 1.15)
    mars_dy = -55 - int(mars_r * 0.45)
    draw_label(
        draw,
        mars_sx + mars_r * 0.7,
        mars_sy - mars_r * 0.35,
        mars_dx - mars_r * 0.7,
        mars_dy + mars_r * 0.35,
        "MARS",
        "1.52 TO 1.20 AU · TERRAFORMING TARGET",
        (255, 135, 85),
        mars_alpha,
        fonts["lg_b"],
        fonts["sm"],
    )

    # Top-left clean cinema header
    hdr_alpha = int(235 * smoothstep(0.2, 0.9, t) * (1.0 - smoothstep(4.9, 5.7, t)))
    if hdr_alpha > 5:
        draw.text((76, 58), "INNER SOLAR SYSTEM", font=fonts["hdr"], fill=(245, 248, 255, hdr_alpha))
        draw.text((76, 98), "THE LONG GARDEN  ·  ORBITAL ARCHITECTURE", font=fonts["subhdr"], fill=(165, 195, 225, int(hdr_alpha * 0.85)))

    # Subtle fade in at start & clean cut/fade at end
    comp = Image.alpha_composite(Image.fromarray(frame).convert("RGBA"), overlay).convert("RGB")
    out = np.asarray(comp, dtype=np.float32)
    fade_in = smoothstep(0.0, 0.55, t)
    fade_out = 1.0 - smoothstep(DURATION - 0.35, DURATION, t)
    out *= fade_in * fade_out
    return np.clip(out, 0, 255).astype(np.uint8)


def main() -> int:
    parser = argparse.ArgumentParser(description="Render labeled Solar System zoom-in to Mars.")
    parser.add_argument("--output", type=Path, default=CLIPS_DIR / "clip_00_solar_zoom.mp4")
    parser.add_argument("--preview-stills", action="store_true", help="Also save 2 PNG stills for visual inspection.")
    args = parser.parse_args()

    args.output.parent.mkdir(parents=True, exist_ok=True)
    starfield = make_starfield(seed=42)
    fonts = {
        "hdr": load_font(30, bold=True),
        "subhdr": load_font(18, bold=False),
        "lg_b": load_font(32, bold=True),
        "md_b": load_font(26, bold=True),
        "sm_b": load_font(21, bold=True),
        "sm": load_font(18, bold=False),
        "xs": load_font(16, bold=False),
    }

    # Pipe raw RGB frames into ffmpeg + synthesize subtle deep-space sub-bass drone audio
    cmd = [
        "ffmpeg",
        "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-pix_fmt", "rgb24",
        "-s", f"{WIDTH}x{HEIGHT}",
        "-r", str(FPS),
        "-i", "pipe:0",
        "-f", "lavfi",
        "-i", (
            f"aevalsrc=0.18*sin(2*PI*55*t)+0.10*sin(2*PI*82.4*t)"
            f"+0.05*sin(2*PI*(110+18*t/{DURATION:.2f})*t)"
            f":s=48000:d={DURATION:.3f}"
        ),
        "-af", f"aformat=channel_layouts=stereo,afade=t=in:st=0:d=0.6,afade=t=out:st={DURATION-0.5:.3f}:d=0.5",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-crf", "16",
        "-c:a", "aac",
        "-b:a", "192k",
        "-movflags", "+faststart",
        "-shortest",
        str(args.output),
    ]

    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdin is not None
    for i in range(TOTAL_FRAMES):
        img = render_frame(i, starfield, fonts)
        if args.preview_stills and i in (int(1.2 * FPS), int(4.4 * FPS)):
            still_path = args.output.parent / f"solar_zoom_check_{i:03d}.png"
            Image.fromarray(img).save(still_path)
        proc.stdin.write(img.tobytes())
    proc.stdin.close()
    _, err = proc.communicate()
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed:\n{err.decode(errors='replace')[-1500:]}")

    print(f"Rendered {TOTAL_FRAMES} frames ({DURATION:.1f}s @ {FPS}fps) -> {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
