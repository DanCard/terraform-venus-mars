#!/usr/bin/env python3
"""Assemble THE LONG GARDEN theatrical trailer (Chronological Option A + Synced Narration).

Paths are resolved relative to this script's location (neon/scripts/ -> neon/):
  - Input video clips:   neon/clips/clip_00_solar_zoom.mp4, clip_01..clip_09*.mp4
  - Narration & score:   neon/audio/vo_*.mp3, neon/audio/score_bed.wav (via generate_narration.py)
  - Fallback stills:     neon/storyboard/*.jpg
  - Output trailer MP4:  neon/out/the-long-garden-trailer.mp4

Usage:
  python3 neon/scripts/assemble_trailer.py --check
  python3 neon/scripts/assemble_trailer.py
  python3 neon/scripts/assemble_trailer.py --no-vo --no-music
"""

from __future__ import annotations

import argparse
from datetime import datetime
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

NEON_DIR = Path(__file__).resolve().parent.parent
CLIPS_DIR = NEON_DIR / "clips"
STORYBOARD_DIR = NEON_DIR / "storyboard"
AUDIO_DIR = NEON_DIR / "audio"
OUT_DIR = NEON_DIR / "out"

WIDTH = 1920
HEIGHT = 1080
FPS = 24
AUDIO_RATE = 48000

FONT_LIGHT = "/usr/share/fonts/truetype/noto/NotoSans-Light.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FONT_FALLBACK = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


@dataclass(frozen=True)
class Shot:
    kind: str  # "clip" | "card" | "black"
    duration: float
    clip_name: str = ""
    still_name: str = ""
    vo_name: str = ""
    trim_start: float = 0.0
    fade_in: float = 0.0
    fade_out: float = 0.0
    lines: tuple[str, ...] = ()
    subtitle: str = ""
    main_title: bool = False
    copyright: bool = False  # card shows the visible copyright line + drifting watermark
    watermark_path: tuple = ()  # optional (x0, y0, x1, y1) override for build_watermark_filter
    label: str = ""
    banner_title: str = ""
    banner_sub: str = ""
    # In-frame callout: (text, anchor_x_frac, anchor_y_frac, dx_px, dy_px, start_s). The text is centred on
    # (anchor + offset); no leader line.
    callout: tuple = ()
    # Disc tint: (cx_frac, cy_frac, radius_frac_of_height, r_gain, g_gain, b_gain). Recolours a
    # circular region (feathered) so a grey, Moon-like world reads as its own planet.
    tint: tuple = ()
    # Egg-shape warp: (cx_frac, cy_frac, radius_frac_of_height, stretch, angle_deg). Stretches the
    # region (disc + corona) along an axis tilted angle_deg, fading to zero at the radius.
    warp: tuple = ()
    # Venus mineral ocean recolour: shifts cyan/teal water below horizon to warm copper/amber-gold.
    ocean_tint: bool = False
    sfx_gain: float = 0.45


