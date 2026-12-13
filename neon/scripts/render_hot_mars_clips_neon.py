#!/usr/bin/env python3
"""Render animated MiniMax-H3 image-to-video clips for "GRAVITY IS FREE" (Hot Mars)
via the local Strix Halo ComfyUI server (http://127.0.0.1:8188).

After each clip finishes:
  1. Copies the output MP4 into neon/clips/hot-mars/<shot>_h3.mp4
     (archiving any previous version to neon/clips/hot-mars/archive/).
  2. Re-runs neon/scripts/assemble_hot_mars_neon.py so the latest render in
     neon/out/ immediately includes every newly animated shot.

Usage:
  python3 neon/scripts/render_hot_mars_clips_neon.py
  python3 neon/scripts/render_hot_mars_clips_neon.py --shots hm_05 hm_03 hm_07 hm_08
  python3 neon/scripts/render_hot_mars_clips_neon.py --all --length 124
"""
from __future__ import annotations

import argparse
from datetime import datetime
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

NEON_DIR = Path(__file__).resolve().parent.parent
STILLS_DIR = NEON_DIR / "storyboard" / "hot-mars"
OUT_CLIPS_DIR = NEON_DIR / "clips" / "hot-mars"
PROBE_SCRIPT = Path("/home/dcar/projects/misc/h3-minimax/probe_comfy.py")
COMFY_OUT_DIR = Path("/home/dcar/projects/misc/h3-minimax/ComfyUI/output/hot-mars")
ASSEMBLER = NEON_DIR / "scripts" / "assemble_hot_mars_neon.py"
HOST = "http://127.0.0.1:8188"

PROMPTS: dict[str, tuple[int, str]] = {
    "hm_01": (
        401,
        "Slow cinematic 70mm IMAX push-in inside the bright Geneva legislative dome toward the floating 3D Mars hologram. "
        "The silver-haired senator at the podium swipes his glowing stylus smoothly across Mars; the glowing orange orbital Ring "
        "flickers, breaks into golden sparks, and vanishes while the vaulted chamber overhead lights dim smoothly into dramatic dark blue. "
        "Photorealistic hard sci-fi cinema, no text.",
    ),
    "hm_02": (
        402,
        "Steady 70mm IMAX orbital tracking shot in pitch-black starry space above bare, cratered rust-red Mars. "
        "A rapid salvo of blazing white-hot iron-rock slugs streaks straight across the void into Mars's dark nightside limb, "
        "leaving sharp incandescent plasma trails and triggering bright silent impact flashes along the shadowed horizon. "
        "Photorealistic hard sci-fi VFX, no text.",
    ),
    "hm_03": (
        403,
        "Slow, awe-inspiring 70mm IMAX orbital pull-back above Mars's dark cratered hemisphere during a colossal hypervelocity impact. "
        "A blinding blue-white flash blooms outward across the craters as an immense incandescent orange-gold mushroom plume and "
        "torrents of glowing molten rock droplets and fiery embers rocket straight upward into pitch-black space, escaping Mars's gravity "
        "toward the tiny pale-blue Earth dot in the distant stars. Photorealistic hard sci-fi VFX, no text.",
    ),
    "hm_04": (
        550,
        "Slow, majestic 70mm IMAX orbital drift around Mars transformed into a blazing 4,358-Kelvin orange-white mini-star in starry black space. "
        "Incandescent molten orange-gold plasma eddies and luminous clouds of vaporized silicate rock boil and churn continuously across the "
        "star-bright globe while fiery coronal flares shimmer around its limb. Photorealistic hard sci-fi VFX, no text.",
    ),
    "hm_05": (
        551,
        "Smooth, subtle 70mm anamorphic dolly sideways along the sleek glass balcony railing of a futuristic coastal rooftop cafe at 2:00 AM "
        "under an eerie bright apricot-orange night sky lit by a blinding orange star over the ocean. In the foreground, the large wide-eyed owl "
        "perched on the railing blinks slowly twice and tilts its head in comical confusion while stylish diners wearing dark mirrored sunglasses "
        "casually sip drinks and gesture toward the glowing orange star in the background. Photorealistic sci-fi comedy cinema, no text.",
    ),
    "hm_06": (
        1401,
        "Slow, solemn 70mm IMAX orbital glide above a cooling post-bombardment Mars covered in a global magma ocean. "
        "Vast glowing yellow-orange lava rifts pulse and drift slowly beneath dark cracked basalt plates while wisps of glowing volcanic vapor "
        "curl softly into pitch-black starry space. Photorealistic hard sci-fi VFX, no text.",
    ),
    "hm_07": (
        1402,
        "Dynamic 70mm IMAX orbital camera swooping smoothly past an absurdly ostentatious polished gold-and-chrome luxury space yacht "
        "hovering recklessly low over glowing molten-lava Mars. Wide open belly cargo doors pour a continuous roaring waterfall of sparkling "
        "blue-white ice chunks and glittering frost mist straight downward onto the incandescent orange magma rifts below, throwing up bright "
        "white steam puffs. Photorealistic hard sci-fi cinema, no text.",
    ),
    "hm_08": (
        1403,
        "Sweeping 70mm IMAX orbital pull-back as molten Mars is rapidly swallowed by a colossal supersonic wall of blinding-white superheated "
        "steam storm clouds. Towering ivory-white clouds billow violently outward across the glowing orange lava fissures, sealing the fiery "
        "planet beneath an impenetrable swirling white cloud deck against pitch-black starry space. Photorealistic hard sci-fi VFX, no text.",
    ),
    "hm_09": (
        409,
        "Gentle, crisp 70mm cinematic push-in inside the sunlit Geneva legislative chamber. The pale, thoroughly humbled silver-haired senator "
        "in a navy suit swallows nervously and presses his index finger firmly onto the glowing green button on the glass podium; behind him in "
        "soft focus, the luminous orange orbital Ring brightens cleanly around the floating 3D hologram of Mars. Photorealistic sci-fi cinema, no text.",
    ),
}

