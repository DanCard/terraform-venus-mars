#!/usr/bin/env python3
"""Generate per-shot neural narrator voiceover (The Steward) and a subtle ambient score bed.

Paths are resolved relative to this script's location (neon/scripts/ -> neon/audio/).
Requires `edge-tts` (pip install edge-tts) and `numpy`.

Usage:
  python3 neon/scripts/generate_narration.py
  python3 neon/scripts/generate_narration.py --voice en-US-ChristopherNeural
"""

from __future__ import annotations

import argparse
import asyncio
import math
import subprocess
import wave
from pathlib import Path

import edge_tts
import numpy as np

NEON_DIR = Path(__file__).resolve().parent.parent
AUDIO_DIR = NEON_DIR / "audio"

DEFAULT_VOICE = "en-US-AndrewMultilingualNeural"
DEFAULT_RATE = "+0%"
DEFAULT_PITCH = "-2Hz"

# Strictly chronological Option A narration — crisp, plain-English lines (3.5-6.5s each)
LINES: list[tuple[str, str]] = [
    (
        "vo_00_intro.mp3",
        "Can we terraform Mars and Venus to be like Earth, over thousands of years?",
    ),
    (
        "vo_01_solar.mp3",
        "Between a scorching Venus and a frozen Mars sits Earth. A superintelligence called the Steward is given one mission: rebuild the dead worlds.",
    ),
    (
        "vo_02_earth.mp3",
        "It begins on Earth, launching machines into space.",
    ),
    (
        "vo_04_ring.mp3",
        "To make Mars heavier, rock from Jupiter's moons is caught by an orbital Ring and lowered down space elevators.",
    ),
    (
        "vo_05_jupiter.mp3",
        "One by one, Jupiter's moons vanish, until the giant stands bare in the dark.",
    ),
    (
        "vo_06_filling.mp3",
        "Then half of Venus's CO2 gets combined with hydrogen from Jupiter to form water — pouring from orbit to fill Mars's first iron-red ocean.",
    ),
    (
        "vo_07_grass.mp3",
        "Fifteen centuries later, the Ring comes down. And green grass grows on Mars.",
    ),
    (
        "vo_08_tease.mp3",
        "And Mars was only the first world.",
    ),
    (
        "vo_08b_snow.mp3",
        "On Venus, a shade of mirrors cools the planet until its carbon dioxide freezes, and falls as snow.",
    ),
    (
        "vo_09_mercury.mp3",
        "Giant mass drivers on Mercury fire pieces of its own rock toward Mars, pushing Mercury outward to become Venus's new moon.",
    ),
    (
        "vo_10_venus.mp3",
        "Casting total eclipses over brand-new seas.",
    ),
    (
        "vo_10b_shepherd.mp3",
        "And every eight years, Titan swings past to pull Venus gently outward, raising towering tides.",
    ),
    (
        "vo_11_title.mp3",
        "The Long Garden.",
    ),
]


def probe_duration(path: Path) -> float:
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
        check=True,
    )
    return float(proc.stdout.strip())


async def synth_all(voice: str, rate: str, pitch: str, only: set[str] | None = None) -> None:
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    for filename, text in LINES:
        if only and filename not in only:
            continue
        out_path = AUDIO_DIR / filename
        last_err: Exception | None = None
        for attempt in range(1, 5):
            try:
                comm = edge_tts.Communicate(text=text, voice=voice, rate=rate, pitch=pitch)
                await comm.save(str(out_path))
                last_err = None
                break
            except Exception as exc:
                last_err = exc
                print(f"  [retry {attempt}/4] {filename}: {type(exc).__name__}")
                await asyncio.sleep(1.5 * attempt)
        if last_err is not None:
            raise last_err
        dur = probe_duration(out_path)
        print(f"  {filename:18s} | {dur:4.2f}s | {text}")
        await asyncio.sleep(0.4)