# Option A: Strict forward-in-time chronological Mars story (Year 12 -> Year 1,550),
# followed by a clean 2-shot Venus & Mercury tease at the end. Zero time-jumps!
TIMELINE: list[Shot] = [
    # 1. Opening Question
    Shot(
        "card",
        4.6,
        vo_name="vo_00_intro.mp3",
        lines=("CAN WE TERRAFORM MARS AND VENUS", "TO BE LIKE EARTH OVER THOUSANDS OF YEARS?"),
        fade_in=0.7,
        fade_out=0.5,
        copyright=True,
        watermark_path=(0.46, 0.65, 0.66, 0.65),
        label="Intro — The Question",
    ),
    # 2. Labeled Solar System Zoom into Mars
    Shot(
        "clip",
        8.8,
        "clip_00_solar_zoom.mp4",
        "",
        vo_name="vo_01_solar.mp3",
        fade_in=0.35,
        fade_out=0.35,
        sfx_gain=0.30,
        label="Overview — Labeled Solar System Zoom to Mars",
    ),
    # 3a. Year +12 — Earth (Underground Maglev Tube Cutaway — strictly finless inside tube, narrated)
    Shot(
        "clip",
        4.6,
        "clip_02a_finless_h3.mp4",
        "02a2-earth-maglev-cutaway-small-rocket.jpg",
        vo_name="vo_02_earth.mp3",
        fade_in=0.3,
        fade_out=0.0,
        banner_title="EARTH  ·  YEAR +12",
        banner_sub="UNDERGROUND MAGLEV LAUNCH",
        label="Year 12 — Maglev Tube Ascent (finless)",
    ),
    # 3b. Year +12 — Earth (Exterior Summit Breakout — finless leaving shaft, small fins unfold only in open air)
    Shot(
        "clip",
        4.0,
        "clip_02b_fins_flow.mp4",
        "02b-earth-maglev-eruption.jpg",
        fade_in=0.0,
        fade_out=0.25,
        banner_title="EARTH  ·  YEAR +12",
        banner_sub="UNDERGROUND MAGLEV LAUNCH",
        label="Year 12 — Summit Breakout & Fins Unfold",
    ),
    # 4. Year 980 — Mars Orbit (The Ring Catcher & Space Elevator)
    Shot(
        "clip",
        7.8,
        "clip_05.mp4",
        "05-mars-ring-catcher.jpg",
        vo_name="vo_04_ring.mp3",
        fade_in=0.25,
        fade_out=0.25,
        banner_title="MARS ORBIT  ·  YEAR +980",
        banner_sub="THE RING  ·  REVERSE-RAILGUN CATCHER & SPACE ELEVATOR",
        label="Year 980 — The Ring Catcher & Space Elevator",
    ),
    # 5. Year 1,380 — Jupiter (The Bare King)
    Shot(
        "clip",
        5.8,
        "clip_08.mp4",
        "08-jupiter-bare-king.jpg",
        vo_name="vo_05_jupiter.mp3",
        fade_in=0.3,
        fade_out=0.3,
        banner_title="JUPITER  ·  YEAR +1,380",
        banner_sub="THE BARE KING",
        label="Year 1,380 — Jupiter Stripped of Its Moons",
    ),
    # 6. Year 1,450 — Mars (The Filling: Iron-Red Ocean Born)
    Shot(
        "clip",
        7.2,
        "clip_06.mp4",
        "06-mars-filling-waterfalls.jpg",
        vo_name="vo_06_filling.mp3",
        fade_in=0.25,
        fade_out=0.35,
        banner_title="MARS  ·  YEAR +1,450",
        banner_sub="THE FILLING  ·  NEWBORN IRON-RED SEA",
        label="Year 1,450 — The Filling of Mars",
    ),
    # 7. Year 1,550 — Mars (First Green Grass & Half-Dismantled Ring)
    Shot(
        "clip",
        8.2,
        "clip_01.mp4",
        "01-mars-grass-opening.jpg",
        vo_name="vo_07_grass.mp3",
        fade_in=0.5,
        fade_out=0.6,
        banner_title="MARS  ·  YEAR +1,550",
        banner_sub="FIFTEEN CENTURIES INTO TERRAFORMING",
        label="Year 1,550 — First Green Grass on Mars",
    ),
    # 8. Clean Pivot Card -> Venus & Mercury Tease
    Shot(
        "card",
        3.0,
        vo_name="vo_08_tease.mp3",
        lines=("AND MARS WAS ONLY THE FIRST WORLD.",),
        fade_in=0.45,
        fade_out=0.45,
        copyright=True,
        label="Pivot Card — Venus & Mercury Tease",
    ),
    # 8b. Tease — Snow on Venus (local H3), narrated
    Shot(
        "clip",
        7.8,
        "clip_03_h3.mp4",
        "03b-venus-co2-snow-alien.jpg",
        vo_name="vo_08b_snow.mp3",
        fade_in=0.25,
        fade_out=0.25,
        banner_title="VENUS  ·  THE SHADE",
        banner_sub="MIRRORS COOL THE PLANET  ·  CO\u2082 FREEZES AND FALLS AS SNOW",
        label="Tease — Snow on Venus",
    ),
    # 9. Tease Shot 1 — Mercury's Mass Drivers (Rock to Mars)
    Shot(
        "clip",
        6.0,
        "clip_04_rock_h3.mp4",
        "04b-mercury-mass-driver-rock-mars.jpg",
        vo_name="vo_09_mercury.mp3",
        fade_in=0.25,
        fade_out=0.25,
        banner_title="MERCURY  ·  THE FORGE",
        banner_sub="MASS DRIVERS FIRE ROCK TO MARS  ·  PUSHING MERCURY TO VENUS",
        label="Tease — Mercury Mass Drivers (Rock to Mars)",
    ),
    # 10. Tease Shot 2 — Venus Total Eclipse (The Wedding of Mercury)
    Shot(
        "clip",
        5.0,
        "clip_09.mp4",
        "09-venus-mercury-eclipse.jpg",
        vo_name="vo_10_venus.mp3",
        fade_in=0.25,
        fade_out=0.7,
        banner_title="VENUS  ·  YEAR +1,550",
        banner_sub="2026 + 1,550 = 3,576  ·  THE WEDDING OF MERCURY",
        # Mercury sits at ~(0.61w, 0.23h) for the whole ocean clip; write the label centred on the disc.
        tint=(0.62, 0.23, 0.157, 1.22, 1.0, 0.80),
        warp=(0.62, 0.23, 0.27, 0.16, -20),
        ocean_tint=True,
        callout=("MERCURY", 0.61, 0.23, 0, 0, 0.8),
        label="Tease — Venus Total Eclipse",
    ),
    # 10b. Tease — The Great Shepherd (local H3)
    Shot(
        "clip",
        4.5,
        "clip_10_h3.mp4",
        "10c-titan-shepherd-tides-venus-cliffs.jpg",
        vo_name="vo_10b_shepherd.mp3",
        fade_in=0.25,
        fade_out=0.5,
        banner_title="VENUS  ·  THE GREAT SHEPHERD",
        banner_sub="TITAN PASSES  ·  THE TIDES RISE",
        callout=(
            ("MERCURY", 0.162, 0.152, 0, 0, 0.4),
            ("TITAN", 0.345, 0.285, 0, 0, 0.4),
        ),
        label="Tease — The Great Shepherd",
    ),
    # 11. Silence + Main Title Card
    Shot("black", 0.7, label="Breath Before Title"),
    Shot(
        "card",
        4.8,
        vo_name="vo_11_title.mp3",
        lines=("THE LONG GARDEN",),
        subtitle="THREE THOUSAND YEARS.  THREE LIVING WORLDS.  ONE PROMISE.",
        main_title=True,
        fade_in=0.8,
        fade_out=1.2,
        label="Main Title Card",
    ),
    # 12. Closing Credit Card
    Shot(
        "card",
        4.2,
        lines=("Created with Gemini Neon",),
        subtitle="Video: Gemini Flow  ·  Local Video: MiniMax-H3\n\u00a9 2026 Daniel Cardenas  ·  All rights reserved",
        fade_in=0.6,
        fade_out=1.1,
        label="Closing Credit Card",
    ),
]


