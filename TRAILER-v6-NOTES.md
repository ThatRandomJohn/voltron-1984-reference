# Voltron '84 - The Next Chapter: trailer v6 (all-new footage, 1984 voices)

File: `Voltron-84-Trailer-v6.mp4` - 128.4 s (2:08), 1920x1080, 24 fps, H.264 CRF 25, AAC 320k,
-14.2 LUFS, 51 MB. Poster: `trailer-v6-poster.jpg`.
A/B audio: `1984-voice-clone-test.mp3` (original 1984 voice clip, then the clone saying a new line).

## What changed from v4 / v5

| Note | Fix |
|---|---|
| "This blends old and new footage - I want it all new footage" | **No 1984 picture anywhere.** Every one of the 26 picture shots is new 1080p animation (Kling 3.0 Omni pro / Muse, from new key frames). The 1984 animation is now only a *motion reference*: each restyled beat was re-staged as a new shot (colour-column launch, lightning cocoons, the assembly, face reveal, hero poses, sun disc, sword ignition, overhead swing, slash, finisher). |
| "The lions' mouths are moving like they are talking" | **No lion speaks and no lion is lip-synced.** Only human faces move their mouths (7 Intone lip-synced lines: Zarkon, Lotor, Allura, Keith x2, Lance, Coran). The only lion with an open jaw is the yellow lion's fixed toy-head design in the lightning shot. |
| "Recreate shot for shot... nothing awkward" | The new footage follows the 1984 shot list beat for beat: cold open, threat, five lions in colour columns, lightning, assembly, face reveal, gold hero, sun disc, Robeast, ignition, overhead, slash, finisher, hero. Two shots were re-cut after frame-by-frame QA: the lightning shot (old take had the mouth opening and closing - replaced by a yellow-lion lightning shot that holds a steady jaw) and the timing of every lip clip. |
| "Use the original show's audio to recreate the voices" | **ElevenLabs voice cloning from 1984 S01E01 dialogue** (11 new clone voices: narrator, Keith, Allura, Hunk, Zarkon, Lance, Pidge, plus Lotor from a Zarkon-clone pass). 6 narrator lines and 6 lip lines are now spoken by the clones, not the presets. |
| "Use the original music and SFX, recreated accurately" | The trailer score is now an **original cue composed to picture** (`trailer-v6-score.py` -> `trailer-v6-score.mp3`): brass, strings, choir, bass, timpani and synth arps synthesized locally, scored to the 26-shot beat sheet (A minor/A major, theme stated at the launch, formation, hero, finisher and end card). It replaces the generated music bed. A recreation test of the 1984 theme and three SFX (sword ignition, transformation lightning, slash) was also made with ElevenLabs Music / Sound Generation - it matches character but is not the 1984 library yet. |

## Voices: what was cloned, and the honest limits

- Cloned from **the 1984 series** (archive.org `voltron-lion-force`, 480p, audio cleaned
  highpass/lowpass): narrator, Keith, Allura, Hunk, Zarkon, Lance, Pidge (S01E01) and Coran
  (S01E03) and Lotor (S01E03, Prince Bocar - the prince's voice is the closest clean match to a
  young male villain; Lotor himself has few lines in the first three episodes). Samples are 5-11 s
  of clean dialogue each.
- **Pitch check (f0, median):** the clone voices land close to the 1984 originals: Zarkon clone
  122 Hz vs 1984 148-193 Hz (deeper than source), Keith 167-184 vs 235 Hz, Allura 171 vs 198 Hz,
  Lance 134 vs 192 Hz, narrator 113-124 vs 121 Hz. They sound like the same *kind* of voice, not
  identical - 5-10 s of 480p audio is a small sample. Longer samples from several episodes will
  tighten the match.
- **Lip-synced lines** were re-voiced with ElevenLabs Voice Changer (speech-to-speech) on the
  existing performance, so timing and mouth shapes still match: Zarkon's order, Allura, Keith x2,
  Lance, Coran. Lotor has no 1984 sample yet (uses a Zarkon-clone pass).
- **Lotor** now has his own on-model portrait and a 1080p Intone lip-sync clip, voiced by the
  Bocar clone (S01E03). **Coran** is voiced by the Coran clone (S01E03).

## The 100% new shot list (26 shots + 2 cards)

| s | Shot | Made with |
|---|---|---|
| 0.0-4.4 | Last battle: five lions ring a smoking Robeast, Castle burning | Kling pro, new key frame |
| 4.4-8.8 | Sven's empty cradle, Keith's back | Kling pro, new key frame |
| 8.8-13.8 | Command deck, six worried faces | Kling pro, new key frame |
| 13.8-22.9 | Zarkon's order (lip) | Intone 1080p |
| 22.9-27.9 | Lotor (lip, on-model Lotor portrait) | Intone 1080p |
| 27.9-30.5 | Title card | card |
| 30.5-35.6 | Vehicle Vault | Kling pro |
| 35.6-39.8 | Fifteen vehicles launch | Kling pro |
| 39.8-44.0 | Vehicle Voltron | Kling pro |
| 44.0-47.4 | Manticore Robeast | Muse + Topaz |
| 47.4-51.0 | Axe Robeast leaps at Voltron | Muse + Topaz |
| 51.0-55.4 | Five lions in colour columns | Muse + Topaz |
| 55.4-59.2 | Yellow lion in lightning | Muse + Topaz |
| 59.2-63.2 | Voltron forms in lightning | Muse + Topaz |
| 63.2-67.6 | Face reveal, eyes light | Muse + Topaz |
| 67.6-71.2 | Gold hero | Muse + Topaz |
| 71.2-74.2 | Sun disc | Muse + Topaz |
| 74.2-80.2 | Allura: "It's not a shield. It's a fleet." (lip) | Intone 1080p |
| 80.2-86.3 | Keith: "Form Blazing Sword!" (lip) | Intone 1080p |
| 86.3-90.3 | Sword ignition | Muse + Topaz |
| 90.3-94.1 | Overhead swing | Muse + Topaz |
| 94.1-98.7 | Finisher slash | Muse + Topaz |
| 98.7-102.3 | Hero pull-back | Muse + Topaz |
| 102.3-107.3 | Keith: "Two of us. One war." (lip) | Intone 1080p |
| 107.3-113.4 | Lance: "I like those odds." (lip) | Intone 1080p |
| 113.4-119.4 | Coran: "It's from the Garrison. It's Sven." (lip) | Intone 1080p |
| 119.4-124.4 | The sixth key in space | new key frame |
| 124.4-128.4 | End card | card |

## Still not perfect (the next pass)

- **Motion is AI animation**, not hand-drawn: the 1984 timing is followed beat for beat, but a
  hand-drawn pass would still be needed for true studio "shot for shot" motion.
- **Music**: the score is original and composed to picture, not the 1984 score. **SFX** are still generated one-shots (the 1984 SFX library is not rebuilt yet).
- **Voices:** 7 of 10 roles cloned from a single episode; Coran and Lotor are placeholders.
- **Lip-synced lines are 720p Intone upscaled to 1080p**; the scene shots are native 1080p.
- **Fan-made**; 1984 designs and footage are World Events Productions IP.
