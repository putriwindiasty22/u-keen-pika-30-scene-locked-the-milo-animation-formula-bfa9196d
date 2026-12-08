"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only, no network, deterministic. Gate: 1-1000 UTF-8 chars.
"""

import os

ENTRY = """MILO - SCENE-LOCKED FORMULA
LOCK (repeat verbatim in every scene prompt): Milo, small orange tabby, round face, amber eyes, cream chest, dark-tipped short tail, 3:4 proportions; soft cel-shaded 3D, warm rim light.
S1 Rainy street: Milo under a dripping awning, lantern unlit, wide shot.
S2 First glow: lantern flickers on, close-up, amber light on wet cobbles.
S3 Walk: Milo carries the lantern, tracking shot, rain streaks.
S4 Storm: wind swings the lantern, low angle, rain louder.
S5 Dawn: lantern dims, golden hour, Milo asleep beside it.
SOUND (every scene): piano, C major, 72 BPM; rain loop -18 dB; lantern hum 220 Hz sine -30 dB; no dialogue; one soft meow in S2 only.
WORKFLOW: Kling 2.1 image-to-video from one locked keyframe per scene; 24 fps, 16:9, 5 s/scene; seed 42; CFG 7; Topaz to 4K; DaVinci grade: teal shadows, amber highlights, grain 10%.
CHECK: same LOCK, seed and grade every scene; re-render any shot where the tail tip or eye colour drifts."""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    text = ENTRY.strip()
    payload = text + "\n"  # the exact bytes the gate will measure
    assert 1 <= len(payload) <= 1000, f"entry file is {len(payload)} chars, gate is 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(payload)
    with open(path, encoding="utf-8") as f:  # verify what was actually written
        written = f.read()
    assert written == payload, "written file differs from entry text"
    print(f"wrote {path}: {len(payload)} chars (incl. trailing newline)")


if __name__ == "__main__":
    main()
