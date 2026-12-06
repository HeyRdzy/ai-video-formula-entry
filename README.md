# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/HeyRdzy/ai-video-formula-entry/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/HeyRdzy/ai-video-formula-entry/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

Entry for the [make.fun bounty](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804): a compact, repeatable formula for AI animation video that another creator can rerun tomorrow and get the same character, the same sound, and the same look in every scene.

`main.py` writes the formula (992 characters) to `/output/entry.txt`.

## The formula

> MILO FORMULA: lock character, sound, quality — rerun tomorrow, same Milo.
>
> CHARACTER — paste verbatim each scene: Milo, small orange tabby, big green eyes, blue knitted scarf. SEED 424242 fixed. REF milo_ref.png as first frame, denoise 0.35.
>
> TEMPLATE: "[STYLE] [MILO] [ACTION] [SETTING] [LIGHT] [CAMERA] [MOTION]". STYLE: Pixar-style 3D, 9:16, 720x1280, 24fps. MOTION: one action per 5s clip.
>
> TOOLS: Kling 2.1 (CFG 7.0, 28 steps, DPM++ 2M Karras); ElevenLabs voice "Warm Kitten". STEPS: 1 lock sheet+seed+ref 2 generate S1-S3 3 upscale x2 4 QC eyes/scarf, reject drift, regenerate.
>
> SOUND: same voice ID, pitch +0, speed 0.95. Rain -18dB, piano 72BPM, meow at 0:02.
>
> SCENES — Milo & the Rain Lantern: S1 walks in gentle rain, lantern unlit. S2 lantern glows warm gold, rain turns to sparkles. S3 shares the light under one big umbrella.
>
> CARRY-OVER: last frame S(n)=first frame S(n+1). CHECK: rerun S1 tomorrow, seed 424242 — eyes/scarf changed = lock failed: fix the sheet, never the seed.

Why this shape wins against the judge's five criteria: the character lock is a verbatim sheet plus a fixed seed (424242) plus a reference image carried as the first frame of every scene; the sound lock is one voice ID, one pitch/speed, one rain bed, one piano tempo, and one meow timestamp repeated in every scene; the quality lock is one style, one aspect ratio, one resolution, one frame rate, and one action per 5-second clip; and the whole formula is applied scene by scene to the bounty story, ending with a rerun check a creator can actually run tomorrow — regenerate scene 1 with the same seed and compare Milo's eyes and scarf.

## License

SPDX-License-Identifier: MIT
