# Episode 1 v4 "The Second Defender" - the original audio is no longer under the new picture

File: `Episode 1/Voltron-84-Episode1-v4.mp4` - 4:48.9 (288.9 s), 1920x1080, 24 fps, H.264 CRF 26, AAC 320k, -14.4 LUFS, 90 MB.
Poster: `Episode 1/episode1-v4-poster.jpg`. Score: `Episode 1/Voltron-84-Episode1-v4-score.py` / `.mp3`.

## The problem with v3

v3 used the **1984 theme audio (S01E01) looped as the music bed** and three 1984 SFX cues. Because the 1984 theme is mixed with the
1984 narrator and the 1984 picture's sound, it sounded like the old show's audio sitting under the new footage - exactly the note.

## What v4 does

1. **No 1984 audio anywhere.** The bed is now an **original score composed to this episode's beat sheet** and synthesized locally
   (`Voltron-84-Episode1-v4-score.py`, numpy synth: brass, strings, choir, bass, timpani, snare, cymbal, riser, reverb).
   It follows the 1984 theme's contour - the G5-C#6-D6 opening, the A4-A#4 "sly" motif for Lotor, the A5 brass motif, the
   F4/D5 tender phrase, and the A-major resolution - but it is a new arrangement, cued to the 52 shots (cold open, act one,
   formation, throw/vault, charge/shield, sword, face, act three, tag, end card). Tempo 73 bpm, A minor -> A major.
2. **SFX are generated/recreated one-shots** (beam, braam, explode, ignite, lightning, roar, slash, whoosh) - no 1984 SFX samples.
3. **Voices stay 1984 clones**: all 48 lines are ElevenLabs voice clones from 1984 dialogue (S01E01 for narrator/Keith/Allura/Hunk/
   Zarkon/Lance/Pidge; S01E03 for Coran and Lotor/Bocar). The 33 lip-synced lines were re-voiced with the Voice Changer on the
   existing performance so mouths still match; the 15 voice-over lines were regenerated with the clones. All level-matched.
4. **Same picture as v3** - 52 shots, one design language (new Voltron, new Manticore, new Vehicle Voltron, no restyled-1984 clips).

## Honest gaps

- Score is synthesized (numpy), not a live orchestra; the timbre is "synth-orchestral" not a sampled orchestra.
- Voices are clones from 480p audio; they are the right voice family, not identical. Hunk's sample is 3.3 s; Lotor is a Bocar clone.
- Motion is still AI animation; the 1984 beats are re-staged, not hand-drawn.
- Fan-made; 1984 designs and voices are World Events Productions IP.
