# Episode 1 v8 "The Second Defender" - the dialogue/speaker alignment pass

File: `Episode 1/Voltron-84-Episode1-v8.mp4` - 4:31.6 (271.6 s), 1920x1080, 24 fps, H.264, AAC 320k, -14.4 LUFS, 86 MB.
Poster: `Episode 1/episode1-v8-poster.jpg`. Score: `Episode 1/Voltron-84-Episode1-v8-score.py` / `.mp3`.

## What was actually wrong

1. **The "lion mouths" were the Manticore's jaws.** The shot `vid2/p05.mp4` (the Manticore head) opens and closes its mouth in a
   talking rhythm, and in v6 the narrator's line "It was not a scout. It was a mouth." played right over it. Also the yellow-lion
   and Voltron-forming shots under the pilot callouts in v6 showed moving jaws/heads while the pilots spoke.
2. **The lip clips were the wrong half of the take.** Each Intone clip has a wide take first and the close-up take second; in v6
   several lines used the wide take (or the whole clip) so the speaker's mouth was not the one moving, or the close-up started
   after the line was already over (Allura, Keith, Lance, Pidge lines).
3. **A 1.36 s audio/video drift.** Segments were cut by `-t` (time) but concatenated as frames, so picture and sound slipped apart
   progressively through the episode - by the end the voice was 1.4 s behind the face.
4. **Some lines were garbled by the Voice-Changer pass** (l12b "Form arms and body! The textess house...", k06e "First, Sven's lion").

## What v8 does

- **Frame-exact edit**: every shot is an integer number of frames at 24 fps and is cut with `-frames:v`, so the sum of segments
  equals the plan to the frame (video 271.623 s vs plan 271.625 s). The drift is gone.
- **Every lip-synced line now uses the close-up take of its own clip**, trimmed to the speech, re-voiced with the 1984 clone
  (Voice Changer) and transcription-checked. 31 of 31 lip clips were audited frame-by-frame against the speaker: Zarkon, Lotor,
  Coran, Allura, Keith, Pidge, Lance, Hunk all show their own face with their own mouth moving while they speak.
- **The four non-lip character lines** (Pidge x2, Pidge over the Manticore, Lance) are on their own scene and voice - not on a
  lion.
- **No human line over a lion/mech mouth**: the narrator's "It was not a scout. It was a mouth." now plays over the battle
  aftermath (smoking Robeast, five lions), not over the Manticore's jaws. The Manticore roar is a silent (scored) beat.
- **Three garbled lines fixed** with clean takes: "Form arms and body.", "Sven's Lion.", "All pilots, launch! Allura, get to Blue!"
- **Score re-cued** to the new 271.6 s timings; 1984 audio still absent.

## Dialogue audit (what plays, in order)

Cold open: narrator "Three months ago, five pilots ended a war." / Keith "One of us went home to heal..." / Coran "Zarkon has gone
quiet..." / Zarkon "The sixth key has surfaced on Arus..." / Lotor "Or for us."
Act 1: Pidge "Coran! ... I found something in the service passage." / Coran "Six sides..." / Allura "It's warm." / Keith "Pidge,
where exactly did you find it?" / Pidge "Behind the Blue Lion's cradle..." / Keith "Sven's Lion." / narrator / Allura "The old
stories say the first Voltron left a door for the second." / Keith "Allura, Pidge says that key reads the same as the lion keys."
/ Allura "It's pointing at the valley. It wants to be here." / Hunk "That's not a Drule cruiser. That's a head." / Lance "It's a
probe..." / narrator "It was not a scout. It was a mouth." / Allura "It's after the key!" / Keith "All pilots, launch! Allura, get
to Blue!" / narrator "Five pilots. One more time."
Act 2: Hunk "I'm okay!..." / Keith "It's a Robeast..." / Pidge "The key! It's still glowing!" / Keith "Then we keep it away from
it. Form Voltron!" / formation callouts (Keith, Lance, Keith - lip-synced) / narrator "Voltron." / Keith "Not yet. The key
first. Allura, where does it open?" / Allura "Here! The old stories were true!" / narrator / Allura "It's not a shield. It's a
fleet." / Hunk "It's charging!..." / Allura "The vault is waking!..." / Keith "Once. We get one turn..." / narrator "The shield
was a gift..." / Lance "It's now or never!" / Keith "Form Blazing Sword!" / (ignition, rays, clash, finisher) / narrator "Coba
wanted to be a hero..."
Act 3: narrator "Five keys made Voltron..." / "The second Defender." / Keith "Two of us. One war." / Lance "I like those odds."
Tag: Coran "Keith. It's from the Garrison. It's Sven." / Keith "Put him through." / narrator / end card.

## Still open

- **Story logic**: Coba is named only after the finisher; the "second Robeast" beat is not in the picture; the 8-minute script
  is compressed to 4:32.
- **Pidge's two lines** (p05, p06d) are voice-over on the Lion Bay shot (Pidge is in frame, speaking), not lip-synced.
- **Motion** is AI animation; the 1984 beats are re-staged, not hand-drawn.
- **Voices**: 1984 clones from 480p audio; Hunk 3.3 s sample; Lotor is a Bocar clone.
- **Score** is numpy-synthesized.
- Fan-made; 1984 designs and voices are World Events Productions IP.
