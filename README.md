# Scene-Locked: The Milo Animation Formula

[![Competition](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/dewikagura/scene-locked-milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/dewikagura/scene-locked-milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the [Scene-Locked: The Milo Animation Formula](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) bounty on [make.fun](https://make.fun).

## The formula

> PASTE atop every scene prompt, verbatim: CAT=Milo, orange tabby, green eyes, white chest, pink nose, left ear notch, head:body 3:4. SOUND=rain loop -18dB + lantern hum 110Hz -24dB + piano 72bpm, no voice. LOOK=#1A2B4A night, #FFB347 lantern amber, teal grade, 24fps, eye-level slow push-in, rain backlit by lantern. CHAIN: Veo 3.1, seed 4177, 1080x1920, 24fps; gen, compare to CAT/SOUND/LOOK, fix, next scene. S1 0-6s rainy street: Milo walks home, tail low, rain hard, camera tracks left. S2 6-12s alley: Milo finds the Rain Lantern, hum rises to -20dB, amber spills, push-in. S3 12-18s glow: lantern lights Milo's face, rain softens to -24dB, hum warms to -16dB, slow orbit. QC after each shot: freeze 0s/6s/12s, eyes/paws/nose match CAT, hum audible every second; fix drift before the next shot. If a shot fails QC, regen seed+1; never edit CAT, SOUND, LOOK. Only ACTION changes; CAT, SOUND, LOOK never do.

One fixed character block, one fixed sound block, one fixed look block — pasted verbatim atop every scene prompt — then a scene-by-scene application where only the action changes: rainy street, alley, lantern's glow.

## How it works

`main.py` (Python 3, standard library only, no network) writes the single formula to `/output/entry.txt`. The output is deterministic: the same bytes on every run, 846 characters, inside the 1–1000 gate.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
