#!/usr/bin/env python3
"""Generate multi-voice narration & ambient score bed for the bonus episode
"GRAVITY IS FREE" (What If We Built a Too-Hot Mars?).

Voices (edge-tts):
  - STEWARD:    en-US-EmmaMultilingualNeural (+0%, +8Hz)  -- calm deadpan AI
  - VANCE:      en-US-AndrewMultilingualNeural (+6%, -3Hz) -- brash senator
  - VANCE_SOFT: en-US-AndrewMultilingualNeural (-6%, -4Hz) -- humbled senator
  - QUENCH:     en-US-BrianMultilingualNeural (+12%, +4Hz) -- manic billionaire

Outputs go to neon/audio/hot-mars/ (resolved relative to this script).

Usage:
  python3 neon/scripts/generate_hot_mars_audio_neon.py
"""
from __future__ import annotations

import argparse
import asyncio
import math
import subprocess
import tempfile
import wave
from pathlib import Path

import edge_tts
import numpy as np

NEON_DIR = Path(__file__).resolve().parent.parent
AUDIO_DIR = NEON_DIR / "audio" / "hot-mars"

VOICES: dict[str, tuple[str, str, str]] = {
    "STEWARD":    ("en-US-EmmaMultilingualNeural",   "+0%",  "+8Hz"),
    "VANCE":      ("en-US-AndrewMultilingualNeural", "+6%",  "-3Hz"),
    "VANCE_SOFT": ("en-US-AndrewMultilingualNeural", "-6%",  "-4Hz"),
    "QUENCH":     ("en-US-BrianMultilingualNeural",  "+12%", "+4Hz"),
}

# Each shot maps to a list of (speaker, text, pause_after_s)
SHOT_DIALOGUE: list[tuple[str, list[tuple[str, str, float]]]] = [
    ("hm_vo_01_open.mp3", [
        ("STEWARD", "In our story, an orbital Ring catches every moon rock gently before lowering it to Mars. One question: what if we didn't?", 0.0),
    ]),
    ("hm_vo_02_vance.mp3", [
        ("VANCE", "Mars is empty! Why build a catcher ring thirty-one times the planet's size? Gravity is free. Just drop the rocks!", 0.45),
        ("STEWARD", "Logged. Running simulation.", 0.0),
    ]),
    ("hm_vo_03_approach.mp3", [
        ("STEWARD", "Problem one. Mercury's iron rock arrives head-on at forty-five kilometers a second — sixty-two times Mars's escape energy.", 0.0),
    ]),
    ("hm_vo_04_erosion.mp3", [
        ("STEWARD", "Instead of growing Mars, shockwaves blast molten crust straight back into space — shrinking the planet and flinging debris toward Earth.", 0.0),
    ]),
    ("hm_vo_05_star.mp3", [
        ("STEWARD", "Problem two. Ten billion tonnes a second dumps three point five sextillion watts into the ground. Mars hits four thousand three hundred and fifty-eight Kelvin — hotter than boiling rock.", 0.0),
    ]),
    ("hm_vo_06_earth_night.mp3", [
        ("STEWARD", "From Earth, Mars shines ninety times brighter than the Full Moon. Midnight turns orange. Owls file complaints.", 0.35),
        ("VANCE", "Hey — free street lighting!", 0.0),
    ]),
    ("hm_vo_07_magma.mp3", [
        ("STEWARD", "Problem three. Even after bare lava freezes, growing a calm crust thick enough to seal the magma takes up to six thousand years.", 0.0),
    ]),
    ("hm_vo_08_quench.mp3", [
        ("QUENCH", "Six thousand years?! Too slow! Watch this, chat — speedrunning terraforming!", 0.30),
        ("STEWARD", "Please do not press the red button.", 0.0),
    ]),
    ("hm_vo_09_steam.mp3", [
        ("STEWARD", "Water flashes into a runaway steam blanket that traps the planet's heat — stretching cool-down to one point four million years.", 0.0),
    ]),
    ("hm_vo_10_approved.mp3", [
        ("VANCE_SOFT", "Approved. Build the Ring. Make the radiators big.", 0.0),
    ]),
    ("hm_vo_11_ring.mp3", [
        ("STEWARD", "And that is why the Ring catches every stone in orbit — keeping Mars cool, whole, and ready for oceans by Year fifteen hundred.", 0.0),
    ]),
    ("hm_vo_12_punch.mp3", [
        ("STEWARD", "In orbital mechanics — as in politics — gravity is rarely free.", 0.0),
    ]),
]


def probe_duration(path: Path) -> float:
    proc = subprocess.run(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True,
    )
    return float(proc.stdout.strip())


async def synth_part(text: str, speaker: str, out_path: Path) -> None:
    voice, rate, pitch = VOICES[speaker]
    last_err: Exception | None = None
    for attempt in range(1, 5):
        try:
            comm = edge_tts.Communicate(text=text, voice=voice, rate=rate, pitch=pitch)
            await comm.save(str(out_path))
            return
        except Exception as exc:
            last_err = exc
            print(f"  [retry {attempt}/4] {out_path.name}: {type(exc).__name__}")
            await asyncio.sleep(1.5 * attempt)
    if last_err:
        raise last_err


