"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the formula to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: UTF-8 text, 1-1000 chars, not only whitespace.
"""
import os

ENTRY = """MILO FORMULA: lock character, sound, quality — rerun tomorrow, same Milo.

CHARACTER — paste verbatim each scene: Milo, small orange tabby, big green eyes, blue knitted scarf. SEED 424242 fixed. REF milo_ref.png as first frame, denoise 0.35.

TEMPLATE: "[STYLE] [MILO] [ACTION] [SETTING] [LIGHT] [CAMERA] [MOTION]". STYLE: Pixar-style 3D, 9:16, 720x1280, 24fps. MOTION: one action per 5s clip.

TOOLS: Kling 2.1 (CFG 7.0, 28 steps, DPM++ 2M Karras); ElevenLabs voice "Warm Kitten". STEPS: 1 lock sheet+seed+ref 2 generate S1-S3 3 upscale x2 4 QC eyes/scarf, reject drift, regenerate.

SOUND: same voice ID, pitch +0, speed 0.95. Rain -18dB, piano 72BPM, meow at 0:02.

SCENES — Milo & the Rain Lantern: S1 walks in gentle rain, lantern unlit. S2 lantern glows warm gold, rain turns to sparkles. S3 shares the light under one big umbrella.

CARRY-OVER: last frame S(n)=first frame S(n+1). CHECK: rerun S1 tomorrow, seed 424242 — eyes/scarf changed = lock failed: fix the sheet, never the seed."""

assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of gate range"
assert ENTRY.strip(), "entry is whitespace only"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
