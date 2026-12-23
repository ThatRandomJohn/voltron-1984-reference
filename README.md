# Voltron 1984 - reference pack

Everything the game agent and the future studio need from the original Lion Force series.

## Where it lives

**Google Drive (off your disk):** `My Drive/Voltron 1984 - Lion Force (Full Series)/`
(reachable from the command line as `hunchdrive:Voltron 1984 - Lion Force (Full Series)`)

```
Voltron 1984 - Lion Force (Full Series)/
  S01E01 ... S01E52, S02E01 ... S02E20  72 episodes, 10.06 GB, 27.9 hours
  Reference Clips/                       18 clips, 1080p, 24 fps, English audio
    01-formation/   6 clips
    02-blazing-sword/ 5 clips
    03-battles/     7 clips
  SHOT-BREAKDOWN.md                     timestamps + what to replicate
  STUDIO-DESIGN.md                       agentic studio design (draft)
  series-manifest.json                   file, duration, airdate per episode
```

The Drive folder is set to stream (files are cloud-only; nothing sits on local disk).
If you want to watch offline: right-click the folder in Finder -> "Available offline".

**Local copy (this folder, 651 MB):** the 18 Reference Clips plus the three documents,
so the game agent can read them without touching Drive.

## What is in the box

- **72 episodes** of *Voltron: Defender of the Universe* (1984, Lion Force), English audio,
  640x480, H.264. Numbered in broadcast order (S01E01-S01E52 = season 1, S02E01-S02E20 = season 2),
  each file named with its episode title.
- **18 reference clips** cut from the official 1080p Voltron channel uploads:
  - `01-formation-*` - the complete formation, broken into cockpit/launch, lightning assembly,
    reveal/stand-off, plus two alternate edits.
  - `02-blazing-sword-*` - the classic draw, the ignition, the slash and aftermath, plus two
    alternate sword fights.
  - `03-battles-*` - the first Robeast battle and six other fights (Rogue Beast, Bolkar,
    Elephant, Prince Evok, Lotor, Haggar's serpent).
- **SHOT-BREAKDOWN.md** - clip-relative timestamps for every beat, what to copy, palette and VFX
  notes. This is the file to hand the game agent first.
- **STUDIO-DESIGN.md** - how an agent-run studio would use all of this to make new episodes.

## Provenance and caveats

- Episodes: archive.org item `voltron-lion-force` (public upload; the series is World Events
  Productions IP). Episode 03 was taken from the same item.
- Reference clips: YouTube channel `@Voltron` (official). Each clip is a trimmed, re-encoded
  copy; source timestamps are in SHOT-BREAKDOWN.md.
- **Checksum note:** episodes S01E20-S01E24 were re-downloaded after the first transfer. They
  decode with no errors, run the full episode length (1396-1400 s) and show the right content,
  but their archive.org MD5s differ from the item's current metadata. If strict checksums matter,
  re-fetch those five from `https://archive.org/download/voltron-lion-force/Episode%20NN.mp4`.
- The 1080p clips are the better visual reference; the 480p episodes are for story, dialogue
  and full-episode context.
- Rights: this is a fan/game reference pack. A commercial release needs a license from World
  Events Productions.

## Suggested first move for the game agent

Read `SHOT-BREAKDOWN.md` sections 1 and 2, watch `01-formation-complete.mp4`,
`02-blazing-sword-full-sequence.mp4` and `03a-first-battle-robeast-full.mp4`, and map the
beat table onto the existing game's formation and sword sequences.
