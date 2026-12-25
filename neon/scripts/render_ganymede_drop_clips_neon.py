#!/usr/bin/env python3
"""Render animated MiniMax-H3 image-to-video clips for "THE GANYMEDE DROP"
via the local Strix Halo ComfyUI server (http://127.0.0.1:8188).

After each clip finishes:
  1. Copies the output MP4 into neon/clips/ganymede-drop/<shot>_h3.mp4
     (archiving any previous version to neon/clips/ganymede-drop/archive/).
  2. Re-runs neon/scripts/assemble_ganymede_drop_neon.py so the latest render in
     neon/out/ immediately includes every newly animated shot.

Usage:
  python3 neon/scripts/render_ganymede_drop_clips_neon.py --all
  python3 neon/scripts/render_ganymede_drop_clips_neon.py --shots gd_01 gd_05 gd_08 gd_09
"""
from __future__ import annotations

import argparse
from datetime import datetime
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

NEON_DIR = Path(__file__).resolve().parent.parent
STILLS_DIR = NEON_DIR / "storyboard" / "ganymede-drop"
OUT_CLIPS_DIR = NEON_DIR / "clips" / "ganymede-drop"
PROBE_SCRIPT = Path("/home/dcar/projects/misc/h3-minimax/probe_comfy.py")
COMFY_OUT_DIR = Path("/home/dcar/projects/misc/h3-minimax/ComfyUI/output/ganymede-drop")
ASSEMBLER = NEON_DIR / "scripts" / "assemble_ganymede_drop_neon.py"
HOST = "http://127.0.0.1:8188"

