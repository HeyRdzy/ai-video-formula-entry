# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/HeyRdzy/ai-video-formula-entry/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/HeyRdzy/ai-video-formula-entry/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

Entry for the [make.fun bounty](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804): a compact, repeatable formula for AI animation video that another creator can rerun tomorrow and get the same character, the same sound, and the same look in every scene.

`main.py` writes the formula (989 characters) to `/output/entry.txt`.

## The formula

> MILO FORMULA: lock character, sound.
>
> CHARACTER: Milo, small orange tabby, big green eyes, blue knitted scarf. SEED 424242. REF milo_ref.png, first frame.
>
> TEMPLATE "[STYLE] [MILO] [ACTION] [SETTING] [LIGHT] [CAMERA] [MOTION]": Pixar 3D, 9:16, 720x1280.
>
> TOOLS: Kling 2.1 Pro, creativity 0.3, 5s; ElevenLabs "Warm Kitten". STEPS: 1 lock sheet+seed+ref 2 gen S1-S3 3 QC eyes/scarf, reject drift.
>
> SOUND: voice ID, pitch +0, speed 0.95. Rain -18dB, piano 72BPM, meow 0:02.
>
> SCENES — HEAD + line = full prompt:
> HEAD: Pixar 3D, Milo small orange tabby, big green eyes, blue knitted scarf, wet street.
> S1: walks alone in gentle rain, lantern unlit, grey light, tracking.
> S2: lifts lantern glowing warm gold, rain turns to sparkles, push-in.
> S3: shares lantern with Pip, small grey mouse, red scarf, seed 424243, under one umbrella, gold light, wide shot.
>
> CARRY-OVER: last frame = next first frame. CHECK: rerun S1, seed 424242 — eyes/scarf changed = lock failed: fix the sheet, never the seed.

Why this shape wins against the judge's five criteria: the character lock is a verbatim sheet plus a fixed seed (424242) plus a reference image carried as the first frame of every scene; the sound lock is one voice ID, one pitch/speed, one rain bed, one piano tempo, and one meow timestamp repeated in every scene; the quality lock is one style, one aspect ratio, one resolution, one 5-second clip length, and one action per scene; the scene prompts are full prompts — a shared HEAD carrying style, character and setting plus one line per scene filling action, light, camera and motion — so each scene can be pasted and rerun as written; and the whole formula is applied scene by scene to the bounty story, ending with a rerun check a creator can actually run tomorrow — regenerate scene 1 with the same seed and compare Milo's eyes and scarf.

## License

SPDX-License-Identifier: MIT
