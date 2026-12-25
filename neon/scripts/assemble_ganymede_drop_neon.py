#!/usr/bin/env python3
"""Assemble "THE GANYMEDE DROP" (Self-Propelled Mass-Accelerator Plan for Mars).

Paths resolved relative to this script (neon/scripts/ -> neon/):
  - Episode clips:      neon/clips/ganymede-drop/gd_01..gd_10*.mp4 (auto-fallback to stills!)
  - Storyboard stills:  neon/storyboard/ganymede-drop/gd_01.jpg .. gd_10.jpg (or .png)
  - Audio & score:      neon/audio/ganymede-drop/gd_vo_*.mp3 + gd_score_bed.wav
  - Output MP4:         neon/out/ganymede-drop-YYYYMMDD-HHMMSS.mp4
                        (older ganymede-drop renders archived to neon/out/archive/)

Canon watermark rules (2026-12-12):
  - 20% opaque (80% transparent) slowly drifting "© Daniel Cardenas" on every visual shot,
    different start position and drift direction per shot.
  - Text-only cards carry ONE slowly moving 20%-opaque "© 2026 Daniel Cardenas · All rights reserved".
  - Closing credit card prints its own static 50%-opaque copyright line with no duplicate.

Usage:
  python3 neon/scripts/assemble_ganymede_drop_neon.py
  python3 neon/scripts/assemble_ganymede_drop_neon.py --check
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime
import shutil
import subprocess
import tempfile
from pathlib import Path

NEON_DIR = Path(__file__).resolve().parent.parent
CLIPS_DIR = NEON_DIR / "clips" / "ganymede-drop"
STILLS_DIR = NEON_DIR / "storyboard" / "ganymede-drop"
AUDIO_DIR = NEON_DIR / "audio" / "ganymede-drop"
OUT_DIR = NEON_DIR / "out"

WIDTH = 1920
HEIGHT = 1080
FPS = 24
AUDIO_RATE = 48000
WATERMARK_OPACITY = 0.20

FONT_LIGHT = "/usr/share/fonts/truetype/noto/NotoSans-Light.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FONT_FALLBACK = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

WATERMARK_PATHS: tuple[tuple[float, float, float, float], ...] = (
    (0.06, 0.08, 0.20, 0.08),
    (0.84, 0.14, 0.72, 0.24),
    (0.08, 0.84, 0.20, 0.76),
    (0.76, 0.86, 0.62, 0.86),
    (0.10, 0.30, 0.10, 0.50),
    (0.82, 0.58, 0.82, 0.38),
    (0.32, 0.10, 0.48, 0.14),
    (0.56, 0.84, 0.40, 0.80),
    (0.14, 0.64, 0.28, 0.54),
    (0.72, 0.26, 0.58, 0.34),
    (0.24, 0.16, 0.38, 0.12),
    (0.46, 0.66, 0.64, 0.66),
    (0.12, 0.46, 0.26, 0.46),
    (0.74, 0.70, 0.60, 0.62),
    (0.18, 0.22, 0.32, 0.28),
    (0.68, 0.44, 0.54, 0.50),
    (0.36, 0.78, 0.52, 0.74),
)


@dataclass(frozen=True)
class Shot:
    kind: str  # "visual" | "card"
    duration: float
    clip_name: str = ""
    still_name: str = ""
    vo_name: str = ""
    fade_in: float = 0.25
    fade_out: float = 0.25
    lines: tuple[str, ...] = ()
    subtitle: str = ""
    main_title: bool = False
    banner_title: str = ""
    banner_sub: str = ""
    hud_lines: tuple[str, ...] = ()
    hud_color: str = "0x5CE1E6"
    ken_burns: str = "zoom_in"
    label: str = ""


TIMELINE: list[Shot] = [
    Shot(
        "card", 3.5,
        lines=("THE GANYMEDE DROP",),
        subtitle="THE LONG GARDEN  ·  SELF-PROPELLED MOON PLAN",
        fade_in=0.5, fade_out=0.4,
        label="1. Cold Open Title Card",
    ),
    Shot(
        "visual", 8.0,
        clip_name="gd_01", still_name="gd_01.jpg",
        vo_name="gd_vo_01_landing.mp3",
        banner_title="GANYMEDE LANDING  ·  YEAR +1",
        banner_sub="AUTONOMOUS CARGO LANDERS ON GROOVED ICE PLAINS",
        hud_lines=("JUPITER ORBIT: 1.07M KM", "SURFACE GRAVITY: 0.146 G"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_in",
        label="2. Ships Landing on Ganymede",
    ),
    Shot(
        "visual", 8.0,
        clip_name="gd_02", still_name="gd_02.jpg",
        vo_name="gd_vo_02_foundry.mp3",
        banner_title="DEUTERIUM FOUNDRY  ·  YEAR +12",
        banner_sub="FUSION POWER MINED STRAIGHT FROM GANYMEDE'S ICE",
        hud_lines=("ICE RESERVE: 6.67e22 KG", "D-D FUEL: 2.33e18 KG (2.3% USED)"),
        hud_color="0x5CE1E6",
        ken_burns="pan_right",
        label="3. Building the Deuterium Fusion Foundry",
    ),
    Shot(
        "visual", 8.0,
        clip_name="gd_03", still_name="gd_03.jpg",
        vo_name="gd_vo_03_peel.mp3",
        banner_title="THE GREAT PEEL  ·  YEAR +80",
        banner_sub="KEEP MARS DRY  ·  NO MILLION-YEAR STEAM TRAP",
        hud_lines=("800 KM ICE SHELL STRIPPED", "EXPOSING 8.15e22 KG DRY CORE"),
        hud_color="0x7AD7F0",
        ken_burns="zoom_out",
        label="4. Stripping the 800-km Ice Shell",
    ),
    Shot(
        "visual", 8.0,
        clip_name="gd_03a", still_name="gd_03a.jpg",
        vo_name="gd_vo_03a_rings.mp3",
        banner_title="ICE RESERVE & OCEAN MOON  ·  YEAR +95",
        banner_sub="758 KM SELF-PROPELLED OCEAN MOON -> HIGH MARS ORBIT",
        hud_lines=("0.5% -> SELF-PROPELLED OCEAN MOON", "99.5% -> OUTER JUPITER (<1 KM/S)"),
        hud_color="0x7AD7F0",
        ken_burns="zoom_in",
        label="5. Jupiter Ice Reserve & Mars Ocean Moon",
    ),
    Shot(
        "visual", 8.0,
        clip_name="gd_03b", still_name="gd_03b.jpg",
        vo_name="gd_vo_03b_swarm.mp3",
        banner_title="THE IRON SWARM  ·  YEAR +110",
        banner_sub="TEN THOUSAND AUTONOMOUS ROBOTS BUILDING THE MASS DRIVER",
        hud_lines=("AUTONOMOUS SWARM: 10,000+ UNITS", "EXCAVATING 60 KM BEDROCK TRENCH"),
        hud_color="0x5CE1E6",
        ken_burns="pan_right",
        label="6. Robot Swarm Building the Mass Accelerator",
    ),
    Shot(
        "visual", 8.0,
        clip_name="gd_04", still_name="gd_04.jpg",
        vo_name="gd_vo_04_track.mp3",
        banner_title="EQUATORIAL ACCELERATOR  ·  YEAR +145",
        banner_sub="SUPERCONDUCTING COILGUN ON EXPOSED SILICATE BEDROCK",
        hud_lines=("60 KM BEDROCK MASS DRIVER", "FUSION DRIVE: 400 EXAWATTS"),
        hud_color="0xFFB347",
        ken_burns="pan_left",
        label="7. The 60-km Bedrock Mass Accelerator",
    ),
    Shot(
        "visual", 6.5,
        clip_name="gd_05a", still_name="gd_05a.jpg",
        vo_name="gd_vo_05a_barrel.mp3",
        banner_title="BARREL ACCELERATION  ·  1,000 G",
        banner_sub="60 KM SUPERCONDUCTING COILGUN  ·  1-MEGATON BILLET",
        hud_lines=("COILGUN DRIVE: 400 EXAWATTS", "1-MEGATON SABOT SILICATE BILLET"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_in",
        label="8. Inside the 60-km Coilgun Barrel",
    ),
    Shot(
        "visual", 6.0,
        clip_name="gd_05b", still_name="gd_05b.jpg",
        vo_name="gd_vo_05b_muzzle.mp3",
        banner_title="MUZZLE BREAKOUT  ·  27.0 KM/S",
        banner_sub="TANGENTIAL HORIZONTAL LAUNCH OFF EQUATORIAL RIM",
        hud_lines=("PEAK MUZZLE: 27.0 KM/S", "FIRING ARC: PHI 12-60 DEG"),
        hud_color="0x5CE1E6",
        ken_burns="pan_right",
        label="9. Horizontal Muzzle Breakout at 27 km/s",
    ),
    Shot(
        "visual", 6.5,
        clip_name="gd_05c", still_name="gd_05c.jpg",
        vo_name="gd_vo_05c_stream.mp3",
        banner_title="SELF-LAUNCH SPIRAL  ·  YEAR +155",
        banner_sub="EQUAL & OPPOSITE RECOIL PRIES GANYMEDE FROM JUPITER",
        hud_lines=("MASS FLOW: 2,300 MT/S ROCK", "SPIRALING: 1.07M -> 26.5M KM"),
        hud_color="0xFF9F43",
        ken_burns="zoom_out",
        label="10. Tracer Stream Leaving Ganymede",
    ),
    Shot(
        "visual", 8.0,
        clip_name="gd_06", still_name="gd_06.jpg",
        vo_name="gd_vo_06_slingshot.mp3",
        banner_title="JUPITER SLINGSHOT  ·  YEAR +320",
        banner_sub="BACKWARD RECOIL PUSHES GANYMEDE OUT · SLUGS FALL TO MARS",
        hud_lines=("110-150 DEG GRAVITY BEND", "PURE RETROGRADE -> MARS"),
        hud_color="0xFF9F43",
        ken_burns="zoom_out",
        label="11. Jupiter Gravity Slingshot (Double Delivery)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="gd_07", still_name="gd_07.jpg",
        vo_name="gd_vo_07_rain.mp3",
        banner_title="FIRST ARRIVALS  ·  YEAR +400",
        banner_sub="44% OF DRY GANYMEDE LANDS FIRST  ·  ZERO CATCHER RING",
        hud_lines=("3.62e22 KG ROCK @ 8.2 KM/S", "DRY LAVA OCEAN: 1,737 K"),
        hud_color="0xFF7B29",
        ken_burns="pan_right",
        label="12. Propellant Slugs Raining Cleanly on Mars",
    ),
    Shot(
        "visual", 8.0,
        clip_name="gd_08", still_name="gd_08.jpg",
        vo_name="gd_vo_08_roche.mp3",
        banner_title="ROCHE LIMIT  ·  YEAR +653",
        banner_sub="PLUTO-SIZED IRON-RICH CORE  ·  3.09-YR FALL COMPLETE",
        hud_lines=("3.82e22 KG CORE (R=1,333 KM)", "AIM: 2.07 DEG -> 24.0 HR DAY"),
        hud_color="0xFF5733",
        ken_burns="zoom_in",
        label="13. Ganymede's Iron Core Crosses Mars's Roche Limit",
    ),
    Shot(
        "visual", 8.0,
        clip_name="gd_09", still_name="gd_09.jpg",
        vo_name="gd_vo_09_impact.mp3",
        banner_title="CORE MERGER  ·  YEAR +653",
        banner_sub="7.39 KM/S GIANT IMPACT  ·  REIGNITING MARS'S DYNAMO",
        hud_lines=("95.8% MASS RETAINED", "1.2e22 KG IRON CORE MERGER"),
        hud_color="0xFFB347",
        ken_burns="zoom_out",
        label="14. Planetary Core Merger",
    ),
    Shot(
        "visual", 8.0,
        clip_name="gd_10", still_name="gd_10.jpg",
        vo_name="gd_vo_10_newmars.mp3",
        banner_title="NEW MARS  ·  YEAR +1,200",
        banner_sub="DRY T^4 FREEZE (~317 YR)  ·  RESERVED ICE LOWERED AS RAIN",
        hud_lines=("3,531 KM  |  0.391 G  |  24.0 HR", "45% OCEAN  |  MAGNETIC SHIELD"),
        hud_color="0x57E389",
        ken_burns="zoom_in",
        label="15. Reborn Living Mars",
    ),
    Shot(
        "card", 4.2,
        vo_name="gd_vo_11_end.mp3",
        lines=("ONE MOON. TWO DELIVERIES.",),
        subtitle="THE LONG GARDEN",
        main_title=True,
        fade_in=0.4, fade_out=0.6,
        label="16. End Title Card",
    ),
    Shot(
        "card", 4.5,
        lines=("THE LONG GARDEN",),
        subtitle="THE GANYMEDE DROP  ·  CREATED WITH GEMINI NEON\nVideo: Google Flow (Omni 1.2 Flash · Veo 3.1 Lite)\n\u00a9 2026 Daniel Cardenas  \u00b7  All rights reserved",
        fade_in=0.5, fade_out=0.8,
        label="17. Closing Credit Card",
    ),
]


def pick_font(bold: bool = False) -> str:
    target = FONT_BOLD if bold else FONT_LIGHT
    return target if Path(target).exists() else FONT_FALLBACK


def run_ffmpeg(args: list[str]) -> None:
    proc = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed:\n{' '.join(args)}\n{proc.stderr[-1600:]}")


def probe_duration(path: Path) -> float | None:
    proc = subprocess.run(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
    )
    if proc.returncode != 0 or not proc.stdout.strip():
        return None
    try:
        return float(proc.stdout.strip())
    except ValueError:
        return None


def resolve_clip(shot: Shot) -> Path | None:
    if not shot.clip_name or not CLIPS_DIR.exists():
        return None
    exact = CLIPS_DIR / shot.clip_name
    if exact.exists():
        return exact
    exact_mp4 = CLIPS_DIR / f"{shot.clip_name}.mp4"
    if exact_mp4.exists():
        return exact_mp4
    # Require delimiter after clip_name so "gd_03" never matches "gd_03a_*" or "gd_03b_*".
    matches = sorted(
        list(CLIPS_DIR.glob(f"{shot.clip_name}_*.mp4")) + list(CLIPS_DIR.glob(f"{shot.clip_name}-*.mp4")),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    return matches[0] if matches else None


def resolve_still(shot: Shot) -> Path | None:
    if not shot.still_name:
        return None
    p = STILLS_DIR / shot.still_name
    if p.exists():
        return p
    for ext in (".png", ".jpeg", ".webp"):
        alt = p.with_suffix(ext)
        if alt.exists():
            return alt
    return None


def resolve_vo(shot: Shot) -> Path | None:
    if not shot.vo_name:
        return None
    p = AUDIO_DIR / shot.vo_name
    return p if p.exists() else None


def target_duration(shot: Shot, vo_path: Path | None) -> float:
    dur = shot.duration
    if vo_path is not None:
        vo_dur = probe_duration(vo_path)
        if vo_dur is not None:
            dur = max(dur, vo_dur + 0.90)
    return dur


def build_watermark_filter(
    tmp_dir: Path, tag: str, dur: float, idx: int, text: str = "\u00a9 Daniel Cardenas"
) -> str:
    x0, y0, x1, y1 = WATERMARK_PATHS[idx % len(WATERMARK_PATHS)]
    wm_file = tmp_dir / f"{tag}_wm.txt"
    wm_file.write_text(text, encoding="utf-8")
    font = pick_font(bold=False)
    x_expr = f"{x0 * WIDTH:.1f}+{(x1 - x0) * WIDTH:.1f}*(t/{max(dur, 0.1):.3f})"
    y_expr = f"{y0 * HEIGHT:.1f}+{(y1 - y0) * HEIGHT:.1f}*(t/{max(dur, 0.1):.3f})"
    return (
        f"drawtext=fontfile='{font}':textfile='{wm_file}':"
        f"fontcolor=white@{WATERMARK_OPACITY:.2f}:fontsize=22:"
        f"shadowcolor=black@0.18:shadowx=1:shadowy=1:"
        f"x='{x_expr}':y='{y_expr}'"
    )


def build_banner_filters(shot: Shot, dur: float, tmp_dir: Path, tag: str) -> list[str]:
    if not shot.banner_title:
        return []
    t0, t1 = 0.25, 0.70
    t3 = max(t1 + 0.5, dur - 0.25)
    t2 = max(t1 + 0.1, t3 - 0.40)
    alpha = (
        f"if(lt(t,{t0:.2f}),0,"
        f"if(lt(t,{t1:.2f}),(t-{t0:.2f})/{t1-t0:.2f},"
        f"if(lt(t,{t2:.2f}),1,"
        f"if(lt(t,{t3:.2f}),({t3:.2f}-t)/{t3-t2:.2f},0))))"
    )
    f_bold = pick_font(bold=True)
    f_light = pick_font(bold=False)
    t_file = tmp_dir / f"{tag}_bt.txt"
    t_file.write_text(shot.banner_title, encoding="utf-8")
    parts = [
        f"drawbox=x=76:y=936:w=4:h=64:color=white@0.85:t=fill:enable='between(t,{t0:.2f},{t3:.2f})'",
        f"drawtext=fontfile='{f_bold}':textfile='{t_file}':expansion=none:"
        f"fontcolor=white:fontsize=34:shadowcolor=black@0.90:shadowx=2:shadowy=2:"
        f"x=98:y=936:alpha='{alpha}'",
    ]
    if shot.banner_sub:
        s_file = tmp_dir / f"{tag}_bs.txt"
        s_file.write_text(shot.banner_sub, encoding="utf-8")
        parts.append(
            f"drawtext=fontfile='{f_light}':textfile='{s_file}':expansion=none:"
            f"fontcolor=0xD8E4F0:fontsize=22:shadowcolor=black@0.90:shadowx=2:shadowy=2:"
            f"x=98:y=978:alpha='{alpha}'"
        )
    return parts


def build_hud_filters(shot: Shot, dur: float, tmp_dir: Path, tag: str) -> list[str]:
    if not shot.hud_lines:
        return []
    f_bold = pick_font(bold=True)
    f_light = pick_font(bold=False)
    n = len(shot.hud_lines)
    bw = 540
    bh = 24 + n * 38
    bx = WIDTH - bw - 76
    by = 66
    t_start = 0.45
    t_end = max(t_start + 0.5, dur - 0.30)
    parts = [
        f"drawbox=x={bx}:y={by}:w={bw}:h={bh}:color=black@0.62:t=fill:enable='between(t,{t_start:.2f},{t_end:.2f})'",
        f"drawbox=x={bx}:y={by}:w=5:h={bh}:color={shot.hud_color}@0.95:t=fill:enable='between(t,{t_start:.2f},{t_end:.2f})'",
    ]
    for idx, line in enumerate(shot.hud_lines):
        lf = tmp_dir / f"{tag}_hud_{idx}.txt"
        lf.write_text(line, encoding="utf-8")
        font = f_bold if idx == 0 else f_light
        col = shot.hud_color if idx == 0 else "white"
        parts.append(
            f"drawtext=fontfile='{font}':textfile='{lf}':expansion=none:fontcolor={col}:fontsize=24:"
            f"shadowcolor=black@0.85:shadowx=1:shadowy=1:"
            f"x={bx + 20}:y={by + 16 + idx * 38}:enable='between(t,{t_start:.2f},{t_end:.2f})'"
        )
    return parts


def build_card_segment(out_path: Path, shot: Shot, idx: int, tmp_dir: Path) -> float:
    vo_path = resolve_vo(shot)
    dur = target_duration(shot, vo_path)
    filters: list[str] = []
    main_font = pick_font(bold=True)
    sub_font = pick_font(bold=False)
    main_size = 76 if shot.main_title else 58
    line_spacing = 72
    n = len(shot.lines)
    base_y = (HEIGHT // 2) - ((n - 1) * line_spacing) // 2 - (34 if shot.subtitle else 0)

    for lidx, line in enumerate(shot.lines):
        lf = tmp_dir / f"{out_path.stem}_l{lidx}.txt"
        lf.write_text(line, encoding="utf-8")
        filters.append(
            f"drawtext=fontfile='{main_font}':textfile='{lf}':"
            f"fontcolor=white:fontsize={main_size}:x=(w-text_w)/2:y={base_y + lidx * line_spacing}-text_h/2"
        )
    if shot.subtitle:
        sub_y = base_y + n * line_spacing + 18
        for sidx, sline in enumerate(shot.subtitle.split("\n")):
            sf = tmp_dir / f"{out_path.stem}_s{sidx}.txt"
            sf.write_text(sline, encoding="utf-8")
            color = "white@0.50" if "\u00a9" in sline else "0xCCCCCC"
            filters.append(
                f"drawtext=fontfile='{sub_font}':textfile='{sf}':"
                f"fontcolor={color}:fontsize=26:x=(w-text_w)/2:y={sub_y + sidx * 42}-text_h/2"
            )
    if "\u00a9" not in shot.subtitle:
        filters.append(
            build_watermark_filter(
                tmp_dir, out_path.stem, dur, idx,
                text="\u00a9 2026 Daniel Cardenas  \u00b7  All rights reserved",
            )
        )
    if shot.fade_in > 0:
        filters.append(f"fade=t=in:st=0:d={shot.fade_in:.3f}")
    if shot.fade_out > 0:
        filters.append(f"fade=t=out:st={max(0.0, dur - shot.fade_out):.3f}:d={shot.fade_out:.3f}")

    if vo_path is not None:
        run_ffmpeg([
            "ffmpeg", "-y",
            "-f", "lavfi", "-i", f"color=c=black:s={WIDTH}x{HEIGHT}:r={FPS}:d={dur:.3f}",
            "-i", str(vo_path),
            "-vf", ",".join(filters),
            "-af", f"aresample={AUDIO_RATE},aformat=channel_layouts=stereo,adelay=300|300,apad=whole_dur={dur:.3f},volume=1.18",
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
            "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}",
            str(out_path),
        ])
    else:
        run_ffmpeg([
            "ffmpeg", "-y",
            "-f", "lavfi", "-i", f"color=c=black:s={WIDTH}x{HEIGHT}:r={FPS}:d={dur:.3f}",
            "-f", "lavfi", "-i", f"anullsrc=r={AUDIO_RATE}:cl=stereo:d={dur:.3f}",
            "-vf", ",".join(filters),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
            "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}",
            str(out_path),
        ])
    return dur


def build_visual_segment(out_path: Path, shot: Shot, idx: int, tmp_dir: Path) -> tuple[float, str]:
    vo_path = resolve_vo(shot)
    dur = target_duration(shot, vo_path)
    clip_path = resolve_clip(shot)
    still_path = resolve_still(shot)

    overlays = [
        *build_banner_filters(shot, dur, tmp_dir, out_path.stem),
        *build_hud_filters(shot, dur, tmp_dir, out_path.stem),
        build_watermark_filter(tmp_dir, out_path.stem, dur, idx),
    ]
    if shot.fade_in > 0:
        overlays.append(f"fade=t=in:st=0:d={shot.fade_in:.3f}")
    if shot.fade_out > 0:
        overlays.append(f"fade=t=out:st={max(0.0, dur - shot.fade_out):.3f}:d={shot.fade_out:.3f}")

    if clip_path is not None:
        src_dur = probe_duration(clip_path) or dur
        pts_scale = max(1.0, dur / max(src_dur, 0.5))
        vf_parts = [
            f"scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=increase",
            f"crop={WIDTH}:{HEIGHT}",
            f"setpts={pts_scale:.4f}*PTS",
            f"fps={FPS}",
            *overlays,
        ]
        cmd = ["ffmpeg", "-y", "-i", str(clip_path)]
        if vo_path is not None:
            cmd.extend(["-i", str(vo_path)])
            af = f"aresample={AUDIO_RATE},aformat=channel_layouts=stereo,adelay=300|300,apad=whole_dur={dur:.3f},volume=1.18"
            cmd.extend(["-vf", ",".join(vf_parts), "-af", af, "-map", "0:v:0", "-map", "1:a:0"])
        else:
            cmd.extend(["-f", "lavfi", "-i", f"anullsrc=r={AUDIO_RATE}:cl=stereo:d={dur:.3f}"])
            cmd.extend(["-vf", ",".join(vf_parts), "-map", "0:v:0", "-map", "1:a:0"])
        cmd.extend([
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
            "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}",
            str(out_path),
        ])
        run_ffmpeg(cmd)
        return dur, f"VIDEO ({clip_path.name})"

    if still_path is None:
        raise FileNotFoundError(f"Missing both clip and still for {shot.label}")

    frames = max(1, int(round(dur * FPS)))
    if shot.ken_burns == "zoom_out":
        zp = f"zoompan=z='1.12-0.10*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={WIDTH}x{HEIGHT}:fps={FPS}"
    elif shot.ken_burns == "pan_right":
        zp = f"zoompan=z='1.10':x='(iw-iw/zoom)*on/{frames}':y='ih/2-(ih/zoom/2)':d={frames}:s={WIDTH}x{HEIGHT}:fps={FPS}"
    elif shot.ken_burns == "pan_left":
        zp = f"zoompan=z='1.10':x='(iw-iw/zoom)*(1-on/{frames})':y='ih/2-(ih/zoom/2)':d={frames}:s={WIDTH}x{HEIGHT}:fps={FPS}"
    else:
        zp = f"zoompan=z='1.00+0.10*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={WIDTH}x{HEIGHT}:fps={FPS}"

    vf_parts = [
        f"scale={WIDTH*2}:{HEIGHT*2}:force_original_aspect_ratio=increase",
        f"crop={WIDTH*2}:{HEIGHT*2}",
        zp,
        "format=yuv420p",
        *overlays,
    ]
    cmd = ["ffmpeg", "-y", "-i", str(still_path)]
    if vo_path is not None:
        cmd.extend(["-i", str(vo_path)])
        af = f"aresample={AUDIO_RATE},aformat=channel_layouts=stereo,adelay=300|300,apad=whole_dur={dur:.3f},volume=1.18"
        cmd.extend(["-vf", ",".join(vf_parts), "-af", af, "-map", "0:v:0", "-map", "1:a:0"])
    else:
        cmd.extend(["-f", "lavfi", "-i", f"anullsrc=r={AUDIO_RATE}:cl=stereo:d={dur:.3f}"])
        cmd.extend(["-vf", ",".join(vf_parts), "-map", "0:v:0", "-map", "1:a:0"])
    cmd.extend([
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
        "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}",
        str(out_path),
    ])
    run_ffmpeg(cmd)
    return dur, f"STILL ({still_path.name})"


def archive_old_renders() -> None:
    archive_dir = OUT_DIR / "archive"
    for old in OUT_DIR.glob("ganymede-drop-*.mp4"):
        archive_dir.mkdir(parents=True, exist_ok=True)
        dest = archive_dir / old.name
        shutil.move(str(old), str(dest))
        print(f"  Archived previous render -> {dest.relative_to(NEON_DIR)}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Assemble 'The Ganymede Drop' episode.")
    parser.add_argument("--check", action="store_true", help="Inspect asset readiness without rendering.")
    args = parser.parse_args()

    if args.check:
        for idx, shot in enumerate(TIMELINE, 1):
            vo = resolve_vo(shot)
            vo_s = f"{probe_duration(vo):.2f}s" if vo else "-"
            if shot.kind == "card":
                src = "CARD"
            else:
                c = resolve_clip(shot)
                s = resolve_still(shot)
                src = f"VIDEO:{c.name}" if c else (f"STILL:{s.name}" if s else "MISSING")
            print(f"{idx:2d}. {shot.label:48s} | {src:22s} | VO: {vo_s}")
        return 0

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    archive_old_renders()
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    final_mp4 = OUT_DIR / f"ganymede-drop-{ts}.mp4"

    with tempfile.TemporaryDirectory(prefix="ganymede_drop_build_") as tmp:
        tmp_dir = Path(tmp)
        seg_files: list[Path] = []
        total_dur = 0.0
        for idx, shot in enumerate(TIMELINE):
            seg_path = tmp_dir / f"seg_{idx:02d}.mp4"
            if shot.kind == "card":
                dur = build_card_segment(seg_path, shot, idx, tmp_dir)
                src_info = "CARD"
            else:
                dur, src_info = build_visual_segment(seg_path, shot, idx, tmp_dir)
            seg_files.append(seg_path)
            total_dur += dur
            print(f"  [{idx+1:02d}/{len(TIMELINE)}] {shot.label:46s} | {dur:5.2f}s | {src_info}")

        concat_list = tmp_dir / "concat.txt"
        concat_list.write_text("\n".join(f"file '{p}'" for p in seg_files) + "\n", encoding="utf-8")
        joined_mp4 = tmp_dir / "joined.mp4"
        run_ffmpeg([
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17",
            "-c:a", "aac", "-b:a", "192k",
            str(joined_mp4),
        ])

        score_wav = AUDIO_DIR / "gd_score_bed.wav"
        if score_wav.exists():
            run_ffmpeg([
                "ffmpeg", "-y",
                "-i", str(joined_mp4),
                "-i", str(score_wav),
                "-filter_complex",
                f"[1:a]atrim=0:{total_dur:.3f},afade=t=out:st={max(0.0, total_dur-2.5):.3f}:d=2.5,volume=0.34[bg];"
                f"[0:a][bg]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[aout]",
                "-map", "0:v:0", "-map", "[aout]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                str(final_mp4),
            ])
        else:
            shutil.copy2(joined_mp4, final_mp4)

    print(f"\nDONE! Built {total_dur:.1f}s ({len(TIMELINE)} shots) -> {final_mp4}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
