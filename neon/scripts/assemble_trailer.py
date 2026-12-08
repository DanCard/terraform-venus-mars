#!/usr/bin/env python3
"""Assemble the THE LONG GARDEN theatrical trailer from Google Flow (Veo 3.1) clips.

Paths are resolved relative to this script's location (neon/scripts/ -> neon/):
  - Input video clips:   neon/clips/clip_01.mp4 .. clip_10.mp4
  - Fallback stills:     neon/storyboard/*.jpg
  - Output trailer MP4:  neon/out/the-long-garden-trailer.mp4

Usage:
  python3 neon/scripts/assemble_trailer.py
  python3 neon/scripts/assemble_trailer.py --check
  python3 neon/scripts/assemble_trailer.py --music path/to/score.mp3 --vo path/to/vo.wav
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

NEON_DIR = Path(__file__).resolve().parent.parent
CLIPS_DIR = NEON_DIR / "clips"
STORYBOARD_DIR = NEON_DIR / "storyboard"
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
    trim_start: float = 0.0
    fade_in: float = 0.0
    fade_out: float = 0.0
    lines: tuple[str, ...] = ()
    subtitle: str = ""
    main_title: bool = False
    label: str = ""


TIMELINE: list[Shot] = [
    # Cold Open
    Shot("clip", 6.0, "clip_01.mp4", "01-mars-grass-opening.jpg", fade_in=1.2, label="Cold Open — Wet Grass on Mars"),
    Shot(
        "card",
        3.2,
        lines=("ONE PLANET HAS TOO MUCH SKY.", "ONE HAS ALMOST NONE."),
        fade_in=0.5,
        fade_out=0.5,
        label="Title Card 1",
    ),
    # Act I — Earth in Turmoil
    Shot("clip", 5.5, "clip_02.mp4", "02-earth-bio-turmoil.jpg", fade_in=0.3, label="Act I — Era I Earth Bio-Underground"),
    Shot(
        "card",
        2.6,
        lines=("GIVE ME A THOUSAND YEARS.",),
        subtitle="I WILL GIVE YOU TWO MORE WORLDS.",
        fade_in=0.4,
        fade_out=0.4,
        label="Title Card 2",
    ),
    # Act II — The Miracles
    Shot("clip", 5.0, "clip_03.mp4", "03-venus-co2-snow.jpg", label="Act II — Snow on Venus"),
    Shot("clip", 5.0, "clip_04.mp4", "04-mercury-ice-river.jpg", label="Act II — Mercury's Ice River"),
    Shot("clip", 6.0, "clip_05.mp4", "05-mars-ring-catcher.jpg", label="Act II — The Ring Catcher & Space Elevator"),
    Shot("clip", 6.0, "clip_06.mp4", "06-mars-filling-waterfalls.jpg", fade_out=0.3, label="Act II — The Filling"),
    Shot(
        "card",
        2.8,
        lines=("HALF OF VENUS'S SKY", "BECOMES MARS'S SEA."),
        fade_in=0.4,
        fade_out=0.4,
        label="Title Card 3",
    ),
    # Smash-cut silence into Act III — The Crack & Climax
    Shot("black", 0.7, label="Silence Beat — Pre-Europa"),
    Shot("clip", 6.5, "clip_07.mp4", "07-europa-alien-seafloor.jpg", fade_in=0.4, label="Act III — The Europa Question"),
    Shot("clip", 4.5, "clip_08.mp4", "08-jupiter-bare-king.jpg", label="Act III — The Bare King"),
    Shot("clip", 6.0, "clip_09.mp4", "09-venus-mercury-eclipse.jpg", label="Act III — Venus Total Eclipse"),
    Shot("clip", 6.5, "clip_10.mp4", "10-titan-shepherd-tides.jpg", fade_out=0.15, label="Act III — Titan Shepherd Tides"),
    # Hard cut to dead silence, then quiet closing reprise & main title
    Shot("black", 1.1, label="Dead Silence Beat"),
    Shot(
        "clip",
        4.5,
        "clip_01.mp4",
        "01-mars-grass-opening.jpg",
        trim_start=2.0,
        fade_in=0.6,
        fade_out=0.8,
        label="Finale Reprise — Did the Grass Survive?",
    ),
    Shot(
        "card",
        5.0,
        lines=("THE LONG GARDEN",),
        subtitle="THREE THOUSAND YEARS.  THREE LIVING WORLDS.  ONE PROMISE.",
        main_title=True,
        fade_in=0.8,
        fade_out=1.2,
        label="Main Title Card",
    ),
]


def pick_font(bold: bool = False) -> str:
    candidate = FONT_BOLD if bold else FONT_LIGHT
    if Path(candidate).exists():
        return candidate
    return FONT_FALLBACK


def escape_drawtext(text: str) -> str:
    return (
        text.replace("\\", "\\\\")
        .replace(":", "\\:")
        .replace("'", "\\'")
        .replace("%", "\\%")
    )


def run_ffmpeg(cmd: list[str]) -> None:
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed:\n{' '.join(cmd)}\n\n{proc.stderr[-1500:]}")


def resolve_clip_path(clip_name: str) -> Path | None:
    """Find exact clip_XX.mp4 or newest matching clip_XX*.mp4 / clip-XX*.mp4 in neon/clips/."""
    exact = CLIPS_DIR / clip_name
    if exact.exists():
        return exact
    stem = Path(clip_name).stem  # e.g. "clip_04"
    alt_stem = stem.replace("_", "-")  # e.g. "clip-04"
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


def build_black_segment(out_path: Path, duration: float) -> None:
    cmd = [
        "ffmpeg",
        "-y",
        "-f",
        "lavfi",
        "-i",
        f"color=c=black:s={WIDTH}x{HEIGHT}:r={FPS}:d={duration:.3f}",
        "-f",
        "lavfi",
        "-i",
        f"anullsrc=r={AUDIO_RATE}:cl=stereo:d={duration:.3f}",
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-crf",
        "18",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-shortest",
        str(out_path),
    ]
    run_ffmpeg(cmd)


def build_card_segment(out_path: Path, shot: Shot, tmp_dir: Path) -> None:
    filters: list[str] = []
    main_font = pick_font(bold=shot.main_title)
    sub_font = pick_font(bold=False)
    main_size = 86 if shot.main_title else 52
    line_spacing = 74

    n = len(shot.lines)
    base_y = (HEIGHT // 2) - ((n - 1) * line_spacing) // 2 - (24 if shot.subtitle else 0)
    for idx, line in enumerate(shot.lines):
        y = base_y + idx * line_spacing
        txt_file = tmp_dir / f"{out_path.stem}_line_{idx}.txt"
        txt_file.write_text(line, encoding="utf-8")
        filters.append(
            f"drawtext=fontfile='{main_font}':textfile='{txt_file}':"
            f"fontcolor=white:fontsize={main_size}:x=(w-text_w)/2:y={y}-text_h/2"
        )
    if shot.subtitle:
        sub_y = base_y + n * line_spacing + 18
        sub_size = 26 if shot.main_title else 34
        sub_file = tmp_dir / f"{out_path.stem}_sub.txt"
        sub_file.write_text(shot.subtitle, encoding="utf-8")
        filters.append(
            f"drawtext=fontfile='{sub_font}':textfile='{sub_file}':"
            f"fontcolor=0xCCCCCC:fontsize={sub_size}:x=(w-text_w)/2:y={sub_y}-text_h/2"
        )

    if shot.fade_in > 0:
        filters.append(f"fade=t=in:st=0:d={shot.fade_in:.3f}")
    if shot.fade_out > 0:
        st = max(0.0, shot.duration - shot.fade_out)
        filters.append(f"fade=t=out:st={st:.3f}:d={shot.fade_out:.3f}")

    cmd = [
        "ffmpeg",
        "-y",
        "-f",
        "lavfi",
        "-i",
        f"color=c=black:s={WIDTH}x{HEIGHT}:r={FPS}:d={shot.duration:.3f}",
        "-f",
        "lavfi",
        "-i",
        f"anullsrc=r={AUDIO_RATE}:cl=stereo:d={shot.duration:.3f}",
        "-vf",
        ",".join(filters),
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-crf",
        "18",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-shortest",
        str(out_path),
    ]
    run_ffmpeg(cmd)


def build_clip_segment(out_path: Path, shot: Shot, tmp_dir: Path) -> str:
    clip_path = resolve_clip_path(shot.clip_name)
    still_path = STORYBOARD_DIR / shot.still_name

    effective_dur = shot.duration
    trim_start = shot.trim_start
    if clip_path is not None:
        clip_dur = probe_duration(clip_path)
        if clip_dur is not None:
            if trim_start >= clip_dur:
                trim_start = 0.0
            effective_dur = min(shot.duration, max(0.5, clip_dur - trim_start))

    vf_parts = [
        f"scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=increase",
        f"crop={WIDTH}:{HEIGHT}",
        f"fps={FPS}",
        "setsar=1",
    ]
    if shot.fade_in > 0:
        vf_parts.append(f"fade=t=in:st=0:d={min(shot.fade_in, effective_dur / 2):.3f}")
    if shot.fade_out > 0:
        fade_out = min(shot.fade_out, effective_dur / 2)
        st = max(0.0, effective_dur - fade_out)
        vf_parts.append(f"fade=t=out:st={st:.3f}:d={fade_out:.3f}")

    if clip_path is not None:
        af_parts = [
            f"aresample={AUDIO_RATE}",
            "aformat=channel_layouts=stereo",
            "afade=t=in:st=0:d=0.08",
            f"afade=t=out:st={max(0.0, effective_dur - 0.12):.3f}:d=0.12",
        ]
        if has_audio_stream(clip_path):
            cmd = [
                "ffmpeg",
                "-y",
                "-ss",
                f"{trim_start:.3f}",
                "-t",
                f"{effective_dur:.3f}",
                "-i",
                str(clip_path),
                "-vf",
                ",".join(vf_parts),
                "-af",
                ",".join(af_parts),
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                "-crf",
                "18",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                str(out_path),
            ]
        else:
            cmd = [
                "ffmpeg",
                "-y",
                "-ss",
                f"{trim_start:.3f}",
                "-t",
                f"{effective_dur:.3f}",
                "-i",
                str(clip_path),
                "-f",
                "lavfi",
                "-i",
                f"anullsrc=r={AUDIO_RATE}:cl=stereo:d={effective_dur:.3f}",
                "-map",
                "0:v:0",
                "-map",
                "1:a:0",
                "-vf",
                ",".join(vf_parts),
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                "-crf",
                "18",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-shortest",
                str(out_path),
            ]
        run_ffmpeg(cmd)
        return f"VIDEO {effective_dur:.1f}s ({clip_path.name})"

    if still_path.exists():
        cmd = [
            "ffmpeg",
            "-y",
            "-loop",
            "1",
            "-t",
            f"{shot.duration:.3f}",
            "-i",
            str(still_path),
            "-f",
            "lavfi",
            "-i",
            f"anullsrc=r={AUDIO_RATE}:cl=stereo:d={shot.duration:.3f}",
            "-vf",
            ",".join(vf_parts),
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-crf",
            "18",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-shortest",
            str(out_path),
        ]
        run_ffmpeg(cmd)
        return f"STILL fallback ({still_path.name})"

    # Neither Veo clip nor still exists yet -> clean slate card so timing still previews cleanly
    placeholder = Shot(
        kind="card",
        duration=shot.duration,
        lines=(f"[ {shot.label.upper()} ]",),
        subtitle=f"Render {shot.clip_name} in Google Flow -> neon/clips/{shot.clip_name}",
        fade_in=0.25,
        fade_out=0.25,
        label=shot.label,
    )
    build_card_segment(out_path, placeholder, tmp_dir)
    return f"PLACEHOLDER (awaiting {shot.clip_name})"


def check_status() -> None:
    print("THE LONG GARDEN — Trailer Asset Status")
    print(f"  Clips folder:      {CLIPS_DIR}")
    print(f"  Storyboard folder: {STORYBOARD_DIR}\n")
    seen: set[str] = set()
    have_video = 0
    total_unique = 0
    for shot in TIMELINE:
        if shot.kind != "clip" or shot.clip_name in seen:
            continue
        seen.add(shot.clip_name)
        total_unique += 1
        c = resolve_clip_path(shot.clip_name)
        s = STORYBOARD_DIR / shot.still_name
        if c is not None:
            have_video += 1
            dur = probe_duration(c)
            dur_str = f"{dur:.1f}s" if dur is not None else "?s"
            state = f"READY ({dur_str} Veo MP4: {c.name})"
        elif s.exists():
            state = f"STILL ready ({s.name}) -> needs {shot.clip_name}"
        else:
            state = f"MISSING still & video -> render {shot.clip_name} via Text-to-Video in Flow"
        print(f"  {shot.clip_name:12s} | {shot.label:38s} | {state}")
    total_dur = sum(s.duration for s in TIMELINE)
    print(f"\n  Veo MP4 clips ready: {have_video}/{total_unique}  |  Target runtime: {total_dur:.1f}s")


def main() -> int:
    parser = argparse.ArgumentParser(description="Assemble THE LONG GARDEN theatrical trailer.")
    parser.add_argument("--check", action="store_true", help="Report which clips/stills are present and exit.")
    parser.add_argument("--music", type=Path, default=None, help="Optional background score audio file.")
    parser.add_argument("--vo", type=Path, default=None, help="Optional voiceover audio track.")
    parser.add_argument(
        "--output",
        type=Path,
        default=OUT_DIR / "the-long-garden-trailer.mp4",
        help="Output MP4 path (default: neon/out/the-long-garden-trailer.mp4).",
    )
    args = parser.parse_args()

    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        print("Error: ffmpeg and ffprobe must be installed.", file=sys.stderr)
        return 1

    CLIPS_DIR.mkdir(parents=True, exist_ok=True)
    if args.check:
        check_status()
        return 0

    args.output.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="long_garden_trailer_") as tmp:
        tmp_dir = Path(tmp)
        concat_lines: list[str] = []
        print("Building trailer segments...")
        for idx, shot in enumerate(TIMELINE, start=1):
            seg_path = tmp_dir / f"seg_{idx:02d}.mp4"
            if shot.kind == "black":
                build_black_segment(seg_path, shot.duration)
                src_desc = "BLACK"
            elif shot.kind == "card":
                build_card_segment(seg_path, shot, tmp_dir)
                src_desc = "TITLE CARD"
            else:
                src_desc = build_clip_segment(seg_path, shot, tmp_dir)
            print(f"  [{idx:02d}/{len(TIMELINE):02d}] {shot.duration:4.1f}s | {shot.label:38s} | {src_desc}")
            concat_lines.append(f"file '{seg_path}'")

        concat_file = tmp_dir / "concat.txt"
        concat_file.write_text("\n".join(concat_lines) + "\n", encoding="utf-8")

        base_video = tmp_dir / "base.mp4"
        run_ffmpeg(
            [
                "ffmpeg",
                "-y",
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                str(concat_file),
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                "-crf",
                "18",
                "-movflags",
                "+faststart",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                str(base_video),
            ]
        )

        # Optional audio mixing (score + voiceover layered over Veo native sound design)
        extra_inputs: list[tuple[Path, float]] = []
        if args.music:
            extra_inputs.append((args.music, 0.35))
        if args.vo:
            extra_inputs.append((args.vo, 1.0))

        if not extra_inputs:
            shutil.copy2(base_video, args.output)
        else:
            cmd = ["ffmpeg", "-y", "-i", str(base_video)]
            filter_parts = ["[0:a]volume=0.85[a0]"]
            mix_labels = ["[a0]"]
            for i, (audio_path, vol) in enumerate(extra_inputs, start=1):
                cmd.extend(["-i", str(audio_path)])
                filter_parts.append(f"[{i}:a]aresample={AUDIO_RATE},volume={vol}[a{i}]")
                mix_labels.append(f"[a{i}]")
            filter_parts.append(
                f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=first:dropout_transition=2[aout]"
            )
            cmd.extend(
                [
                    "-filter_complex",
                    ";".join(filter_parts),
                    "-map",
                    "0:v:0",
                    "-map",
                    "[aout]",
                    "-c:v",
                    "copy",
                    "-c:a",
                    "aac",
                    "-b:a",
                    "256k",
                    "-movflags",
                    "+faststart",
                    str(args.output),
                ]
            )
            run_ffmpeg(cmd)

    print(f"\nDone! Trailer written to: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
