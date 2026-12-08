#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt (UTF-8, 1-1000 characters).
Stdlib only, no network. Output directory may be overridden with the
OUTPUT_DIR environment variable (default /output, the grader's path).
"""

import os
import sys

TEXT = (
    "MILO FORMULA - one template, 8 scenes, arc rain-to-lantern-glow; change only [ACTION] and [CAMERA]:\n"
    "PROMPT: 'Milo, a small orange tabby cat, cream chest, round green eyes, pink nose, red scarf, "
    "[ACTION], rainy old town at dusk, lantern glow, cinematic 2D animation, soft rim light, "
    "teal-and-amber palette, 24fps, [CAMERA].'\n"
    "CHARACTER LOCK: paste Milo's description verbatim every scene; never shorten or add traits. "
    "Seed 7; same still, same proportions.\n"
    "SOUND LOCK: rain -18dB always; lantern hum 220Hz sine -30dB; piano 72bpm D minor, same motif; "
    "narrator warm, slow, -12dB; levels fixed across scenes.\n"
    "WORKFLOW: 1) storyboard 8 scenes: street, puddle, lantern shop, alley, bridge, rooftop, window, finale. "
    "2) stills in Kling 1.6, 16:9. 3) image-to-video, motion 0.4, 5s each. "
    "4) lock check: match every frame to scene 1. 5) mix in DaVinci Resolve, -16 LUFS. 6) export 1080p H.264.\n"
    "VISUAL LOCK: teal shadows, amber highlights; camera slow dolly-in only; "
    "lantern is the only warm light."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = TEXT.encode("utf-8")
    if not 1 <= len(TEXT) <= 1000:
        print(f"entry length {len(TEXT)} out of range", file=sys.stderr)
        return 1
    with open(path, "wb") as f:
        f.write(data)
    print(f"wrote {path}: {len(TEXT)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