PROMPTS: dict[str, tuple[int, str]] = {
    "gd_01": (
        701,
        "Slow, majestic 70mm IMAX low-angle tracking shot across Ganymede's fractured blue-white grooved ice plains. "
        "Three massive dark-steel industrial fusion cargo landers descend steadily on shimmering pale blue-white retro-thruster plumes, "
        "blasting glittering crystal frost clouds radially outward in vacuum beneath colossal banded Jupiter hanging immobile in pitch-black space. "
        "Photorealistic hard sci-fi cinema, no text.",
    ),
    "gd_02": (
        702,
        "Smooth 70mm IMAX crane glide across the sprawling autonomous Deuterium Foundry on Ganymede's icy surface under massive banded Jupiter. "
        "Heavy tracked robotic ice-harvesters crawl steadily along icy trenches while gantry cranes lower silver pipes and tall fusion reactor domes "
        "pulse with cool cyan plasma light and crisp white vapor plumes. Photorealistic hard sci-fi cinema, no text.",
    ),
    "gd_03": (
        703,
        "Sweeping 70mm IMAX orbital pull-back around Ganymede mid-peel against colossal banded Jupiter. "
        "Luminous blue-white ribbons and glittering streams of launched water-ice crystals rise continuously from the sunlit ice cap and curl gracefully "
        "into sparkling orbital rings around Jupiter, gradually exposing dark charcoal silicate bedrock across Ganymede's equator. "
        "Photorealistic hard sci-fi VFX, no text.",
    ),
    "gd_03a": (
        712,
        "Majestic 70mm IMAX orbital glide past colossal banded Jupiter newly encircled by sweeping, radiant Saturn-class blue-white water-ice rings "
        "made from Ganymede's stripped oceans. Billions of sunlit ice crystals sparkle along wide concentric translucent ring bands while tiny silver "
        "fusion depot stations drift slowly along the sunlit outer ring edge in pitch-black starry space. Photorealistic hard sci-fi VFX, no text.",
    ),
    "gd_03b": (
        713,
        "Dynamic sweeping 70mm IMAX crane shot gliding over a massive bustling swarm of hundreds of autonomous industrial construction robots building "
        "a sixty-kilometer electromagnetic mass-accelerator trench across Ganymede's dark volcanic bedrock beneath colossal banded Jupiter. "
        "Heavy tracked laser-excavators chew through dark rock kicking up crisp vacuum dust, towering straddle gantry cranes lower huge copper-wound "
        "superconducting coil rings onto the twin rails, and dozens of six-legged spider-welders shower brilliant blue-white welding sparks across the "
        "floodlit canyon floor. Zero humans, photorealistic hard sci-fi cinema, no text.",
    ),
    "gd_04": (
        704,
        "Slow cinematic 70mm IMAX dolly forward along the twin sixty-kilometer superconducting mass-accelerator rails bolted into Ganymede's dark "
        "exposed volcanic basalt canyon. Blazing orange 1,500-Kelvin fusion radiator panels shimmer softly on both sides while autonomous spider-crawler "
        "robots weld capacitor conduits beneath massive banded Jupiter in starry space. Photorealistic hard sci-fi cinema, no text.",
    ),
    "gd_05a": (
        715,
        "High-speed 70mm IMAX camera racing straight forward down the interior of a colossal dark sixty-kilometer circular copper-wound superconducting "
        "coilgun tunnel. Electric-cyan magnetic induction rings flash sequentially forward at blistering speed around a sleek glowing cylindrical "
        "armored silicate-and-iron sabot billet rocketing down the center rails with sharp blue-white electromagnetic sparks. "
        "Photorealistic hard sci-fi VFX, no text.",
    ),
    "gd_05b": (
        716,
        "Dramatic locked-off 70mm IMAX side three-quarter view of a colossal dark-steel mass-driver muzzle tube jutting horizontally off a dark "
        "volcanic basalt cliff rim on stripped Ganymede beneath banded Jupiter. A blinding white-hot cylindrical hypersonic slug blasts horizontally "
        "straight out of the muzzle into pitch-black starry space in a razor-sharp incandescent streak accompanied by a crisp expanding ring of "
        "electric-cyan sabot plasma. Photorealistic hard sci-fi VFX, no text.",
    ),
    "gd_05c": (
        717,
        "Sweeping 70mm IMAX orbital pull-back from stripped dark charcoal cratered rocky Ganymede floating in pitch-black starry space. "
        "From a tiny bright cyan flash on Ganymede's equatorial limb, a crisp, razor-thin horizontal dotted tracer stream of glowing orange-white "
        "launched rock slugs shoots straight out into deep starry space toward distant banded Jupiter. Photorealistic hard sci-fi VFX, no text.",
    ),
    "gd_06": (
        706,
        "Slow, awe-inspiring 70mm IMAX outer-space orbital push-in across the Jovian system. "
        "Stripped rocky Ganymede drifts gently counter-clockwise on the right while a continuous glowing golden-orange stream of fired rock slugs "
        "flows clockwise tightly around colossal banded Jupiter's limb, curving sharply 140 degrees and streaming straight toward distant red Mars. "
        "Photorealistic space VFX, no text.",
    ),
    "gd_07": (
        707,
        "Steady 70mm IMAX orbital glide above dry rust-red Mars glowing with 1,737-Kelvin orange lava oceans. "
        "A steady, disciplined stream of fiery orange-white rock slugs arcs cleanly across starry space into Mars's dark nightside limb, "
        "sparking crisp golden impact flashes along the glowing molten lava fissures with zero clouds or steam. Photorealistic hard sci-fi VFX, no text.",
    ),
    "gd_08": (
        708,
        "Tense, slow 70mm IMAX orbital tracking shot as Ganymede's stripped Pluto-sized dark rocky-iron core crosses Mars's Roche limit. "
        "Jagged glowing orange-gold magma canyons crack open across the approaching core as tidal streams of glowing rock and sparks peel off its limb "
        "toward looming molten Mars below. Monumental planetary scale, photorealistic hard sci-fi VFX, no text.",
    ),
    "gd_09": (
        709,
        "Majestic slow-motion 70mm IMAX orbital pull-back during the planetary core merger in starry black space. "
        "Ganymede's iron-rich core plunges cleanly into molten Mars as a colossal continent-sized crown of incandescent liquid-gold magma surges upward "
        "and glowing fiery shock waves ripple smoothly across the curved Martian horizon. Photorealistic astrophysics cinema VFX, no text.",
    ),
    "gd_10": (
        710,
        "Serene, breathtaking 70mm IMAX orbital glide over reborn living New Mars curving across starry black space. "
        "Crisp white clouds drift slowly over deep cobalt-blue oceans and lush emerald-green coastlines along dark volcanic continents while a delicate "
        "emerald-green magnetic aurora ripples softly above the shadowed pole. Hopeful epic hard sci-fi cinema, no text.",
    ),
}

