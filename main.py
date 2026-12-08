#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula — continuity-bible lock sheet.

Writes one formula text to /output/entry.txt. Deterministic, stdlib only,
no network: the same bytes on every run.
"""

import os

ENTRY = (
    "PASTE atop every scene prompt, verbatim: CAT=Milo, orange tabby, green "
    "eyes, white chest, pink nose, left ear notch, head:body 3:4. "
    "SOUND=rain loop -18dB + lantern hum 110Hz -24dB + piano 72bpm, no voice. "
    "LOOK=#1A2B4A night, #FFB347 lantern amber, teal grade, 24fps, eye-level "
    "slow push-in, rain backlit by lantern. "
    "CHAIN: Veo 3.1, seed 4177, 1080x1920, 24fps; gen, compare to CAT/SOUND/LOOK, "
    "fix, next scene. "
    "S1 0-6s rainy street: Milo walks home, tail low, rain hard, camera tracks left. "
    "S2 6-12s alley: Milo finds the Rain Lantern, hum rises to -20dB, amber "
    "spills, push-in. "
    "S3 12-18s glow: lantern lights Milo's face, rain softens to -24dB, hum "
    "warms to -16dB, slow orbit. "
    "QC after each shot: freeze 0s/6s/12s, eyes/paws/nose match CAT, hum audible "
    "every second; fix drift before the next shot. If a shot fails QC, regen "
    "seed+1; never edit CAT, SOUND, LOOK. "
    "Only ACTION changes; CAT, SOUND, LOOK never do."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