def concat_with_pauses(parts: list[tuple[Path, float]], out_mp3: Path) -> None:
    """Concatenate one or more audio parts with exact silence pauses via ffmpeg."""
    if len(parts) == 1 and parts[0][1] <= 0.0:
        subprocess.run(
            ["ffmpeg", "-y", "-i", str(parts[0][0]), "-c:a", "libmp3lame", "-b:a", "192k", str(out_mp3)],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True,
        )
        return

    cmd = ["ffmpeg", "-y"]
    filter_nodes: list[str] = []
    idx = 0
    for p, pause_s in parts:
        cmd.extend(["-i", str(p)])
        filter_nodes.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo[a{idx}]")
        idx += 1
        if pause_s > 0.0:
            cmd.extend(["-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo:d={pause_s:.3f}"])
            filter_nodes.append(f"[{idx}:a]aformat=channel_layouts=stereo[a{idx}]")
            idx += 1

    concat_inputs = "".join(f"[a{i}]" for i in range(idx))
    filter_nodes.append(f"{concat_inputs}concat=n={idx}:v=0:a=1[out]")
    cmd.extend([
        "-filter_complex", ";".join(filter_nodes),
        "-map", "[out]",
        "-c:a", "libmp3lame", "-b:a", "192k",
        str(out_mp3),
    ])
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)


async def synth_all(only: set[str] | None = None) -> None:
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="hm_tts_") as tmp:
        tmp_dir = Path(tmp)
        for filename, segments in SHOT_DIALOGUE:
            if only and filename not in only:
                continue
            part_files: list[tuple[Path, float]] = []
            for idx, (speaker, text, pause_s) in enumerate(segments):
                part_mp3 = tmp_dir / f"{Path(filename).stem}_p{idx}.mp3"
                await synth_part(text, speaker, part_mp3)
                part_files.append((part_mp3, pause_s))
                await asyncio.sleep(0.25)
            out_path = AUDIO_DIR / filename
            concat_with_pauses(part_files, out_path)
            dur = probe_duration(out_path)
            summary = " / ".join(f"{spk}: {txt[:38]}..." for spk, txt, _ in segments)
            print(f"  {filename:24s} | {dur:5.2f}s | {summary}")


def generate_score_bed(out_wav: Path, duration_s: float = 130.0, sr: int = 48000) -> None:
    """Synthesize a crisp, rhythmic sci-fi documentary/comedy synth-pad score bed."""
    n = int(duration_s * sr)
    t = np.linspace(0.0, duration_s, n, endpoint=False, dtype=np.float64)

    # Playful-but-epic D minor -> F -> Bb -> A progression with subtle rhythmic pulse
    chords = [
        (73.42, 110.00, 174.61, 220.00, 293.66),  # Dm
        (87.31, 130.81, 174.61, 220.00, 261.63),  # F
        (58.27, 87.31, 146.83, 174.61, 233.08),   # Bb
        (55.00, 110.00, 164.81, 220.00, 277.18),  # A
    ]
    seg = 12.0
    left = np.zeros(n, dtype=np.float64)
    right = np.zeros(n, dtype=np.float64)

    # Gentle 100 BPM subtle documentary marimba-like pulse in the bass
    pulse = 0.72 + 0.28 * np.maximum(0.0, np.sin(2.0 * math.pi * (100.0 / 60.0) * t)) ** 4
    sub = (0.30 * np.sin(2.0 * math.pi * 36.71 * t) + 0.18 * np.sin(2.0 * math.pi * 73.42 * t)) * pulse
    left += sub
    right += sub

    for idx in range(int(math.ceil(duration_s / seg)) + 1):
        chord = chords[idx % len(chords)]
        center = idx * seg + seg * 0.5
        dist = np.abs(t - center)
        w = np.where(dist < seg, 0.5 * (1.0 + np.cos(math.pi * dist / seg)), 0.0)
        if not np.any(w > 1e-4):
            continue
        pad_l = np.zeros(n, dtype=np.float64)
        pad_r = np.zeros(n, dtype=np.float64)
        weights = (0.22, 0.18, 0.14, 0.10, 0.06)
        for fi, (freq, amp) in enumerate(zip(chord, weights)):
            detune = 1.0 + (0.0016 if fi % 2 == 0 else -0.0016)
            phase = fi * 0.9
            pad_l += amp * np.sin(2.0 * math.pi * freq * t + phase)
            pad_r += amp * np.sin(2.0 * math.pi * (freq * detune) * t + phase + 0.25)
        left += pad_l * w
        right += pad_r * w

    fade_in = np.clip(t / 1.5, 0.0, 1.0)
    fade_out = np.clip((duration_s - t) / 3.0, 0.0, 1.0)
    left *= fade_in * fade_out
    right *= fade_in * fade_out

    peak = max(float(np.max(np.abs(left))), float(np.max(np.abs(right))), 1e-9)
    scale = 0.20 / peak
    stereo = np.stack([left * scale, right * scale], axis=-1)
    pcm = np.clip(stereo * 32767.0, -32768, 32767).astype(np.int16)

    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())
    print(f"  Generated score bed ({duration_s:.0f}s) -> {out_wav}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Synthesize 3-voice narration for 'Gravity Is Free'.")
    parser.add_argument("--only", nargs="*", help="Only regenerate specific mp3 filename(s) (skip score bed).")
    args = parser.parse_args()
    only = set(args.only) if args.only else None
    print("Synthesizing 3-voice narration for 'Gravity Is Free' (Hot Mars)...")
    asyncio.run(synth_all(only=only))
    if not only:
        generate_score_bed(AUDIO_DIR / "hm_score_bed.wav")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