DEFAULT_SHOTS = list(PROMPTS.keys())


def resolve_still(shot_id: str) -> Path:
    for ext in (".jpg", ".png", ".jpeg", ".webp"):
        p = STILLS_DIR / f"{shot_id}{ext}"
        if p.exists():
            return p
    raise SystemExit(f"Missing keyframe for {shot_id} in {STILLS_DIR}")


def wait_for_comfy(timeout_s: int = 120) -> None:
    t0 = time.monotonic()
    while time.monotonic() - t0 < timeout_s:
        try:
            with urllib.request.urlopen(f"{HOST}/system_stats", timeout=5) as r:
                if r.status == 200:
                    print(f"[h3] ComfyUI ready at {HOST}", flush=True)
                    return
        except Exception:
            time.sleep(2)
    raise SystemExit(f"ComfyUI did not become reachable at {HOST} within {timeout_s}s")


def copy_with_archive(src: Path, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        arch = dest.parent / "archive"
        arch.mkdir(parents=True, exist_ok=True)
        ts = datetime.now().strftime("%Y%m%d-%H%M%S")
        shutil.move(str(dest), str(arch / f"{dest.stem}_{ts}{dest.suffix}"))
    shutil.copy2(src, dest)
    print(f"[h3] Installed clip -> {dest.relative_to(NEON_DIR)}", flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Render MiniMax-H3 clips for 'The Ganymede Drop'.")
    parser.add_argument("--shots", nargs="*", help="Shot IDs to render (e.g. gd_01 gd_05 gd_08 gd_09).")
    parser.add_argument("--all", action="store_true", help="Render all 10 shots (gd_01..gd_10).")
    parser.add_argument("--width", type=int, default=896)
    parser.add_argument("--height", type=int, default=512)
    parser.add_argument("--length", type=int, default=192, help="Frames (192=8.0s, 124=5.17s).")
    parser.add_argument("--steps", type=int, default=4)
    parser.add_argument("--no-reassemble", action="store_true", help="Skip auto-reassembling after each clip.")
    args = parser.parse_args()

    shots = list(PROMPTS.keys()) if (args.all or not args.shots) else args.shots
    for s in shots:
        if s not in PROMPTS:
            raise SystemExit(f"Unknown shot '{s}'. Valid: {', '.join(PROMPTS)}")

    wait_for_comfy()

    for idx, shot_id in enumerate(shots, 1):
        img = resolve_still(shot_id)
        seed, prompt = PROMPTS[shot_id]
        tag = f"{shot_id}-896"
        print(f"\n=== [{idx}/{len(shots)}] Rendering {shot_id} ({args.width}x{args.height}, {args.length}f) ===", flush=True)
        before = set(COMFY_OUT_DIR.glob(f"h3-{tag}*.mp4")) if COMFY_OUT_DIR.exists() else set()

        cmd = [
            sys.executable, str(PROBE_SCRIPT),
            "--width", str(args.width),
            "--height", str(args.height),
            "--length", str(args.length),
            "--steps", str(args.steps),
            "--seed", str(seed),
            "--image", str(img),
            "--outdir", "ganymede-drop",
            "--tag", tag,
            "--prompt", prompt,
        ]
        subprocess.run(cmd, check=True)

        after = set(COMFY_OUT_DIR.glob(f"h3-{tag}*.mp4"))
        new_files = sorted(after - before, key=lambda p: p.stat().st_mtime, reverse=True)
        if not new_files:
            new_files = sorted(after, key=lambda p: p.stat().st_mtime, reverse=True)
        if not new_files:
            raise RuntimeError(f"Expected output h3-{tag}*.mp4 in {COMFY_OUT_DIR}, found none!")

        dest = OUT_CLIPS_DIR / f"{shot_id}_h3.mp4"
        copy_with_archive(new_files[0], dest)

        if not args.no_reassemble:
            print(f"[h3] Re-assembling Ganymede Drop with {shot_id}_h3.mp4...", flush=True)
            subprocess.run([sys.executable, str(ASSEMBLER)], check=True)

    print("\n=== ALL REQUESTED GANYMEDE DROP CLIPS COMPLETE ===", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