def generate_ambient_score(out_wav: Path, duration_s: float = 110.0, sr: int = 48000) -> None:
    """Synthesize a warm, slow-breathing cinematic D-minor orchestral-pad drone bed."""
    n = int(duration_s * sr)
    t = np.linspace(0.0, duration_s, n, endpoint=False, dtype=np.float64)

    # Slow cinematic chord progression in D minor (D2-A2-F3-A3 -> Bb1-F2-D3-A3 -> C2-G2-E3-G3 -> A1-E2-C#3-A3)
    # Softly crossfaded every 14 seconds for gentle emotional movement without distracting from VO
    chords = [
        (73.42, 110.00, 174.61, 220.00, 293.66),  # Dm
        (58.27, 87.31, 146.83, 220.00, 261.63),   # Bbmaj7
        (65.41, 98.00, 164.81, 196.00, 293.66),   # Csus2/C
        (55.00, 110.00, 146.83, 220.00, 329.63),  # Asus4 -> Dm resolve
    ]
    seg = 14.0
    left = np.zeros(n, dtype=np.float64)
    right = np.zeros(n, dtype=np.float64)

    # Continuous deep sub-bass anchor (D1 = 36.71 Hz + D2 = 73.42 Hz)
    sub_env = 0.75 + 0.25 * np.sin(2.0 * math.pi * t / 18.0)
    sub = (0.34 * np.sin(2.0 * math.pi * 36.71 * t) + 0.22 * np.sin(2.0 * math.pi * 73.42 * t)) * sub_env
    left += sub
    right += sub

    # Smooth crossfaded warm string/pad harmonics with subtle stereo detune
    for idx in range(int(math.ceil(duration_s / seg)) + 1):
        chord = chords[idx % len(chords)]
        center = idx * seg + seg * 0.5
        # Raised-cosine window overlapping smoothly across neighbors
        dist = np.abs(t - center)
        w = np.where(dist < seg, 0.5 * (1.0 + np.cos(math.pi * dist / seg)), 0.0)
        if not np.any(w > 1e-4):
            continue
        pad_l = np.zeros(n, dtype=np.float64)
        pad_r = np.zeros(n, dtype=np.float64)
        weights = (0.24, 0.20, 0.14, 0.10, 0.06)
        for fi, (freq, amp) in enumerate(zip(chord, weights)):
            detune = 1.0 + (0.0018 if fi % 2 == 0 else -0.0018)
            phase = fi * 1.1
            pad_l += amp * np.sin(2.0 * math.pi * freq * t + phase)
            pad_r += amp * np.sin(2.0 * math.pi * (freq * detune) * t + phase + 0.3)
            # Soft warm 2nd harmonic
            pad_l += (amp * 0.22) * np.sin(2.0 * math.pi * (freq * 2.0) * t + phase)
            pad_r += (amp * 0.22) * np.sin(2.0 * math.pi * (freq * 2.0 * detune) * t + phase)
        breath = 0.85 + 0.15 * np.sin(2.0 * math.pi * t / 9.5 + idx)
        left += pad_l * w * breath
        right += pad_r * w * breath

    # Gentle fade in and normalize cleanly to -14 dBFS peak
    fade_in = np.clip(t / 2.5, 0.0, 1.0)
    fade_out = np.clip((duration_s - t) / 3.0, 0.0, 1.0)
    left *= fade_in * fade_out
    right *= fade_in * fade_out

    peak = max(float(np.max(np.abs(left))), float(np.max(np.abs(right))), 1e-9)
    scale = 0.22 / peak
    stereo = np.stack([left * scale, right * scale], axis=-1)
    pcm = np.clip(stereo * 32767.0, -32768, 32767).astype(np.int16)

    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())
    print(f"  Generated ambient score bed ({duration_s:.0f}s) -> {out_wav}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate per-shot Steward narration & ambient score bed.")
    parser.add_argument("--voice", default=DEFAULT_VOICE)
    parser.add_argument("--rate", default=DEFAULT_RATE)
    parser.add_argument("--pitch", default=DEFAULT_PITCH)
    parser.add_argument("--only", nargs="*", help="Only regenerate these filenames (skip score bed).")
    args = parser.parse_args()

    only = set(args.only) if args.only else None
    print(f"Synthesizing narration with {args.voice} (rate={args.rate}, pitch={args.pitch})...")
    asyncio.run(synth_all(args.voice, args.rate, args.pitch, only=only))
    if not only:
        generate_ambient_score(AUDIO_DIR / "score_bed.wav")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
