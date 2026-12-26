# Voltron '84 - The Next Chapter: Episode 1 "The Second Defender" (v2)

File: `Voltron-84-Episode1-v2.mp4` - 5 min 10.4 s, 1920x1080, 24 fps, H.264, AAC 320k, -13.2 LUFS, 92 MB.
Poster: `episode1-v2-poster.jpg`. Script: `SCRIPT-v2.md`.

## What changed from Episode 0 (the notes, addressed)

| Note | Fix in v2 |
|---|---|
| "The lions do not speak - they are vehicles" | No Lion voices. Formation callouts are the five pilots: Keith "Form feet and legs", Lance "Form arms and body", Keith "And I'll form the head". |
| "Dialogue and characters are not synced to the right person" | 32 of the 36 character lines are **lip-synced 1080p Intone clips** of that character's own portrait (Zarkon, Lotor, Coran, Keith, Allura, Pidge, Hunk, Lance); the 4 shortest Pidge/Lance lines are voice-over on their shots (IP filter). |
| "The story needs more depth, connection and setup" | New cold open: the last battle 3 months ago; Sven's empty cradle and name plate; the team worried at the map table; Zarkon's plan stated before the key is found ("the second Defender wakes for Doom"). Coba is named as the Manticore's host before the fight so the face in the smoke lands. |
| "The key should unlock something more epic... canon" | The sixth key opens the **Vehicle Vault**: fifteen vehicles (jets, helicopters, trucks, buggies) sleep inside. They wake, fly out and join as **Vehicle Voltron** - the second Defender from the 1984 canon (Vehicle Team). The episode ends with both Defenders side by side: "Two of us. One war." / "I like those odds." |

## How it was made (repeatable)

1. **Key frames**: Nano Banana Pro (2K) from the style reference + design sheets (`keyframes/`).
2. **Shots**: Kling 3.0 Omni pro (10 s, 1080p) for action/establishing; Muse Video 2.0 + Topaz 1080p for dialogue scenes; the **1984 formation, Blazing Sword, clash and finisher are the original animation restyled with Kling 3.0 Omni Edit**.
3. **Voices**: ElevenLabs v4, 10 presets pitch-matched to role (Zarkon 113 Hz, Keith ~200, Lance 143, Allura 183, Pidge 219, Hunk 155, Coran 151, narrator 119).
4. **Lip-sync**: Higgsfield Intone per line from that character's square portrait -> 720p, then Topaz -> 1080p (`lipsync-1080p/`).
5. **Edit**: `plan.py` -> `build_plan.py` -> `edit_plan.json` (narration-driven timing) -> `assemble.py` (grade: eq + unsharp, fade in/out) -> `mix.py` (music + 48 voice cues + 60 SFX cues, limiter, master) -> CRF web encode.
6. **Sound**: 6-minute generated score cut to length, opening lifted +10 dB over 25 s; 16 generated SFX one-shots; master -13.2 LUFS.

## Shot list (52 shots, 5:10)

Cold open: battle flashback / Sven's cradle / command deck / Zarkon's order / Lotor / title.
Act one: Pidge and the key / command deck (Coran, Allura, Keith, Pidge, narration) / Allura on the ledge (3 lines) / probe and Manticore / Allura runs / Keith's launch order / Lions launch.
Act two: Manticore / Hunk / Keith / Pidge / Keith / **Form Voltron** (5 restyled 1984 beats + callouts) / throw / Star Vault door / narration / "It's not a shield. It's a fleet." / Manticore charges / Star Shield blast / "It's now or never!" / "Form Blazing Sword!" / **ignition, overhead, clash, finisher** (restyled 1984) / the face in the smoke.
Act three: the Vault wakes / vehicles launch / **Vehicle Voltron** / two Defenders.
Tag: Coran - Sven calling / Keith "Put him through" / the key in space / end card.

## Honest gaps

- **5:10, not the 8 minutes in the script draft.** The cut is dialogue-paced; there are no long silent action sequences.
- **Lip-synced clips are 720p Intone upscaled to 1080p** (Intone 1080p costs 128 cr per line; 36 lines would be ~4,600 cr). The lip movement is real and matches the audio; the sharpness is a notch below the native 1080p scenes.
- **4 lines are voice-over, not lip-synced**: p05, p06d, p11c (Pidge) and l13a (Lance) - the IP filter rejected their portraits.
- **Kling/Muse motion is AI-generated**, not hand-drawn; the 1984 restyle beats are the original animation exactly.
- **No real SFX library or composer** - generated one-shots and a generated score bed.
- **Fan-made**; 1984 designs and footage are World Events Productions IP.

## Cost this pass

Top-up +2,000. Spent: key frames 6, Kling clips 5 x 10, voices 48 x 0.25, Intone 36 lines x ~50 (with IP-filter retries), Topaz 32 upscales, SFX/score reused. Balance 327.73.
