"""Locked AI animation formula entry.

Writes the formula text to /output/entry.txt. Deterministic: the same
bytes on every run. The formula locks character, sound and quality with
concrete settings, then applies them scene by scene to the Milo story.
Parent revision: docstring clarified, output byte-identical.
"""

import os

TEXT = """1 CHAR LOCK: C='small orange tabby cat, big green eyes, blue knitted scarf'; Midjourney v6.1 sheet C+' front/side/back+3expr --ar 16:9 --seed 4217'=REF; REF+seed 4217 in stills; fixed stripes/eyes/scarf/size.
2 TEMPLATE: '[C] [ACTION], [SETTING], [LIGHT], Pixar-style 3D, soft warm lighting --ar 9:16 --cref REF --cw 100 --seed 4217'
3 QUALITY LOCK: Runway Gen-4 image-to-video 10s 720x1280 seed 4217 push-in motion low; 1080x1920 24fps; style verbatim; no shake; reject morph/shift; CapCut+Topaz.
4 SOUND LOCK: ElevenLabs one voice ID/character; Milo meow once (stability .6, similarity .8) reused verbatim; rain -18dB loop; Suno 'gentle piano, slow, warm, no vocals' from S2.
MILO: S1 walks alone|wet lane gentle rain|dim blue, lantern unlit S2 stops looks up amazed|same lane|lantern warm gold, rain->sparkles S3 sits center friends close|one big umbrella|warm gold on faces
CARRY: last frame->next (ffmpeg -sseof -0.1); REF/seed always. FIX drift:regen still; limb:motion low; voice:reuse clip."""


def write_entry(path: str = "/output/entry.txt") -> None:
    """Write the locked formula exactly as judged, inside the 1-1000 gate."""
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    assert TEXT.strip(), "formula text must not be only whitespace"
    assert "\n" in TEXT
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
