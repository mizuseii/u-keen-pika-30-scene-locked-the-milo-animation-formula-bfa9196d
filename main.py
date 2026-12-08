#!/usr/bin/env python3
"""MILO ANIMATION FORMULA - Scene-Locked: The Milo Animation Formula.

Deterministic, no network. Writes the entry text to /output/entry.txt.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The entry text, kept verbatim. Do not edit a single character: the
# competition output must stay byte-identical (870 chars / 872 bytes,
# ends "reshoot the scene.", no trailing newline).
ENTRY_TEXT = """MILO ANIMATION FORMULA
PROMPT (paste verbatim every scene): "Milo, ginger tabby, amber eyes, white chest patch, teal scarf, same proportions, 3/4 view" + scene action + "paper lantern, warm 2700K glow, rain".
CHARACTER LOCK: one ref sheet (front/side/back, 9 poses); seed 4815 fixed; reject any shot where stripe count, eye colour or scarf knot differs.
SOUND LOCK: rain loop -18dB + lantern hum 110Hz sine -24dB under every scene; score: solo piano, 72bpm, A minor; Milo's voice soft, young, same actor; no new SFX after scene 1.
WORKFLOW: 1) storyboard 8 scenes 2) Kling 2.1, 24fps, 16:9, cfg 7, motion 5 3) Topaz upscale 4K 4) DaVinci teal-orange grade, grain 12 5) loudness -14 LUFS.
SCENES: 1 rainy alley, Milo finds lantern 2 lantern lights, rain slows 3 Milo carries it home 4 glow spreads, street wakes.
QC: same cat, same hum, same grade \u2014 or reshoot the scene."""


def validate_entry_text(text: str) -> None:
    """Gate self-check, mirroring the competition gate.

    The text must be encodable as UTF-8, 1-1000 characters long, and not
    only whitespace. It must also not end with a newline, so the written
    file stays byte-identical to the approved output.
    """
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 1000, f"entry text must be 1-1000 chars, got {len(text)}"
    assert text.strip(), "entry text must not be only whitespace"
    assert not text.endswith("\n"), "entry text must not end with a newline"
    assert encoded.decode("utf-8") == text, "entry text must round-trip as UTF-8"


def main() -> None:
    """Validate the entry, then write it verbatim to OUTPUT_PATH."""
    validate_entry_text(ENTRY_TEXT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
