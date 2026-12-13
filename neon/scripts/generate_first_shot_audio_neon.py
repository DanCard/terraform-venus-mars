#!/usr/bin/env python3
"""Generate 3-voice narration & gritty industrial sci-fi score bed for
Episode 1: "FIRST SHOT AT THE TERMINATOR" (Mercury · Era I · Year +25).

Voices (edge-tts):
  - STEWARD: en-US-EmmaMultilingualNeural (+0%, +8Hz)  -- calm orbital AI
  - NADIA:   en-US-AvaMultilingualNeural  (+2%, -2Hz)  -- lead commissioning engineer
  - TEODOR:  en-US-AndrewMultilingualNeural (+4%, -4Hz) -- gritty Forge Compact mechanic

Outputs go to neon/audio/first-shot-mercury/ (resolved relative to this script).

Usage:
  python3 neon/scripts/generate_first_shot_audio_neon.py
  python3 neon/scripts/generate_first_shot_audio_neon.py --only fm_vo_07_quench.mp3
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
AUDIO_DIR = NEON_DIR / "audio" / "first-shot-mercury"

VOICES: dict[str, tuple[str, str, str]] = {
    "STEWARD": ("en-US-EmmaMultilingualNeural",   "+0%", "+8Hz"),
    "NADIA":   ("en-US-AvaMultilingualNeural",    "+2%", "-2Hz"),
    "TEODOR":  ("en-US-AndrewMultilingualNeural", "+4%", "-4Hz"),
}

# Pure-robot solo Steward mission log (Option B — zero monologue over black cards!)
SHOT_DIALOGUE: list[tuple[str, list[tuple[str, str, float]]]] = [
    ("fm_vo_02_landing.mp3", [
        ("STEWARD", "To move Mercury toward Venus, humanity doesn't send astronauts. With no air to brake, a sixteen-hundred-tonne rocket drops a five-hundred-tonne robotic seed factory onto the rim. Zero humans. Pure steel.", 0.0),
    ]),
    ("fm_vo_03_cliff.mp3", [
        ("STEWARD", "Ten point six times Earth's sunlight bakes the crater rim to seven hundred Kelvin — hot enough to melt lead. Three paces into shadow: one hundred Kelvin.", 0.0),
    ]),
    ("fm_vo_04_trench.mp3", [
        ("STEWARD", "You cannot ship a hundred-kilometer mass driver from Earth. Robotic smelters refine Mercury's own iron beneath silver sun-foils, building a twelve-kilometer prototype trench.", 0.0),
    ]),
    ("fm_vo_05_vacuum.mp3", [
        ("STEWARD", "Mercury fights every machine. In hard vacuum, bare titanium gears cold-weld solid on contact — while static-charged iron dust triggers hundred-kilovolt arcs across the capacitors.", 0.0),
    ]),
    ("fm_vo_06_sunrise.mp3", [
        ("STEWARD", "And overhead, Mercury's sunrise terminator creeps down the canyon at zero point two six meters per second — a wall of seven-hundred-Kelvin fire strolling toward the unburied muzzle.", 0.0),
    ]),
    ("fm_vo_07_buckle.mp3", [
        ("STEWARD", "Abort triggered. A torn sun-foil in Sector Seven lets raw sunlight hit ten meters of rail. Just fifteen Kelvin of heating bows the steel eighty-two millimeters — sixteen times wider than the five-millimeter sabot gap.", 0.0),
    ]),
    ("fm_vo_08_quench.mp3", [
        ("STEWARD", "Spider-riggers clamp a silver patch across the tear from the shadow side — while an autonomous cryo-tanker dumps fifty-six tonnes of liquid nitrogen to pull the steel back into line.", 0.0),
    ]),
    ("fm_vo_09_bunker.mp3", [
        ("STEWARD", "Sector Seven alignment: zero point three millimeters. Capacitors charged to fifty-eight point eight gigajoules. Autonomous firing sequence engaged.", 0.0),
    ]),
    ("fm_vo_10_barrel.mp3", [
        ("STEWARD", "Four hundred and twenty-five gees down twelve kilometers in two point four seconds. Peak power: forty-nine gigawatts. Ten microseconds per coil stage.", 0.0),
    ]),
    ("fm_vo_11_muzzle.mp3", [
        ("STEWARD", "Muzzle velocity: ten point zero four kilometers per second — more than double Mercury's escape speed. Track integrity: ninety-nine point eight percent.", 0.0),
    ]),
    ("fm_vo_12_forge.mp3", [
        ("STEWARD", "From one twelve-kilometer robotic trench grew hundred-kilometer canyons — firing Mercury's own iron rock toward Mars for a thousand years.", 0.0),
    ]),
    ("fm_vo_13_end.mp3", [
        ("STEWARD", "Signal sent to Earth. The Forge is open.", 0.0),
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
    with tempfile.TemporaryDirectory(prefix="fm_tts_") as tmp:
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
            summary = " / ".join(f"{spk}: {txt[:36]}..." for spk, txt, _ in segments)
            print(f"  {filename:24s} | {dur:5.2f}s | {summary}")


def generate_score_bed(out_wav: Path, duration_s: float = 175.0, sr: int = 48000) -> None:
    """Synthesize a gritty, tense industrial sci-fi thriller pulse bed (C minor -> G)."""
    n = int(duration_s * sr)
    t = np.linspace(0.0, duration_s, n, endpoint=False, dtype=np.float64)

    # Tense C-minor thriller progression (Cm -> Ab -> Eb -> Gsus4)
    chords = [
        (65.41, 98.00, 130.81, 155.56, 196.00),  # Cm
        (51.91, 77.78, 103.83, 155.56, 207.65),  # Ab
        (77.78, 116.54, 155.56, 196.00, 233.08), # Eb
        (49.00, 98.00, 130.81, 146.83, 196.00),  # Gsus4
    ]
    seg = 14.0
    left = np.zeros(n, dtype=np.float64)
    right = np.zeros(n, dtype=np.float64)

    # Deep industrial ticking sub-pulse (84 BPM)
    pulse = 0.65 + 0.35 * np.maximum(0.0, np.sin(2.0 * math.pi * (84.0 / 60.0) * t)) ** 6
    sub = (0.34 * np.sin(2.0 * math.pi * 32.70 * t) + 0.20 * np.sin(2.0 * math.pi * 65.41 * t)) * pulse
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
        weights = (0.24, 0.18, 0.14, 0.10, 0.06)
        for fi, (freq, amp) in enumerate(zip(chord, weights)):
            detune = 1.0 + (0.0020 if fi % 2 == 0 else -0.0020)
            phase = fi * 0.8
            pad_l += amp * np.sin(2.0 * math.pi * freq * t + phase)
            pad_r += amp * np.sin(2.0 * math.pi * (freq * detune) * t + phase + 0.3)
        left += pad_l * w
        right += pad_r * w

    fade_in = np.clip(t / 1.8, 0.0, 1.0)
    fade_out = np.clip((duration_s - t) / 3.0, 0.0, 1.0)
    left *= fade_in * fade_out
    right *= fade_in * fade_out

    peak = max(float(np.max(np.abs(left))), float(np.max(np.abs(right))), 1e-9)
    scale = 0.21 / peak
    stereo = np.stack([left * scale, right * scale], axis=-1)
    pcm = np.clip(stereo * 32767.0, -32768, 32767).astype(np.int16)

    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())
    print(f"  Generated thriller score bed ({duration_s:.0f}s) -> {out_wav}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate 3-voice narration for 'First Shot at the Terminator'.")
    parser.add_argument("--only", nargs="*", help="Only regenerate specific mp3 filename(s).")
    args = parser.parse_args()
    only = set(args.only) if args.only else None
    print("Synthesizing 3-voice narration for 'First Shot at the Terminator' (Mercury)...")
    asyncio.run(synth_all(only=only))
    if not only:
        generate_score_bed(AUDIO_DIR / "fm_score_bed.wav")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
