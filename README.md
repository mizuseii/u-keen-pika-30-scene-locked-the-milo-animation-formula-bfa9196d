# MILO ANIMATION FORMULA — Scene-Locked: The Milo Animation Formula

[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/mizuseii/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/mizuseii/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A production-ready formula for AI animation video of **Milo the Orange Cat
and the Rain Lantern** — a prompt template, character lock, sound lock,
workflow with concrete tool settings, and a scene-by-scene application, so
the same cat, the same hum and the same grade hold steady from the first
rainy street to the lantern's glow. Entry for the
[make.fun bounty](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d).

## How to run

```sh
python3 main.py
```

Deterministic, no network. Writes the entry text to `/output/entry.txt`
(870 characters, 872 bytes UTF-8).

## The entry

```text
MILO ANIMATION FORMULA
PROMPT (paste verbatim every scene): "Milo, ginger tabby, amber eyes, white chest patch, teal scarf, same proportions, 3/4 view" + scene action + "paper lantern, warm 2700K glow, rain".
CHARACTER LOCK: one ref sheet (front/side/back, 9 poses); seed 4815 fixed; reject any shot where stripe count, eye colour or scarf knot differs.
SOUND LOCK: rain loop -18dB + lantern hum 110Hz sine -24dB under every scene; score: solo piano, 72bpm, A minor; Milo's voice soft, young, same actor; no new SFX after scene 1.
WORKFLOW: 1) storyboard 8 scenes 2) Kling 2.1, 24fps, 16:9, cfg 7, motion 5 3) Topaz upscale 4K 4) DaVinci teal-orange grade, grain 12 5) loudness -14 LUFS.
SCENES: 1 rainy alley, Milo finds lantern 2 lantern lights, rain slows 3 Milo carries it home 4 glow spreads, street wakes.
QC: same cat, same hum, same grade — or reshoot the scene.
```

## License

MIT — see [LICENSE](LICENSE).