def pick_font(bold: bool = False) -> str:
    candidate = FONT_BOLD if bold else FONT_LIGHT
    if Path(candidate).exists():
        return candidate
    return FONT_FALLBACK


def run_ffmpeg(cmd: list[str]) -> None:
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed:\n{' '.join(cmd)}\n\n{proc.stderr[-1500:]}")


def resolve_clip_path(clip_name: str) -> Path | None:
    """Find exact clip_XX.mp4 or newest matching clip_XX*.mp4 / clip-XX*.mp4 in neon/clips/."""
    exact = CLIPS_DIR / clip_name
    if exact.exists():
        return exact
    stem = Path(clip_name).stem
    alt_stem = stem.replace("_", "-")
    matches: list[Path] = []
    for prefix in (stem, alt_stem):
        matches.extend(CLIPS_DIR.glob(f"{prefix}*.mp4"))
    if not matches:
        return None
    matches.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return matches[0]


def probe_duration(path: Path) -> float | None:
    proc = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if proc.returncode != 0 or not proc.stdout.strip():
        return None
    try:
        return float(proc.stdout.strip())
    except ValueError:
        return None


def has_audio_stream(path: Path) -> bool:
    proc = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "a",
            "-show_entries",
            "stream=codec_type",
            "-of",
            "csv=p=0",
            str(path),
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return proc.returncode == 0 and bool(proc.stdout.strip())


def build_banner_filters(shot: Shot, dur: float, tmp_dir: Path, tag: str) -> list[str]:
    if not shot.banner_title:
        return []
    t_in_start = 0.30
    t_in_end = 0.80
    t_out_end = max(t_in_end + 0.5, dur - 0.30)
    t_out_start = max(t_in_end + 0.1, t_out_end - 0.45)
    alpha_expr = (
        f"if(lt(t,{t_in_start:.2f}),0,"
        f"if(lt(t,{t_in_end:.2f}),(t-{t_in_start:.2f})/{t_in_end-t_in_start:.2f},"
        f"if(lt(t,{t_out_start:.2f}),1,"
        f"if(lt(t,{t_out_end:.2f}),({t_out_end:.2f}-t)/{t_out_end-t_out_start:.2f},0))))"
    )
    title_file = tmp_dir / f"{tag}_banner_title.txt"
    title_file.write_text(shot.banner_title, encoding="utf-8")
    f_bold = pick_font(bold=True)
    f_light = pick_font(bold=False)
    parts = [
        f"drawbox=x=76:y=936:w=4:h=64:color=white@0.80:t=fill:enable='between(t,{t_in_start:.2f},{t_out_end:.2f})'",
        f"drawtext=fontfile='{f_bold}':textfile='{title_file}':"
        f"fontcolor=white:fontsize=34:shadowcolor=black@0.88:shadowx=2:shadowy=2:"
        f"x=98:y=936:alpha='{alpha_expr}'",
    ]
    if shot.banner_sub:
        sub_file = tmp_dir / f"{tag}_banner_sub.txt"
        sub_file.write_text(shot.banner_sub, encoding="utf-8")
        parts.append(
            f"drawtext=fontfile='{f_light}':textfile='{sub_file}':"
            f"fontcolor=0xD8E4F0:fontsize=22:shadowcolor=black@0.88:shadowx=2:shadowy=2:"
            f"x=98:y=978:alpha='{alpha_expr}'"
        )
    return parts


def build_tint_filters(shot: Shot) -> list[str]:
    if not shot.tint:
        return []
    fx, fy, fr, rg, gg, bg = shot.tint
    cx, cy, R = fx * WIDTH, fy * HEIGHT, fr * HEIGHT
    # Feathered circle, faded out on very bright pixels so the corona is never recoloured.
    w = f"(clip(({R:.1f}-hypot(X-{cx:.1f},Y-{cy:.1f}))/10,0,1)*clip((225-g(X,Y))/40,0,1))"
    return [
        "format=gbrp",
        f"geq=r='clip(r(X,Y)*(1+({rg}-1)*{w}),0,255)':g='clip(g(X,Y)*(1+({gg}-1)*{w}),0,255)':b='clip(b(X,Y)*(1+({bg}-1)*{w}),0,255)'",
        "format=yuv420p",
    ]


