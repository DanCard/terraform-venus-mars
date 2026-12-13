#!/usr/bin/env python3
"""Assemble the off-topic bonus episode "GRAVITY IS FREE" (What If We Built a Too-Hot Mars?).

Paths resolved relative to this script (neon/scripts/ -> neon/):
  - Episode clips:      neon/clips/hot-mars/hm_01..hm_09*.mp4 (auto-fallback to stills!)
  - Reused Ring clip:   neon/clips/clip_05_h3.mp4 (Shot 11)
  - Storyboard stills:  neon/storyboard/hot-mars/hm_01.jpg .. hm_09.jpg
  - Audio & score:      neon/audio/hot-mars/hm_vo_*.mp3 + hm_score_bed.wav
  - Output MP4:         neon/out/hot-mars-gravity-is-free-YYYYMMDD-HHMMSS.mp4
                        (older hot-mars renders archived to neon/out/archive/)

Canon watermark rules:
  - 20% opaque (80% transparent) slowly drifting "© Daniel Cardenas" on every visual shot,
    different start position and drift direction per shot.
  - Text-only cards carry ONE slowly moving 20%-opaque "© 2026 Daniel Cardenas · All rights reserved".
  - Closing credit card prints its own static 50%-opaque copyright line with no duplicate.

Usage:
  python3 neon/scripts/assemble_hot_mars_neon.py
  python3 neon/scripts/assemble_hot_mars_neon.py --check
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
EP_CLIPS_DIR = CLIPS_DIR / "hot-mars"
STILLS_DIR = NEON_DIR / "storyboard" / "hot-mars"
AUDIO_DIR = NEON_DIR / "audio" / "hot-mars"
OUT_DIR = NEON_DIR / "out"

WIDTH = 1920
HEIGHT = 1080
FPS = 24
AUDIO_RATE = 48000
WATERMARK_OPACITY = 0.20

FONT_LIGHT = "/usr/share/fonts/truetype/noto/NotoSans-Light.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FONT_FALLBACK = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# Different position & slow drift direction per shot (x0, y0, x1, y1 fractions)
WATERMARK_PATHS: tuple[tuple[float, float, float, float], ...] = (
    (0.06, 0.08, 0.20, 0.08),   # top-left -> right
    (0.84, 0.14, 0.72, 0.24),   # top-right -> down-left
    (0.08, 0.84, 0.20, 0.76),   # bottom-left -> up-right
    (0.76, 0.86, 0.62, 0.86),   # bottom-right -> left
    (0.10, 0.30, 0.10, 0.50),   # left-mid -> down
    (0.82, 0.58, 0.82, 0.38),   # right-mid -> up
    (0.32, 0.10, 0.48, 0.14),   # top-center -> down-right
    (0.56, 0.84, 0.40, 0.80),   # bottom-center -> up-left
    (0.14, 0.64, 0.28, 0.54),   # lower-left -> up-right
    (0.72, 0.26, 0.58, 0.34),   # upper-right -> down-left
    (0.24, 0.16, 0.38, 0.12),   # upper-left -> up-right
    (0.46, 0.66, 0.64, 0.66),   # lower-center -> right
)


@dataclass(frozen=True)
class Shot:
    kind: str  # "visual" | "card"
    duration: float
    clip_name: str = ""
    still_name: str = ""
    vo_name: str = ""
    shared_clip: bool = False  # look in neon/clips/ instead of neon/clips/hot-mars/
    fade_in: float = 0.25
    fade_out: float = 0.25
    lines: tuple[str, ...] = ()
    subtitle: str = ""
    main_title: bool = False
    banner_title: str = ""
    banner_sub: str = ""
    hud_lines: tuple[str, ...] = ()
    hud_color: str = "0xFFB347"  # warm amber warning accent
    steam_counter: bool = False  # animated 5,950 -> 1,427,640 YR counter on Shot 9
    ken_burns: str = "zoom_in"   # zoom_in | zoom_out | pan_right | pan_left
    label: str = ""


TIMELINE: list[Shot] = [
    Shot(
        "card", 5.5,
        vo_name="hm_vo_01_open.mp3",
        lines=("WHAT IF WE SKIPPED THE RING?",),
        subtitle="THE LONG GARDEN  ·  BONUS EPISODE",
        fade_in=0.6, fade_out=0.4,
        label="1. Cold Open — The Question",
    ),
    Shot(
        "visual", 8.0,
        clip_name="hm_01", still_name="hm_01.jpg",
        vo_name="hm_vo_02_vance.mp3",
        banner_title="EARTH ASSEMBLY  ·  YEAR +401",
        banner_sub="THE DIRECT LITHOBRAKING AMENDMENT",
        ken_burns="zoom_in",
        label="2. Geneva — Vance Deletes the Ring",
    ),
    Shot(
        "visual", 7.0,
        clip_name="hm_02", still_name="hm_02.jpg",
        vo_name="hm_vo_03_approach.mp3",
        banner_title="MARS APPROACH  ·  YEAR +402",
        banner_sub="PROBLEM 1  ·  HYPERVELOCITY IMPACT",
        hud_lines=("MERCURY ROCK: 45 KM/S", "62x MARS ESCAPE ENERGY"),
        ken_burns="zoom_in",
        label="3. Problem 1 — 45 km/s Approach",
    ),
    Shot(
        "visual", 8.0,
        clip_name="hm_03", still_name="hm_03.jpg",
        vo_name="hm_vo_04_erosion.mp3",
        banner_title="ACIDALIA PLANITIA  ·  YEAR +402",
        banner_sub="IMPACT EROSION & EARTH-CROSSING EJECTA",
        hud_lines=("DELIVERED: +1.0 Mt", "BLASTED TO SPACE: -1.4 Mt"),
        hud_color="0xFF5C4D",
        ken_burns="zoom_out",
        label="4. Impact Erosion — Shrinking Mars",
    ),
    Shot(
        "visual", 8.0,
        clip_name="hm_04", still_name="hm_04.jpg",
        vo_name="hm_vo_05_star.mp3",
        banner_title="MARS  ·  YEAR +550",
        banner_sub="PROBLEM 2  ·  ROCK-VAPOR MINI-STAR",
        hud_lines=("SURFACE TEMP: 4,358 K", "BOILING ROCK: ~2,800 K", "FLUX: 3.45 x 10^21 W"),
        hud_color="0xFF7B29",
        ken_burns="zoom_out",
        label="5. Problem 2 — 4,358 K Mini-Star",
    ),
    Shot(
        "visual", 8.0,
        clip_name="hm_05", still_name="hm_05.jpg",
        vo_name="hm_vo_06_earth_night.mp3",
        banner_title="EARTH (2:00 AM)  ·  YEAR +550",
        banner_sub="THE NIGHT NOBODY SLEPT",
        hud_lines=("NIGHT SKY GLARE", "90x BRIGHTER THAN FULL MOON"),
        ken_burns="pan_right",
        label="6. Earth 2:00 AM — Midnight Sunglasses & Owl",
    ),
    Shot(
        "visual", 7.0,
        clip_name="hm_06", still_name="hm_06.jpg",
        vo_name="hm_vo_07_magma.mp3",
        banner_title="MARS  ·  YEAR +1,401",
        banner_sub="PROBLEM 3  ·  MAGMA COOL-DOWN",
        hud_lines=("BARE MAGMA T^4 FREEZE: ~360 YR", "CALM CRUST (780 m): ~6,000 YR"),
        ken_burns="pan_left",
        label="7. Problem 3 — Magma Freeze & Calm Crust Wait",
    ),
    Shot(
        "visual", 7.0,
        clip_name="hm_07", still_name="hm_07.jpg",
        vo_name="hm_vo_08_quench.mp3",
        banner_title="MARS ORBIT  ·  YEAR +1,401",
        banner_sub="LIVE STREAM  ·  @QUENCHKING  ·  4.1B VIEWERS",
        hud_lines=("@QUENCHKING LIVE", "DUMPING SNOWBANK ICE"),
        hud_color="0x5CE1E6",
        ken_burns="zoom_in",
        label="8. @QuenchKing Speedruns Terraforming",
    ),
    Shot(
        "visual", 8.0,
        clip_name="hm_08", still_name="hm_08.jpg",
        vo_name="hm_vo_09_steam.mp3",
        banner_title="SIMPSON-NAKAJIMA LOCK  ·  YEAR +1,401",
        banner_sub="RUNAWAY STEAM GREENHOUSE TRAP (280 W/m2 CAP)",
        hud_color="0xFF4D4D",
        steam_counter=True,
        ken_burns="zoom_out",
        label="9. Runaway Steam Trap — 1.43 Million Years",
    ),
    Shot(
        "visual", 5.5,
        clip_name="hm_09", still_name="hm_09.jpg",
        vo_name="hm_vo_10_approved.mp3",
        banner_title="EARTH ASSEMBLY  ·  YEAR +401",
        banner_sub="BACK IN REALITY  ·  UNANIMOUS VOTE",
        hud_lines=("DIRECT IMPACT: REJECTED", "ORBITAL RING: APPROVED"),
        hud_color="0x57E389",
        ken_burns="zoom_in",
        label="10. Geneva — Build the Ring",
    ),
    Shot(
        "visual", 7.5,
        clip_name="clip_05_h3.mp4", still_name="",
        shared_clip=True,
        vo_name="hm_vo_11_ring.mp3",
        banner_title="MARS ORBIT  ·  YEAR +980",
        banner_sub="CANON PLAN  ·  THE RING CATCHER & SPACE ELEVATOR",
        hud_lines=("1,500 K ORBITAL RADIATORS", "MARS READY: YEAR +1,500"),
        hud_color="0x57E389",
        label="11. Canon Payoff — The Ring Hero Shot",
    ),
    Shot(
        "card", 5.5,
        vo_name="hm_vo_12_punch.mp3",
        lines=("GRAVITY IS RARELY FREE.",),
        subtitle="THE LONG GARDEN",
        main_title=True,
        fade_in=0.5, fade_out=0.7,
        label="12. Punchline Card",
    ),
    Shot(
        "card", 4.5,
        lines=("THE LONG GARDEN",),
        subtitle="BONUS EPISODE  ·  CREATED WITH GEMINI NEON\nVideo: Gemini Flow  ·  Local Video: MiniMax-H3\n\u00a9 2026 Daniel Cardenas  \u00b7  All rights reserved",
        fade_in=0.5, fade_out=0.8,
        label="13. Closing Credit Card",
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
    # Also allow .png fallback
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

    if shot.steam_counter:
        # Animated 4-stage runaway steam cooling odometer in upper-right HUD box
        bx, by, bw, bh = 1320, 66, 524, 128
        parts.append(f"drawbox=x={bx}:y={by}:w={bw}:h={bh}:color=black@0.68:t=fill:enable='gte(t,0.3)'")
        parts.append(f"drawbox=x={bx}:y={by}:w=6:h={bh}:color=0xFF4D4D@0.95:t=fill:enable='gte(t,0.3)'")
        hdr = tmp_dir / f"{tag}_shdr.txt"
        hdr.write_text("MARS COOL-DOWN WAIT (280 W/m2 STEAM CAP)", encoding="utf-8")
        parts.append(
            f"drawtext=fontfile='{f_light}':textfile='{hdr}':fontcolor=0xFFCCCC:fontsize=20:"
            f"x={bx + 22}:y={by + 18}:enable='gte(t,0.3)'"
        )
        stages = [
            (0.30, 1.80, "5,950 YEARS", "0xFFB347"),
            (1.80, 3.10, "48,000 YEARS", "0xFF8847"),
            (3.10, 4.40, "310,000 YEARS", "0xFF5C4D"),
            (4.40, dur,  "1,427,640 YEARS", "0xFF3333"),
        ]
        for sidx, (ts, te, txt, col) in enumerate(stages):
            sf = tmp_dir / f"{tag}_st{sidx}.txt"
            sf.write_text(txt, encoding="utf-8")
            parts.append(
                f"drawtext=fontfile='{f_bold}':textfile='{sf}':fontcolor={col}:fontsize=44:"
                f"shadowcolor=black@0.9:shadowx=2:shadowy=2:"
                f"x={bx + 22}:y={by + 56}:enable='between(t,{ts:.2f},{te:.2f})'"
            )
        return parts

    if not shot.hud_lines:
        return []

    n = len(shot.hud_lines)
    bw = 500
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
            f"drawtext=fontfile='{font}':textfile='{lf}':fontcolor={col}:fontsize=24:"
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

    # Smooth Ken Burns zoom/pan on high-res still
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
    for old in OUT_DIR.glob("hot-mars-gravity-is-free-*.mp4"):
        archive_dir.mkdir(parents=True, exist_ok=True)
        dest = archive_dir / old.name
        shutil.move(str(old), str(dest))
        print(f"  Archived previous render -> {dest.relative_to(NEON_DIR)}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Assemble 'Gravity Is Free' (Hot Mars bonus episode).")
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
            print(f"{idx:2d}. {shot.label:44s} | {src:22s} | VO: {vo_s}")
        return 0

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    archive_old_renders()
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    final_mp4 = OUT_DIR / f"hot-mars-gravity-is-free-{ts}.mp4"

    with tempfile.TemporaryDirectory(prefix="hot_mars_build_") as tmp:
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
            print(f"  [{idx+1:02d}/{len(TIMELINE)}] {shot.label:42s} | {dur:5.2f}s | {src_info}")

        concat_list = tmp_dir / "concat.txt"
        concat_list.write_text("\n".join(f"file '{p}'" for p in seg_files) + "\n", encoding="utf-8")
        joined_mp4 = tmp_dir / "joined.mp4"
        run_ffmpeg([
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17",
            "-c:a", "aac", "-b:a", "192k",
            str(joined_mp4),
        ])

        score_wav = AUDIO_DIR / "hm_score_bed.wav"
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
