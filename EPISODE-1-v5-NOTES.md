# Episode 1 v5 "The Second Defender" - dialogue fixed, tighter cut

File: `Episode 1/Voltron-84-Episode1-v5.mp4` - 4:18.5 (258.5 s), 1920x1080, 24 fps, H.264, AAC 320k, -14.3 LUFS, 85 MB.
Poster: `Episode 1/episode1-v5-poster.jpg`. Score: `Episode 1/Voltron-84-Episode1-v5-score.py` / `.mp3`.

## What was wrong in v4

1. **The lip-synced lines had stuttered/doubled audio.** The Intone clips were 5-10 s long for 1-5 s lines (the model held
   the last frame), and the Voice-Changer pass stretched the audio to fill the clip. The result: "The... The stories say the Voltron
   for the second. The old stories...", "First, Sven's lion. Sven's lion." - the gibberish.
2. **Lip clips were 5-10 s of dead air after a 2 s line**, so the cut dragged to 4:48.

## What v5 does

- **Every lip-synced line was trimmed to its speech** (silence-trimmed clip -> re-voiced with the 1984 clone via the Voice Changer).
  Verified by transcription: all 20 lip lines now read their intended text exactly ("It's not a shield. It's a fleet.", "Form blazing
  sword.", "Put him through.", "It's after the key.", "Here, the old stories were true." ...).
- **Every voice-over line** was regenerated with the 1984 clones and transcription-checked (48/48 lines match the script).
- **Shots re-timed to the trimmed clips**: the episode is now 4:18.5 (was 4:48.9), with 52 shots and no dead air.
- **Score re-cued to the new timings** (same composed-to-picture score; 1984 audio still absent).
- **Picture**: same one-generation look as v3/v4 (new Voltron, new Manticore, new Vehicle Voltron; no restyled-1984 clips).

## The story, line by line (what the audio now says)

Cold open: last battle (narrator) -> Sven's cradle (Keith) -> deck (Coran) -> Zarkon's order -> Lotor "Or for us." -> title.
Act 1: Pidge finds the key -> Coran "six sides" -> Allura "it's warm" -> Keith "where did you find it" -> Pidge "behind Blue's cradle"
-> Keith "Sven's Lion" -> narrator -> Allura "the old stories say the first Voltron left a door for the second" -> Keith "test it" ->
Allura "it's pointing at the valley" -> Hunk/Lance on the probe -> Allura "it's after the key" -> Keith "all pilots, launch" ->
narrator "five pilots, one more time" -> the five lions in colour columns.
Act 2: Manticore -> Hunk "hit by a building" -> Keith "it came in a probe" -> Pidge "the key is still glowing" -> Keith "form Voltron" ->
formation (colour columns, lightning, yellow lion, the forming, face reveal) -> narrator "Voltron" -> throw -> Lance "I want a sword" ->
Keith "the key first" -> Allura "here, the old stories were true" -> narrator -> Allura "it's not a shield, it's a fleet" ->
Manticore charges -> shield blast -> Lance "now or never" -> Keith "form blazing sword" -> ignition, rays, clash, finisher ->
narrator "Coba wanted to be a hero" -> Vault wakes -> vehicles -> Vehicle Voltron -> "two of us, one war" / "I like those odds" ->
Coran "it's Sven" -> Keith "put him through" -> narrator -> end card.

## Honest gaps (what still separates this from a finished episode)

- **Story logic**: 4:18 is still a compressed cut of an 8-minute script. The Manticore's host (Coba) is only named in the narrator line
  after the finisher, not set up before the fight; the "second Defender drops from the sky" beat from the script is not in the picture.
  A finished episode needs the 8-minute cut with the missing setup shots.
- **Characters/scenes mismatch**: every shot is one design generation now, but the lip-synced clips are close-ups of the pilot
  portraits (cockpit), not the actual scene the dialogue describes (e.g. Allura's "it's pointing at the valley" is on her cockpit
  portrait, not on the ledge). Matching each line to its scene is the next picture pass.
- **Voices**: 1984 clones from 480p audio; Hunk's sample is 3.3 s; Lotor is a Bocar clone. Pitch is right; identity is close, not exact.
- **Motion** is AI animation; the 1984 beats are re-staged, not hand-drawn.
- **Score** is numpy-synthesized, not a sampled orchestra.
- Fan-made; 1984 designs and voices are World Events Productions IP.