def build_warp_filters(shot: Shot) -> list[str]:
    if not shot.warp:
        return []
    import math
    fx, fy, fr, k, ang = shot.warp
    cx, cy, Rw = fx * WIDTH, fy * HEIGHT, fr * HEIGHT
    c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    dx, dy = f"(X-{cx:.1f})", f"(Y-{cy:.1f})"
    f = f"clip(({Rw:.1f}-hypot({dx},{dy}))/({0.5 * Rw:.1f}),0,1)"
    u = f"(({dx}*{c:.4f}+{dy}*{sn:.4f})/(1+{k}*{f}))"
    v = f"(-{dx}*{sn:.4f}+{dy}*{c:.4f})"
    sx = f"({cx:.1f}+{u}*{c:.4f}-{v}*{sn:.4f})"
    sy = f"({cy:.1f}+{u}*{sn:.4f}+{v}*{c:.4f})"
    return [
        "format=gbrp",
        f"geq=r='r({sx},{sy})':g='g({sx},{sy})':b='b({sx},{sy})'",
        "format=yuv420p",
    ]


def build_ocean_tint_filters(shot: Shot) -> list[str]:
    if not shot.ocean_tint:
        return []
    # Seamless copper/amber-gold mineral Venusian sea below horizon (y > 0.461*H), feathered diagonally
    # along the dark volcanic shoreline and colour-gated on water/foam pixels so black sand stays neutral.
    hy = int(0.461 * HEIGHT)
    x0 = int(0.195 * WIDTH)
    fy = max(12, int(0.022 * HEIGHT))
    fx = max(80, int(0.102 * WIDTH))
    m = f"(clip((Y-{hy})/{fy},0,1)*clip((X-({x0}+(Y-{hy})*0.45))/{fx},0,1)*clip((b(X,Y)-45)/80,0,1))"
    return [
        "format=gbrp",
        f"geq=r='clip(r(X,Y)+{m}*64,0,255)':g='clip(g(X,Y)*(1-0.16*{m}),0,255)':b='clip(b(X,Y)*(1-0.56*{m}),0,255)'",
        "format=yuv420p",
    ]


def build_callout_filters(shot: Shot, dur: float, tmp_dir: Path, tag: str) -> list[str]:
    if not shot.callout:
        return []
    # Accept either a single (text, fx, fy, dx, dy, t0) tuple or a tuple of such tuples.
    items = shot.callout if isinstance(shot.callout[0], (tuple, list)) else (shot.callout,)
    parts: list[str] = []
    font = pick_font(bold=True)
    for idx, item in enumerate(items):
        text, fx, fy, dx, dy, t0 = item
        ax, ay = int(fx * WIDTH), int(fy * HEIGHT)
        tx, ty = ax + dx, ay + dy
        t1 = max(t0 + 1.0, dur - 0.5)
        alpha = (
            f"if(lt(t,{t0:.2f}),0,if(lt(t,{t0 + 0.5:.2f}),(t-{t0:.2f})/0.5,"
            f"if(lt(t,{t1:.2f}),1,if(lt(t,{t1 + 0.4:.2f}),({t1 + 0.4:.2f}-t)/0.4,0))))"
        )
        f = tmp_dir / f"{tag}_callout_{idx}.txt"
        f.write_text(text, encoding="utf-8")
        parts.append(
            f"drawtext=fontfile='{font}':textfile='{f}':fontcolor=white:fontsize=30:"
            f"shadowcolor=black@0.88:shadowx=2:shadowy=2:x={tx}-text_w/2:y={ty}-text_h/2:alpha='{alpha}'"
        )
    return parts


def resolve_vo_path(shot: Shot, use_vo: bool) -> Path | None:
    if not use_vo or not shot.vo_name:
        return None
    p = AUDIO_DIR / shot.vo_name
    return p if p.exists() else None


def target_shot_duration(shot: Shot, vo_path: Path | None) -> float:
    """Guarantee every shot is long enough for its spoken narration line plus breathing room."""
    dur = shot.duration
    if vo_path is not None:
        vo_dur = probe_duration(vo_path)
        if vo_dur is not None:
            # 0.35s lead-in + full narration + 0.65s tail breath
            dur = max(dur, vo_dur + 1.00)
    return dur


def build_black_segment(out_path: Path, duration: float) -> None:
    run_ffmpeg(
        [
            "ffmpeg",
            "-y",
            "-f", "lavfi", "-i", f"color=c=black:s={WIDTH}x{HEIGHT}:r={FPS}:d={duration:.3f}",
            "-f", "lavfi", "-i", f"anullsrc=r={AUDIO_RATE}:cl=stereo:d={duration:.3f}",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
            "-c:a", "aac", "-b:a", "192k", "-shortest",
            str(out_path),
        ]
    )


