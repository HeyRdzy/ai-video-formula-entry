"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the formula to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: UTF-8 text, 1-1000 chars, not only whitespace.
"""
import os

ENTRY = """MILO FORMULA: lock character, sound.

CHARACTER: Milo, small orange tabby, big green eyes, blue knitted scarf. SEED 424242. REF milo_ref.png, first frame.

TEMPLATE "[STYLE] [MILO] [ACTION] [SETTING] [LIGHT] [CAMERA] [MOTION]": Pixar 3D, 9:16, 720x1280.

TOOLS: Kling 2.1 Pro, creativity 0.3, 5s; ElevenLabs "Warm Kitten". STEPS: 1 lock sheet+seed+ref 2 gen S1-S3 3 QC eyes/scarf, reject drift.

SOUND: voice ID, pitch +0, speed 0.95. Rain -18dB, piano 72BPM, meow 0:02.

SCENES — HEAD + line = full prompt:
HEAD: Pixar 3D, Milo small orange tabby, big green eyes, blue knitted scarf, wet street.
S1: walks alone in gentle rain, lantern unlit, grey light, tracking.
S2: lifts lantern glowing warm gold, rain turns to sparkles, push-in.
S3: shares lantern with Pip, small grey mouse, red scarf, seed 424243, under one umbrella, gold light, wide shot.

CARRY-OVER: last frame = next first frame. CHECK: rerun S1, seed 424242 — eyes/scarf changed = lock failed: fix the sheet, never the seed."""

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
