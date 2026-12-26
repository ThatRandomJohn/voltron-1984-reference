# Episode 1 v3 "The Second Defender" - consistency + 1984 voices/music/SFX pass

File: `Episode 1/Voltron-84-Episode1-v3.mp4` - 4:47.9 (287.9 s), 1920x1080, 24 fps, H.264, AAC 256k, -14.6 LUFS, 89 MB.
Poster: `Episode 1/episode1-v3-poster.jpg`. Previous cut: `Episode 1/Voltron-84-Episode1-v2.mp4` (5:10, kept for comparison).

## What changed

### 1. No more visual drift - one show, one design language
The v2 cut mixed three generations of footage: Episode 0's look (Manticore, Old Voltron, old Voltron), the v1 1984-restyle clips
(`mc/src/*.out.mp4` - the restyled animation), and the new v6 footage (new Voltron, Vehicle Voltron, new key). That is why Voltron,
the Manticore and the pilots looked different from shot to shot.
In v3 **every shot is from one generation** - the new 1080p animation:

| Beat | v2 source | v3 source |
|---|---|---|
| Lion Bay / Pidge finds the key | Episode 0 shot (old look) | `c_sven.mp4` (new Lion Bay) |
| Probe / Manticore | Episode 0 Manticore (old design) | `vid2/p05.mp4` (new Manticore) |
| Lions launch | Episode 0 castle shot | `vid2/p08.mp4` (colour columns) |
| Formation | 5 restyled 1984 clips (`mc/`) | `p08`, `p09`, `p09b`, `p10b`, `p12` (new formation) |
| Throw | Episode 0 throw shot | `p13` (new Voltron, same design) |
| Star Shield / blast | Episode 0 shield shots | `p19` (new shield) |
| Blazing Sword | 4 restyled 1984 clips (`mc/`) | `p17`, `p18`, `p19`, `p20` (new sword) |
| Key in space | Episode 0 key | Episode 0 key (kept - it is the one design that matches) |
| Everything else | new | new (unchanged) |

No `mc/` restyled-1984 clip and no Episode 0 look clip remains except the key close-up (same key design as the new one).

### 2. Voices - every line is now a 1984 voice clone
- All 48 lines are voiced by **ElevenLabs voice clones made from 1984 series audio** (S01E01 for narrator, Keith, Allura, Hunk,
  Zarkon, Lance, Pidge; S01E03 for Coran and Lotor/Bocar). No preset voices remain.
- Clones were rebuilt from **longer samples** (Keith 37 s, narrator 30 s, Lance 27 s, Lotor 22 s, Pidge 22 s, Zarkon 13 s,
  Coran 12 s, Allura 6 s, Hunk 3 s) instead of the first 5-11 s pass.
- **Lip-synced lines**: the existing 33 lip-sync clips were re-voiced with ElevenLabs Voice Changer (speech-to-speech) using the
  1984 clone, so the mouth shapes still match the audio exactly (`ref/sts84/`).
- **Voice-over lines**: regenerated with the 1984 clones (`ref/tts84/`).
- **Level-matched**: every voice file is normalised to the same active-speech level before the mix, so quiet lines no longer
  disappear under the music (v2 had lines at -30 dB).
- Pitch check: clones sit in the right register (Zarkon clone 122 Hz, narrator 113-124 Hz vs 1984 121 Hz, Keith 167-184 vs 235,
  Allura 171 vs 198, Lance 134 vs 192). They are the same voice *family*, not identical - 480p source audio limits the match.

### 3. Music - the original 1984 theme, not a generated bed
- The music bed is now the **original 1984 series theme from S01E01** (`ref/sfx84/theme1984.wav`, 70 s, looped across the episode
  and sitting under the dialogue at -22 LUFS), not the ElevenLabs-generated score.
- The 1984 SFX library is used where the action matches: the 1984 **lightning** cue on the formation shots, the 1984
  **sword ignition** cue on the Blazing Sword ignition, and the 1984 **slash** cue on the overhead / clash / finisher beats
  (`ref/sfx84/*.wav`, cut from the official 1984 reference clips). Other one-shots are still generated.

### 4. Timeline (287.9 s, 52 shots)
Cold open 0:00-0:28 (battle / Sven's cradle / deck / Zarkon / Lotor / title) - Act 1 0:28-2:03 (key, deck, Allura, probe, Manticore,
launch) - Act 2 2:03-4:02 (formation, throw, Vault, fleet, charge, shield, sword, face) - Act 3 4:02-4:29 (Vault wakes, vehicles,
Vehicle Voltron, two Defenders) - Tag 4:29-4:48 (Coran, Keith, key, end card).

## Still open (next pass)
- **Motion quality** is still AI animation; the 1984 beats are re-staged, not hand-drawn.
- **Lotor's voice** is a Bocar (S01E03) clone; Lotor has too few clean 1984 lines to clone.
- **Hunk's clone** uses 3.3 s of audio - the weakest sample.
- **SFX** are a mix of 1984 cues (lightning, ignite, slash) and generated one-shots; the full 1984 SFX library is not rebuilt.
- **The music is the 1984 theme looped**, not a scored cue cut to each beat.
- Lip-synced clips are 720p Intone upscaled to 1080p.
- Fan-made; 1984 designs, voices and music are World Events Productions IP.
