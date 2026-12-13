#!/usr/bin/env python3
"""Assemble Episode 1: "FIRST SHOT AT THE TERMINATOR" (Mercury · Era I · Year +25).

Paths resolved relative to this script (neon/scripts/ -> neon/):
  - Episode clips:      neon/clips/first-shot-mercury/fm_01..fm_10*.mp4 (auto-fallback to stills!)
  - Reused Forge clip:  neon/clips/clip_04_rock_h3.mp4 (Shot 12, Year +750 payoff)
  - Storyboard stills:  neon/storyboard/first-shot-mercury/fm_01.jpg .. fm_10.jpg
  - Audio & score:      neon/audio/first-shot-mercury/fm_vo_*.mp3 + fm_score_bed.wav
  - Output MP4:         neon/out/first-shot-mercury-YYYYMMDD-HHMMSS.mp4
                        (older first-shot-mercury renders archived to neon/out/archive/)

Canon watermark rules:
  - 20% opaque (80% transparent) slowly drifting "© Daniel Cardenas" on every visual shot,
    different start position and drift direction per shot.
  - Text-only cards carry ONE slowly moving 20%-opaque "© 2026 Daniel Cardenas · All rights reserved".
  - Closing credit card prints its own static 50%-opaque copyright line with no duplicate.

Usage:
  python3 neon/scripts/assemble_first_shot_neon.py
  python3 neon/scripts/assemble_first_shot_neon.py --check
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
CLIPS_DIR = NEON_DIR / "clips"
EP_CLIPS_DIR = CLIPS_DIR / "first-shot-mercury"
STILLS_DIR = NEON_DIR / "storyboard" / "first-shot-mercury"
AUDIO_DIR = NEON_DIR / "audio" / "first-shot-mercury"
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
)


@dataclass(frozen=True)
class Shot:
    kind: str  # "visual" | "card"
    duration: float
    clip_name: str = ""
    still_name: str = ""
    vo_name: str = ""
    shared_clip: bool = False
    fade_in: float = 0.25
    fade_out: float = 0.25
    lines: tuple[str, ...] = ()
    subtitle: str = ""
    main_title: bool = False
    banner_title: str = ""
    banner_sub: str = ""
    hud_lines: tuple[str, ...] = ()
    hud_color: str = "0xFFB347"
    align_counter: bool = False  # animated 82.2 mm -> 0.3 mm rail cool-down HUD on Shot 8
    ken_burns: str = "zoom_in"
    label: str = ""


TIMELINE: list[Shot] = [
    Shot(
        "card", 3.5,
        lines=("FIRST SHOT AT THE TERMINATOR",),
        subtitle="THE LONG GARDEN  ·  ERA I: THE FORGE  ·  YEAR +25",
        fade_in=0.5, fade_out=0.4,
        label="1. Cold Open Title Card (no monologue)",
    ),
    Shot(
        "visual", 8.0,
        clip_name="fm_01", still_name="fm_01.jpg",
        vo_name="fm_vo_02_landing.mp3",
        banner_title="MERCURY DESCENT  ·  YEAR +25",
        banner_sub="VULCAN-1  ·  ZERO ATMOSPHERE PROPULSIVE LANDING",
        hud_lines=("PROPULSIVE DV: 3.39 KM/S", "1,650 t LANDER -> 500 t PAYLOAD"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_in",
        label="2. Propulsive Touchdown at Prokofiev Rim",
    ),
    Shot(
        "visual", 8.0,
        clip_name="fm_02", still_name="fm_02.jpg",
        vo_name="fm_vo_03_cliff.mp3",
        banner_title="PROKOFIEV RIM  ·  75° N",
        banner_sub="600 K THERMAL CLIFF  ·  10.6x EARTH SUNLIGHT",
        hud_lines=("SUNLIT ROCK: 703 K (430 C)", "SHADOW TRENCH: 100 K (-173 C)"),
        hud_color="0xFF7B29",
        ken_burns="pan_right",
        label="3. The 600 K Thermal Cliff",
    ),
    Shot(
        "visual", 8.0,
        clip_name="fm_03", still_name="fm_03.jpg",
        vo_name="fm_vo_04_trench.mp3",
        banner_title="TEST TRACK ONE  ·  DAY +41",
        banner_sub="SEED FACTORY REFINING LOCAL MERCURY IRON",
        hud_lines=("PROTOTYPE: 12 KM COILGUN", "1,000 KG BILLET -> 10 KM/S"),
        hud_color="0xFFB347",
        ken_burns="pan_left",
        label="4. Bootstrapping Under Silver Sun-Foils",
    ),
    Shot(
        "visual", 8.0,
        clip_name="fm_04", still_name="fm_04.jpg",
        vo_name="fm_vo_05_vacuum.mp3",
        banner_title="VACUUM FAILURE  ·  <10^-14 BAR",
        banner_sub="COLD-WELDED BEARINGS & 100 KV DUST ARCS",
        hud_lines=("TITANIUM COLD-WELDING", "ELECTROSTATIC IRON DUST ARC"),
        hud_color="0xC77DFF",
        ken_burns="zoom_in",
        label="5. Cold Welds & Iron Ghosts",
    ),
    Shot(
        "visual", 7.5,
        clip_name="fm_05", still_name="fm_05.jpg",
        vo_name="fm_vo_06_sunrise.mp3",
        banner_title="TERMINATOR ADVANCE  ·  75° N",
        banner_sub="MERCURY SOLAR DAY = 176 EARTH DAYS",
        hud_lines=("SUNRISE CRAWL: 0.26 M/S", "MUZZLE EXPOSURE: 04:00:00"),
        hud_color="0xFF7B29",
        ken_burns="zoom_out",
        label="6. The Crawling Wall of Fire",
    ),
    Shot(
        "visual", 8.0,
        clip_name="fm_06", still_name="fm_06.jpg",
        vo_name="fm_vo_07_buckle.mp3",
        banner_title="SECTOR 7  ·  T-MINUS 38 MIN",
        banner_sub="TORN MYLAR SUN-FOIL  ·  THERMAL RAIL BUCKLE",
        hud_lines=("DEFLECTION: 82.2 mm (+15 K)", "SABOT GAP: 5.0 mm -> ABORT"),
        hud_color="0xFF4D4D",
        ken_burns="zoom_in",
        label="7. Sector 7 — 82 mm Rail Buckle",
    ),
    Shot(
        "visual", 8.0,
        clip_name="fm_07", still_name="fm_07.jpg",
        vo_name="fm_vo_08_quench.mp3",
        banner_title="EMERGENCY QUENCH  ·  SECTOR 7",
        banner_sub="55.7 TONNES LIQUID NITROGEN (-250 K COOL-DOWN)",
        hud_color="0x5CE1E6",
        align_counter=True,
        ken_burns="pan_right",
        label="8. Foil Patch & Emergency LN2 Quench",
    ),
    Shot(
        "visual", 6.5,
        clip_name="fm_08", still_name="fm_08.jpg",
        vo_name="fm_vo_09_bunker.mp3",
        banner_title="STEWARD CORE  ·  T-MINUS 00:05",
        banner_sub="AUTONOMOUS FIRING NODE  ·  ALL 12 SECTORS LOCKED",
        hud_lines=("ALIGNMENT: 0.3 mm (NOMINAL)", "CHARGE: 58.8 GJ  |  PEAK: 49 GW"),
        hud_color="0x57E389",
        ken_burns="zoom_in",
        label="9. Steward Firing Vault — Autonomous Launch",
    ),
    Shot(
        "visual", 7.5,
        clip_name="fm_09", still_name="fm_09.jpg",
        vo_name="fm_vo_10_barrel.mp3",
        banner_title="TEST TRACK ONE  ·  425 G",
        banner_sub="TRANSIT: 2.40 S  ·  RECOIL: 4.17 MN (425 t-FORCE)",
        hud_lines=("PEAK PULSE: 49.0 GW", "10 MICROSECONDS / COIL STAGE"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_in",
        label="10. 49 GW Induction Wave Down the Trench",
    ),
    Shot(
        "visual", 8.0,
        clip_name="fm_10", still_name="fm_10.jpg",
        vo_name="fm_vo_11_muzzle.mp3",
        banner_title="MUZZLE BREAKOUT  ·  10.04 KM/S",
        banner_sub="MERCURY ESCAPE VELOCITY: 4.25 KM/S  ·  CLEARED",
        hud_lines=("MUZZLE: 10.04 KM/S", "TRACK INTEGRITY: 99.8%"),
        hud_color="0x57E389",
        ken_burns="zoom_out",
        label="11. First Shot Clears Mercury!",
    ),
    Shot(
        "visual", 8.0,
        clip_name="clip_04_rock_h3.mp4", still_name="",
        shared_clip=True,
        vo_name="fm_vo_12_forge.mp3",
        banner_title="THE FORGE  ·  YEAR +750",
        banner_sub="FULL SCALE: 120 KM CANYONS  ·  108.4 KM/S TO MARS",
        hud_lines=("FULL SCALE: 1.33 BILLION t/S", "PUSHING MERCURY TO VENUS"),
        hud_color="0xFFB347",
        label="12. Era II Payoff — Full-Scale Forge Mass Drivers",
    ),
    Shot(
        "card", 4.2,
        vo_name="fm_vo_13_end.mp3",
        lines=("THE FORGE IS OPEN.",),
        subtitle="THE LONG GARDEN",
        main_title=True,
        fade_in=0.4, fade_out=0.6,
        label="13. End Title Card",
    ),
    Shot(
        "card", 4.5,
        lines=("THE LONG GARDEN",),
        subtitle="ERA I: FIRST SHOT AT THE TERMINATOR  ·  CREATED WITH GEMINI NEON\nVideo: Gemini Flow  ·  Local Video: MiniMax-H3\n\u00a9 2026 Daniel Cardenas  \u00b7  All rights reserved",
        fade_in=0.5, fade_out=0.8,
        label="14. Closing Credit Card",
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
    if not shot.clip_name:
        return None
    base_dir = CLIPS_DIR if shot.shared_clip else EP_CLIPS_DIR
    if not base_dir.exists():
        return None
    exact = base_dir / shot.clip_name
    if exact.exists():
        return exact
    matches = sorted(base_dir.glob(f"{shot.clip_name}*.mp4"), key=lambda p: p.stat().st_mtime, reverse=True)
    return matches[0] if matches else None


def resolve_still(shot: Shot) -> Path | None:
    if not shot.still_name:
        return None
    p = STILLS_DIR / shot.still_name
    if p.exists():
        return p
    p_png = p.with_suffix(".png")
    return p_png if p_png.exists() else None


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
        f"drawtext=fontfile='{f_bold}':textfile='{t_file}':"
        f"fontcolor=white:fontsize=34:shadowcolor=black@0.90:shadowx=2:shadowy=2:"
        f"x=98:y=936:alpha='{alpha}'",
    ]
    if shot.banner_sub:
        s_file = tmp_dir / f"{tag}_bs.txt"
        s_file.write_text(shot.banner_sub, encoding="utf-8")
        parts.append(
            f"drawtext=fontfile='{f_light}':textfile='{s_file}':"
            f"fontcolor=0xD8E4F0:fontsize=22:shadowcolor=black@0.90:shadowx=2:shadowy=2:"
            f"x=98:y=978:alpha='{alpha}'"
        )
    return parts


def build_hud_filters(shot: Shot, dur: float, tmp_dir: Path, tag: str) -> list[str]:
    parts: list[str] = []
    f_bold = pick_font(bold=True)
    f_light = pick_font(bold=False)

    if shot.align_counter:
        bx, by, bw, bh = 1320, 66, 524, 128
        parts.append(f"drawbox=x={bx}:y={by}:w={bw}:h={bh}:color=black@0.68:t=fill:enable='gte(t,0.3)'")
        parts.append(f"drawbox=x={bx}:y={by}:w=6:h={bh}:color=0x5CE1E6@0.95:t=fill:enable='gte(t,0.3)'")
        hdr = tmp_dir / f"{tag}_ahdr.txt"
        hdr.write_text("SECTOR 7 LASER RAIL ALIGNMENT (LN2 QUENCH)", encoding="utf-8")
        parts.append(
            f"drawtext=fontfile='{f_light}':textfile='{hdr}':fontcolor=0xCCF6FF:fontsize=20:"
            f"x={bx + 22}:y={by + 18}:enable='gte(t,0.3)'"
        )
        stages = [
            (0.30, 2.20, "82.2 mm  (ABORT)", "0xFF4D4D"),
            (2.20, 4.00, "34.0 mm  (COOLING)", "0xFF8847"),
            (4.00, 5.80, " 4.1 mm  (CLEARING)", "0xFFB347"),
            (5.80, dur,  " 0.3 mm  (LOCKED)", "0x57E389"),
        ]
        for sidx, (ts, te, txt, col) in enumerate(stages):
            sf = tmp_dir / f"{tag}_al{sidx}.txt"
            sf.write_text(txt, encoding="utf-8")
            parts.append(
                f"drawtext=fontfile='{f_bold}':textfile='{sf}':fontcolor={col}:fontsize=40:"
                f"shadowcolor=black@0.9:shadowx=2:shadowy=2:"
                f"x={bx + 22}:y={by + 58}:enable='between(t,{ts:.2f},{te:.2f})'"
            )
        return parts

    if not shot.hud_lines:
        return []

    n = len(shot.hud_lines)
    bw = 524
    bh = 24 + n * 38
    bx = WIDTH - bw - 76
    by = 66
    t_start = 0.45
    t_end = max(t_start + 0.5, dur - 0.30)
    parts.append(f"drawbox=x={bx}:y={by}:w={bw}:h={bh}:color=black@0.62:t=fill:enable='between(t,{t_start:.2f},{t_end:.2f})'")
    parts.append(f"drawbox=x={bx}:y={by}:w=5:h={bh}:color={shot.hud_color}@0.95:t=fill:enable='between(t,{t_start:.2f},{t_end:.2f})'")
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
    main_size = 76 if shot.main_title else 54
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
    for old in OUT_DIR.glob("first-shot-mercury-*.mp4"):
        archive_dir.mkdir(parents=True, exist_ok=True)
        dest = archive_dir / old.name
        shutil.move(str(old), str(dest))
        print(f"  Archived previous render -> {dest.relative_to(NEON_DIR)}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Assemble 'First Shot at the Terminator' (Mercury Episode 1).")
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
            print(f"{idx:2d}. {shot.label:46s} | {src:22s} | VO: {vo_s}")
        return 0

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    archive_old_renders()
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    final_mp4 = OUT_DIR / f"first-shot-mercury-{ts}.mp4"

    with tempfile.TemporaryDirectory(prefix="first_shot_build_") as tmp:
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
            print(f"  [{idx+1:02d}/{len(TIMELINE)}] {shot.label:44s} | {dur:5.2f}s | {src_info}")

        concat_list = tmp_dir / "concat.txt"
        concat_list.write_text("\n".join(f"file '{p}'" for p in seg_files) + "\n", encoding="utf-8")
        joined_mp4 = tmp_dir / "joined.mp4"
        run_ffmpeg([
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17",
            "-c:a", "aac", "-b:a", "192k",
            str(joined_mp4),
        ])

        score_wav = AUDIO_DIR / "fm_score_bed.wav"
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
