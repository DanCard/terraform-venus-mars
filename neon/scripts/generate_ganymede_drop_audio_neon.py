#!/usr/bin/env python3
"""Generate solo Steward narration & deep Jovian hard-sci-fi score bed for
"THE GANYMEDE DROP" (Self-Propelled Mass-Accelerator Crash Plan).

Voice (edge-tts):
  - STEWARD: en-US-EmmaMultilingualNeural (+0%, +8Hz) -- calm, clinical orbital AI

Outputs go to neon/audio/ganymede-drop/ (resolved relative to this script).

Usage:
  python3 neon/scripts/generate_ganymede_drop_audio_neon.py
  python3 neon/scripts/generate_ganymede_drop_audio_neon.py --only gd_vo_06_slingshot.mp3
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
AUDIO_DIR = NEON_DIR / "audio" / "ganymede-drop"

VOICES: dict[str, tuple[str, str, str]] = {
    "STEWARD": ("en-US-EmmaMultilingualNeural", "+0%", "+8Hz"),
}

SHOT_DIALOGUE: list[tuple[str, list[tuple[str, str, float]]]] = [
    ("gd_vo_01_landing.mp3", [
        ("STEWARD", "To drop Jupiter's largest moon onto Mars, the first ships descend onto Ganymede's grooved ice plains — carrying autonomous smelters, reactors, and a six-hundred-year plan.", 0.0),
    ]),
    ("gd_vo_02_foundry.mp3", [
        ("STEWARD", "Sunlight out here is twenty-seven times weaker than on Earth. No matter. Ganymede's own ice holds two quintillion kilograms of deuterium — enough fusion power to fly the entire moon.", 0.0),
    ]),
    ("gd_vo_03_peel.mp3", [
        ("STEWARD", "First rule: never drop this ice onto molten Mars — it would drown the planet and lock it in steam for millions of years. Orbital catapults peel away the eight-hundred-kilometer ice shell, exposing bare rock and iron beneath.", 0.0),
    ]),
    ("gd_vo_03a_rings.mp3", [
        ("STEWARD", "Nothing is wasted. Less than half a percent of that ice is shaped into a self-propelled, seven-hundred-fifty-kilometer Ocean Moon that flies itself into high Mars orbit on its own fusion drive — waiting patiently until Mars cools. The remaining ninety-nine percent — fifty times Earth's oceans — becomes Jupiter's outer ice reserve and gleaming rings, ready to ship anywhere for almost zero fuel.", 0.0),
    ]),
    ("gd_vo_03b_swarm.mp3", [
        ("STEWARD", "Ten thousand autonomous machines pour into the exposed bedrock — excavators carving a sixty-kilometer trench while spider-welders bolt down superconducting coils around the clock.", 0.0),
    ]),
    ("gd_vo_04_track.mp3", [
        ("STEWARD", "Anchored directly into that dark silicate bedrock, robotic crews lay sixty kilometers of superconducting mass-accelerator track — powered by four hundred exawatts of fusion fire.", 0.0),
    ]),
    ("gd_vo_05a_barrel.mp3", [
        ("STEWARD", "Every seven days, as Ganymede sweeps past Jupiter's leading edge, one-megaton silicate billets ride a wave of superconducting fire down sixty kilometers of coilgun barrel.", 0.0),
    ]),
    ("gd_vo_05b_muzzle.mp3", [
        ("STEWARD", "Muzzle breakout: twenty-seven kilometers per second — punching horizontally off the equatorial rim into open space.", 0.0),
    ]),
    ("gd_vo_05c_stream.mp3", [
        ("STEWARD", "Two point three billion tonnes every second. Equal and opposite recoil steadily pries Ganymede out of Jupiter's grip.", 0.0),
    ]),
    ("gd_vo_06_slingshot.mp3", [
        ("STEWARD", "And here is the orbital trick. Each slug fired backward whips clockwise around Jupiter — where the giant's gravity bends it one hundred forty degrees, slingshotting the propellant straight inward toward Mars.", 0.0),
    ]),
    ("gd_vo_07_rain.mp3", [
        ("STEWARD", "Half of Ganymede's rock arrives first — thirty-six billion trillion kilograms landing cleanly at eight kilometers per second. No catcher ring needed. Mars glows at seventeen hundred Kelvin, dry and waiting.", 0.0),
    ]),
    ("gd_vo_08_roche.mp3", [
        ("STEWARD", "Five centuries later, Ganymede breaks free of Jupiter and falls for three years. Now a Pluto-sized iron-rich core, it crosses Mars's Roche limit — aimed two degrees off-center to keep a twenty-four-hour day.", 0.0),
    ]),
    ("gd_vo_09_impact.mp3", [
        ("STEWARD", "At seven point four kilometers per second, ninety-six percent of the moon sticks. Twelve sextillion kilograms of metallic iron plunge straight into Mars's heart — waking a dead planet's magnetic shield.", 0.0),
    ]),
    ("gd_vo_10_newmars.mp3", [
        ("STEWARD", "Because Mars stayed dry, bare magma froze in three centuries. Once the crust sealed, a tiny fraction of Ganymede's saved ice came down as rain. One moon, delivered twice — reborn as a living world.", 0.0),
    ]),
    ("gd_vo_11_end.mp3", [
        ("STEWARD", "One moon. Two deliveries. A world remade.", 0.0),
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
    with tempfile.TemporaryDirectory(prefix="gd_tts_") as tmp:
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
            summary = " / ".join(f"{spk}: {txt[:40]}..." for spk, txt, _ in segments)
            print(f"  {filename:24s} | {dur:5.2f}s | {summary}")


def generate_score_bed(out_wav: Path, duration_s: float = 225.0, sr: int = 48000) -> None:
    """Synthesize a majestic, resonant D-minor -> Bb -> F -> C Jovian hard-sci-fi score bed."""
    n = int(duration_s * sr)
    t = np.linspace(0.0, duration_s, n, endpoint=False, dtype=np.float64)

    chords = [
        (73.42, 110.00, 146.83, 174.61, 220.00),  # Dm
        (58.27,  87.31, 116.54, 174.61, 233.08),  # Bb
        (87.31, 130.81, 174.61, 220.00, 261.63),  # F
        (65.41,  98.00, 130.81, 196.00, 261.63),  # C
    ]
    seg = 15.0
    left = np.zeros(n, dtype=np.float64)
    right = np.zeros(n, dtype=np.float64)

    # Slow, colossal orbital sub-pulse (72 BPM — weighty planetary momentum)
    pulse = 0.68 + 0.32 * np.maximum(0.0, np.sin(2.0 * math.pi * (72.0 / 60.0) * t)) ** 5
    sub = (0.35 * np.sin(2.0 * math.pi * 36.71 * t) + 0.22 * np.sin(2.0 * math.pi * 73.42 * t)) * pulse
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
        weights = (0.25, 0.19, 0.14, 0.10, 0.06)
        for fi, (freq, amp) in enumerate(zip(chord, weights)):
            detune = 1.0 + (0.0022 if fi % 2 == 0 else -0.0022)
            phase = fi * 0.9
            pad_l += amp * np.sin(2.0 * math.pi * freq * t + phase)
            pad_r += amp * np.sin(2.0 * math.pi * (freq * detune) * t + phase + 0.35)
        left += pad_l * w
        right += pad_r * w

    fade_in = np.clip(t / 2.0, 0.0, 1.0)
    fade_out = np.clip((duration_s - t) / 3.5, 0.0, 1.0)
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
    print(f"  Generated Jovian score bed ({duration_s:.0f}s) -> {out_wav}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Steward narration for 'The Ganymede Drop'.")
    parser.add_argument("--only", nargs="*", help="Only regenerate specific mp3 filename(s).")
    args = parser.parse_args()
    only = set(args.only) if args.only else None
    print("Synthesizing Steward narration for 'The Ganymede Drop'...")
    asyncio.run(synth_all(only=only))
    if not only:
        generate_score_bed(AUDIO_DIR / "gd_score_bed.wav")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