DEFAULT_HERO_SHOTS = ["hm_05", "hm_03", "hm_07", "hm_08"]


def wait_for_comfy(timeout_s: int = 120) -> None:
    t0 = time.monotonic()
    while time.monotonic() - t0 < timeout_s:
        try:
            with urllib.request.urlopen(f"{HOST}/system_stats", timeout=5) as r:
                if r.status == 200:
                    print(f"[h3] ComfyUI ready at {HOST}")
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
    print(f"[h3] Installed clip -> {dest.relative_to(NEON_DIR)}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Render MiniMax-H3 clips for Hot Mars bonus episode.")
    parser.add_argument("--shots", nargs="*", help="Shot IDs to render (e.g. hm_05 hm_03 hm_07 hm_08).")
    parser.add_argument("--all", action="store_true", help="Render all 9 shots (hm_01..hm_09).")
    parser.add_argument("--width", type=int, default=896)
    parser.add_argument("--height", type=int, default=512)
    parser.add_argument("--length", type=int, default=192, help="Frames (192=8.0s, 124=5.17s).")
    parser.add_argument("--steps", type=int, default=4)
    parser.add_argument("--no-reassemble", action="store_true", help="Skip auto-reassembling after each clip.")
    args = parser.parse_args()

    if args.all:
        shots = list(PROMPTS.keys())
    elif args.shots:
        shots = args.shots
    else:
        shots = DEFAULT_HERO_SHOTS

    for s in shots:
        if s not in PROMPTS:
            raise SystemExit(f"Unknown shot '{s}'. Valid: {', '.join(PROMPTS)}")

    wait_for_comfy()

    for idx, shot_id in enumerate(shots, 1):
        img = STILLS_DIR / f"{shot_id}.jpg"
        if not img.exists():
            raise SystemExit(f"Missing keyframe: {img}")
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
            "--outdir", "hot-mars",
            "--tag", tag,
            "--prompt", prompt,
        ]
        subprocess.run(cmd, check=True)

        after = set(COMFY_OUT_DIR.glob(f"h3-{tag}*.mp4"))
        new_files = sorted(after - before, key=lambda p: p.stat().st_mtime, reverse=True)
        if not new_files:
            # Fallback to newest matching file
            new_files = sorted(after, key=lambda p: p.stat().st_mtime, reverse=True)
        if not new_files:
            raise RuntimeError(f"Expected output h3-{tag}*.mp4 in {COMFY_OUT_DIR}, found none!")

        dest = OUT_CLIPS_DIR / f"{shot_id}_h3.mp4"
        copy_with_archive(new_files[0], dest)

        if not args.no_reassemble:
            print(f"[h3] Re-assembling Hot Mars episode with {shot_id}_h3.mp4...", flush=True)
            subprocess.run([sys.executable, str(ASSEMBLER)], check=True)

    print("\n=== ALL REQUESTED HOT MARS CLIPS COMPLETE ===")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