def build_card_segment(out_path: Path, shot: Shot, tmp_dir: Path, use_vo: bool) -> float:
    vo_path = resolve_vo_path(shot, use_vo)
    dur = target_shot_duration(shot, vo_path)
    filters: list[str] = []
    main_font = pick_font(bold=shot.main_title)
    sub_font = pick_font(bold=False)
    main_size = 86 if shot.main_title else 46
    line_spacing = 68

    n = len(shot.lines)
    base_y = (HEIGHT // 2) - ((n - 1) * line_spacing) // 2 - (26 if shot.subtitle else 0)
    for idx, line in enumerate(shot.lines):
        y = base_y + idx * line_spacing
        txt_file = tmp_dir / f"{out_path.stem}_line_{idx}.txt"
        txt_file.write_text(line, encoding="utf-8")
        filters.append(
            f"drawtext=fontfile='{main_font}':textfile='{txt_file}':"
            f"fontcolor=white:fontsize={main_size}:x=(w-text_w)/2:y={y}-text_h/2"
        )
    if shot.subtitle:
        sub_y = base_y + n * line_spacing + 14
        sub_size = 26 if shot.main_title else 28
        sub_lines = shot.subtitle.split("\n")
        for sidx, sline in enumerate(sub_lines):
            sub_file = tmp_dir / f"{out_path.stem}_sub_{sidx}.txt"
            sub_file.write_text(sline, encoding="utf-8")
            color = "white@0.50" if "\u00a9" in sline else "0xCCCCCC"
            sy = sub_y + sidx * 42
            filters.append(
                f"drawtext=fontfile='{sub_font}':textfile='{sub_file}':"
                f"fontcolor={color}:fontsize={sub_size}:x=(w-text_w)/2:y={sy}-text_h/2"
            )
    # Every text card carries ONE copyright notice: the slowly moving mark (full text, WATERMARK_OPACITY),
    # different position/direction per shot. The closing card already prints its own line, so it
    # gets no second one.
    if "\u00a9" not in shot.subtitle:
        filters.append(
            build_watermark_filter(
                tmp_dir, out_path.stem, dur,
                text="\u00a9 2026 Daniel Cardenas  \u00b7  All rights reserved",
                opacity=WATERMARK_OPACITY,
                path=shot.watermark_path or None,
            )
        )
    if shot.fade_in > 0:
        filters.append(f"fade=t=in:st=0:d={shot.fade_in:.3f}")
    if shot.fade_out > 0:
        filters.append(f"fade=t=out:st={max(0.0, dur - shot.fade_out):.3f}:d={shot.fade_out:.3f}")

    if vo_path is not None:
        cmd = [
            "ffmpeg", "-y",
            "-f", "lavfi", "-i", f"color=c=black:s={WIDTH}x{HEIGHT}:r={FPS}:d={dur:.3f}",
            "-i", str(vo_path),
            "-vf", ",".join(filters),
            "-af", f"aresample={AUDIO_RATE},aformat=channel_layouts=stereo,adelay=350|350,apad=whole_dur={dur:.3f},volume=1.15",
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
            "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}",
            str(out_path),
        ]
    else:
        cmd = [
            "ffmpeg", "-y",
            "-f", "lavfi", "-i", f"color=c=black:s={WIDTH}x{HEIGHT}:r={FPS}:d={dur:.3f}",
            "-f", "lavfi", "-i", f"anullsrc=r={AUDIO_RATE}:cl=stereo:d={dur:.3f}",
            "-vf", ",".join(filters),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
            "-c:a", "aac", "-b:a", "192k", "-shortest",
            str(out_path),
        ]
    run_ffmpeg(cmd)
    return dur


WATERMARK_TEXT = "\u00a9 Daniel Cardenas"


# (x0, y0, x1, y1) as fractions of the free area; each shot uses a different path so the mark
# never sits in the same place or drifts the same way twice in a row. Paths keep clear of the
# lower-left banner zone.
WATERMARK_PATHS = [
    (0.60, 0.95, 0.95, 0.95),  # bottom right, drifting right
    (0.95, 0.06, 0.55, 0.06),  # top right, drifting left
    (0.04, 0.06, 0.40, 0.06),  # top left, drifting right
    (0.96, 0.25, 0.96, 0.75),  # right edge, drifting down
    (0.03, 0.72, 0.03, 0.22),  # left edge, drifting up
    (0.92, 0.92, 0.62, 0.80),  # lower right, drifting up-left
    (0.12, 0.14, 0.34, 0.30),  # upper left, drifting down-right
    (0.52, 0.05, 0.88, 0.14),  # top middle, drifting right and down
]
_watermark_counter = 0
WATERMARK_OPACITY = 0.20  # owner rule 2026-12-12: 20% opaque everywhere
WATERMARK_PATH_SECONDS = 24.0  # time the mark would need to cover its whole path (slow)


def build_watermark_filter(
    tmp_dir: Path,
    tag: str,
    dur: float,
    text: str = "",
    opacity: float = WATERMARK_OPACITY,
    path: tuple | None = None,
) -> str:
    """Small, 20%-opacity mark that drifts very slowly; position and direction vary per shot.

    Speed is constant: the full path would take WATERMARK_PATH_SECONDS, so a typical shot covers
    only a fraction of it."""
    global _watermark_counter
    if path is not None:
        x0, y0, x1, y1 = path
    else:
        x0, y0, x1, y1 = WATERMARK_PATHS[(_watermark_counter * 3) % len(WATERMARK_PATHS)]
    _watermark_counter += 1
    wm_file = tmp_dir / f"{tag}_watermark.txt"
    wm_file.write_text(text or WATERMARK_TEXT, encoding="utf-8")
    d = WATERMARK_PATH_SECONDS
    return (
        f"drawtext=fontfile='{pick_font(bold=False)}':textfile='{wm_file}':"
        f"fontcolor=white@{opacity}:fontsize=22:shadowcolor=black@0.60:shadowx=1:shadowy=1:"
        f"x=(w-tw)*({x0}+({x1}-{x0})*t/{d:.3f}):y=(h-th)*({y0}+({y1}-{y0})*t/{d:.3f})"
    )


def build_clip_segment(out_path: Path, shot: Shot, tmp_dir: Path, banners: bool, use_vo: bool) -> tuple[str, float]:
    clip_path = resolve_clip_path(shot.clip_name)
    still_path = STORYBOARD_DIR / shot.still_name if shot.still_name else None
    vo_path = resolve_vo_path(shot, use_vo)
    dur = target_shot_duration(shot, vo_path)

    vf_common = [
        f"scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=increase",
        f"crop={WIDTH}:{HEIGHT}",
    ]

    if clip_path is not None:
        clip_dur = probe_duration(clip_path) or dur
        trim_start = shot.trim_start if shot.trim_start < clip_dur else 0.0
        avail = max(0.5, clip_dur - trim_start)

        # If the spoken line needs slightly more time than a 4s clip, smoothly stretch video
        # (epic cinema slow-mo, capped at 2.0x slower so motion stays silky!).
        if avail < dur:
            slow_factor = min(2.0, dur / avail)
            out_dur = avail * slow_factor
            # If still slightly shorter than VO, pad gently with last frame? Better: keep dur = max(out_dur, dur)
            vf_parts = vf_common + [f"setpts={slow_factor:.4f}*PTS", f"fps={FPS}", "setsar=1"]
            if out_dur < dur:
                vf_parts.append(f"tpad=stop_mode=clone:stop_duration={dur - out_dur:.3f}")
            tempo = max(0.5, 1.0 / slow_factor)
            sfx_speed = f"atempo={tempo:.4f},"
        else:
            vf_parts = vf_common + [f"fps={FPS}", "setsar=1"]
            sfx_speed = ""

        if banners:
            vf_parts.extend(build_tint_filters(shot))
            vf_parts.extend(build_warp_filters(shot))
            vf_parts.extend(build_ocean_tint_filters(shot))
            vf_parts.extend(build_banner_filters(shot, dur, tmp_dir, out_path.stem))
            vf_parts.extend(build_callout_filters(shot, dur, tmp_dir, out_path.stem))
        vf_parts.append(build_watermark_filter(tmp_dir, out_path.stem, dur))
        if shot.fade_in > 0:
            vf_parts.append(f"fade=t=in:st=0:d={min(shot.fade_in, dur / 2):.3f}")
        if shot.fade_out > 0:
            fo = min(shot.fade_out, dur / 2)
            vf_parts.append(f"fade=t=out:st={max(0.0, dur - fo):.3f}:d={fo:.3f}")

        clip_has_audio = has_audio_stream(clip_path)
        sfx_vol = shot.sfx_gain if vo_path is not None else 0.90

        if clip_has_audio and vo_path is not None:
            fc = (
                f"[0:a]{sfx_speed}aresample={AUDIO_RATE},aformat=channel_layouts=stereo,"
                f"apad=whole_dur={dur:.3f},atrim=0:{dur:.3f},"
                f"afade=t=in:st=0:d=0.10,afade=t=out:st={max(0.0, dur - 0.15):.3f}:d=0.15,"
                f"volume={sfx_vol:.2f}[sfx];"
                f"[1:a]aresample={AUDIO_RATE},aformat=channel_layouts=stereo,"
                f"adelay=350|350,apad=whole_dur={dur:.3f},atrim=0:{dur:.3f},volume=1.18[vo];"
                f"[sfx][vo]amix=inputs=2:duration=first:normalize=0[aout]"
            )
            cmd = [
                "ffmpeg", "-y",
                "-ss", f"{trim_start:.3f}", "-i", str(clip_path),
                "-i", str(vo_path),
                "-vf", ",".join(vf_parts),
                "-filter_complex", fc,
                "-map", "0:v:0", "-map", "[aout]",
                "-t", f"{dur:.3f}",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                "-c:a", "aac", "-b:a", "192k",
                str(out_path),
            ]
        elif vo_path is not None:
            cmd = [
                "ffmpeg", "-y",
                "-ss", f"{trim_start:.3f}", "-i", str(clip_path),
                "-i", str(vo_path),
                "-vf", ",".join(vf_parts),
                "-af", f"aresample={AUDIO_RATE},aformat=channel_layouts=stereo,adelay=350|350,apad=whole_dur={dur:.3f},volume=1.18",
                "-map", "0:v:0", "-map", "1:a:0",
                "-t", f"{dur:.3f}",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                "-c:a", "aac", "-b:a", "192k",
                str(out_path),
            ]
        elif clip_has_audio:
            cmd = [
                "ffmpeg", "-y",
                "-ss", f"{trim_start:.3f}", "-i", str(clip_path),
                "-vf", ",".join(vf_parts),
                "-af", (
                    f"{sfx_speed}aresample={AUDIO_RATE},aformat=channel_layouts=stereo,"
                    f"apad=whole_dur={dur:.3f},atrim=0:{dur:.3f},"
                    f"afade=t=in:st=0:d=0.10,afade=t=out:st={max(0.0, dur - 0.15):.3f}:d=0.15"
                ),
                "-t", f"{dur:.3f}",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                "-c:a", "aac", "-b:a", "192k",
                str(out_path),
            ]
        else:
            cmd = [
                "ffmpeg", "-y",
                "-ss", f"{trim_start:.3f}", "-i", str(clip_path),
                "-f", "lavfi", "-i", f"anullsrc=r={AUDIO_RATE}:cl=stereo:d={dur:.3f}",
                "-vf", ",".join(vf_parts),
                "-map", "0:v:0", "-map", "1:a:0",
                "-t", f"{dur:.3f}",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                "-c:a", "aac", "-b:a", "192k",
                str(out_path),
            ]
        run_ffmpeg(cmd)
        vo_tag = "+VO" if vo_path else ""
        return f"VIDEO{vo_tag} ({clip_path.name})", dur

    if still_path is not None and still_path.exists():
        # Gentle slow cinema zoom on fallback stills so they feel alive until rendered!
        frames = int(round(dur * FPS))
        vf_parts = [
            f"scale={WIDTH*2}:{HEIGHT*2}:force_original_aspect_ratio=increase",
            f"crop={WIDTH*2}:{HEIGHT*2}",
            f"zoompan=z='1+0.06*on/{max(frames, 1)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={WIDTH}x{HEIGHT}:fps={FPS}",
            "setsar=1",
        ]
        if banners:
            vf_parts.extend(build_banner_filters(shot, dur, tmp_dir, out_path.stem))
            vf_parts.extend(build_callout_filters(shot, dur, tmp_dir, out_path.stem))
        vf_parts.append(build_watermark_filter(tmp_dir, out_path.stem, dur))
        if shot.fade_in > 0:
            vf_parts.append(f"fade=t=in:st=0:d={min(shot.fade_in, dur / 2):.3f}")
        if shot.fade_out > 0:
            fo = min(shot.fade_out, dur / 2)
            vf_parts.append(f"fade=t=out:st={max(0.0, dur - fo):.3f}:d={fo:.3f}")

        if vo_path is not None:
            cmd = [
                "ffmpeg", "-y",
                "-i", str(still_path),
                "-i", str(vo_path),
                "-vf", ",".join(vf_parts),
                "-af", f"aresample={AUDIO_RATE},aformat=channel_layouts=stereo,adelay=350|350,apad=whole_dur={dur:.3f},volume=1.18",
                "-map", "0:v:0", "-map", "1:a:0",
                "-t", f"{dur:.3f}",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                "-c:a", "aac", "-b:a", "192k",
                str(out_path),
            ]
        else:
            cmd = [
                "ffmpeg", "-y",
                "-i", str(still_path),
                "-f", "lavfi", "-i", f"anullsrc=r={AUDIO_RATE}:cl=stereo:d={dur:.3f}",
                "-vf", ",".join(vf_parts),
                "-map", "0:v:0", "-map", "1:a:0",
                "-t", f"{dur:.3f}",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                "-c:a", "aac", "-b:a", "192k",
                str(out_path),
            ]
        run_ffmpeg(cmd)
        vo_tag = "+VO" if vo_path else ""
        return f"STILL{vo_tag} ({still_path.name})", dur

    placeholder = Shot(
        kind="card",
        duration=dur,
        vo_name=shot.vo_name,
        lines=(f"[ {shot.label.upper()} ]",),
        subtitle=f"Awaiting neon/clips/{shot.clip_name}",
        fade_in=0.25,
        fade_out=0.25,
        label=shot.label,
    )
    actual = build_card_segment(out_path, placeholder, tmp_dir, use_vo=use_vo)
    return f"PLACEHOLDER ({shot.clip_name})", actual


def check_status() -> None:
    print("THE LONG GARDEN — Chronological Trailer (Option A) Status")
    print(f"  Clips folder:      {CLIPS_DIR}")
    print(f"  Storyboard folder: {STORYBOARD_DIR}")
    print(f"  Audio folder:      {AUDIO_DIR}\n")
    have_video = 0
    total_clips = 0
    for shot in TIMELINE:
        if shot.kind != "clip":
            continue
        total_clips += 1
        c = resolve_clip_path(shot.clip_name)
        s = STORYBOARD_DIR / shot.still_name if shot.still_name else None
        vo = AUDIO_DIR / shot.vo_name if shot.vo_name else None
        vo_mark = "VO ok" if (vo and vo.exists()) else "no VO"
        if c is not None:
            have_video += 1
            dur = probe_duration(c)
            dur_str = f"{dur:.1f}s" if dur is not None else "?s"
            state = f"READY ({dur_str} MP4: {c.name}) [{vo_mark}]"
        elif s is not None and s.exists():
            state = f"STILL ({s.name}) [{vo_mark}]"
        else:
            state = f"MISSING ({shot.clip_name}) [{vo_mark}]"
        print(f"  {shot.clip_name:22s} | {shot.label:42s} | {state}")
    score = AUDIO_DIR / "score_bed.wav"
    print(f"\n  Video clips ready: {have_video}/{total_clips}  |  Ambient score: {'READY' if score.exists() else 'not generated'}")


ARCHIVE_DIR = OUT_DIR / "archive"


def archive_previous_videos(output_path: Path, is_default_out: bool) -> None:
    """Move older rendered videos into archive/ rather than overwriting them."""
    archive_dir = output_path.parent / "archive"
    candidates: list[Path] = []
    if is_default_out and output_path.parent.exists():
        candidates = sorted(p for p in output_path.parent.glob("*.mp4") if p.is_file() and p != output_path)
    elif output_path.exists():
        candidates = [output_path]

    if not candidates:
        return
    archive_dir.mkdir(parents=True, exist_ok=True)
    for src in candidates:
        dest = archive_dir / src.name
        if dest.exists():
            stamp = datetime.fromtimestamp(src.stat().st_mtime).strftime("%Y%m%d-%H%M%S")
            dest = archive_dir / f"{src.stem}-{stamp}{src.suffix}"
            counter = 1
            while dest.exists():
                dest = archive_dir / f"{src.stem}-{stamp}-{counter}{src.suffix}"
                counter += 1
        shutil.move(str(src), str(dest))
        print(f"  Archived previous video -> {dest}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Assemble THE LONG GARDEN chronological trailer with narration.")
    parser.add_argument("--check", action="store_true", help="Report asset status and exit.")
    parser.add_argument("--no-banners", action="store_true", help="Disable lower-left PLANET · YEAR banners.")
    parser.add_argument("--no-vo", action="store_true", help="Disable per-shot spoken narration.")
    parser.add_argument("--no-music", action="store_true", help="Disable background ambient score.")
    parser.add_argument("--music", type=Path, default=None, help="Custom score audio file (defaults to neon/audio/score_bed.wav).")
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Output MP4 path (defaults to neon/out/the-long-garden-trailer-YYYYMMDD-HHMMSS.mp4; older videos move to archive/).",
    )
    args = parser.parse_args()

    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        print("Error: ffmpeg and ffprobe must be installed.", file=sys.stderr)
        return 1

    CLIPS_DIR.mkdir(parents=True, exist_ok=True)
    if args.check:
        check_status()
        return 0

    is_default_out = args.output is None
    if is_default_out:
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        out_path = OUT_DIR / f"the-long-garden-trailer-{stamp}.mp4"
    else:
        out_path = args.output

    out_path.parent.mkdir(parents=True, exist_ok=True)
    archive_previous_videos(out_path, is_default_out=is_default_out)
    args.output = out_path
    score_path = None if args.no_music else (args.music if args.music else (AUDIO_DIR / "score_bed.wav"))
    if score_path is not None and not score_path.exists():
        score_path = None

    with tempfile.TemporaryDirectory(prefix="long_garden_optA_") as tmp:
        tmp_dir = Path(tmp)
        concat_lines: list[str] = []
        total_dur = 0.0
        print("Building chronological Option A trailer...")
        for idx, shot in enumerate(TIMELINE, start=1):
            seg_path = tmp_dir / f"seg_{idx:02d}.mp4"
            if shot.kind == "black":
                build_black_segment(seg_path, shot.duration)
                src_desc, seg_dur = "BLACK", shot.duration
            elif shot.kind == "card":
                seg_dur = build_card_segment(seg_path, shot, tmp_dir, use_vo=not args.no_vo)
                src_desc = "TITLE CARD+VO" if resolve_vo_path(shot, not args.no_vo) else "TITLE CARD"
            else:
                src_desc, seg_dur = build_clip_segment(
                    seg_path, shot, tmp_dir, banners=not args.no_banners, use_vo=not args.no_vo
                )
            total_dur += seg_dur
            print(f"  [{idx:02d}/{len(TIMELINE):02d}] {seg_dur:4.1f}s | {shot.label:42s} | {src_desc}")
            concat_lines.append(f"file '{seg_path}'")

        concat_file = tmp_dir / "concat.txt"
        concat_file.write_text("\n".join(concat_lines) + "\n", encoding="utf-8")

        base_video = tmp_dir / "base.mp4"
        run_ffmpeg(
            [
                "ffmpeg", "-y",
                "-f", "concat", "-safe", "0", "-i", str(concat_file),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                "-movflags", "+faststart",
                "-c:a", "aac", "-b:a", "192k",
                str(base_video),
            ]
        )

        if score_path is None:
            shutil.copy2(base_video, args.output)
        else:
            fade_st = max(0.0, total_dur - 2.5)
            fc = (
                f"[0:a]aresample={AUDIO_RATE},aformat=channel_layouts=stereo,volume=1.0[main];"
                f"[1:a]aresample={AUDIO_RATE},aformat=channel_layouts=stereo,"
                f"atrim=0:{total_dur:.3f},afade=t=in:st=0:d=1.5,afade=t=out:st={fade_st:.3f}:d=2.5,"
                f"volume=0.38[score];"
                f"[main][score]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[aout]"
            )
            run_ffmpeg(
                [
                    "ffmpeg", "-y",
                    "-i", str(base_video),
                    "-i", str(score_path),
                    "-filter_complex", fc,
                    "-map", "0:v:0", "-map", "[aout]",
                    "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "256k",
                    "-movflags", "+faststart",
                    str(args.output),
                ]
            )

    print(f"\nDone! Trailer ({total_dur:.1f}s) written to: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
