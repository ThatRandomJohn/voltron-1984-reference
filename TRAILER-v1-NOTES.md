# Voltron '84 - The Next Chapter: trailer v1

File: `Voltron-84-Trailer-v1.mp4` - 70.0 s, 1920x1080, 24 fps, H.264 + AAC stereo, -15.8 LUFS.
Poster: `trailer-poster.jpg` (gold hero frame). Raw pieces: `trailer-shots/` (23 generated shots),
`trailer-audio/` (music + 9 narration lines), `panels/` (storyboard frames).

## What was built

Every storyboard shot was animated with Higgsfield **Kling 3.0 Omni** (image reference -> 5 s clip,
sound off), two shots in `pro` mode (1080p): Keith's cockpit and the final hero pull-back. All other
shots came back 1280x720 and were upscaled to 1080p in the edit. Then each clip was trimmed to its
storyboard duration and given a subtle push/pan/shake, and all 24 segments were assembled in order.

Audio: one 90 s instrumental score (ElevenLabs Music v2.5) cut to 70 s, and 9 narration lines
(ElevenLabs voice "John") placed on the timeline. Music ducked under the voice; master -15.8 LUFS.

## Shots fixed during the build (as asked)

| Board | Problem | Fix |
|---|---|---|
| 16 Robeast sword | sword entered from the frame edge, not the hand | regenerated as `16b_robeast_sword` (hilt clearly gripped) |
| 17 Blazing Sword ignite | blade read as a beam, no hilt | regenerated as `17b_sword_ignite` (hilt in both hands, star flare) |
| 19 sword ray | thin blade, oversized green forearm | regenerated as `19b_sword_ray` (long blade, rays behind) |
| 10 / 21 same hero pose | - | 21 now has lightning on the shoulders and a pull-back; 22 is a 1080p version of the gold hero |

## Timeline

| Time | Shot |
|---|---|
| 0.0-4.0 | Earth orbit, five lions streak up |
| 4.0-7.0 | Keith cockpit push-in (1080p) |
| 7.0-10.0 | Allura cockpit push-in |
| 10.0-13.5 | Five-pilot split screen |
| 13.5-16.5 | Robeast roar |
| 16.5-20.0 | Bolkar axe leap |
| 20.0-23.0 | Breath beam hit |
| 23.0-26.5 | Five lions in colour columns |
| 26.5-29.0 | Lightning cocoon |
| 29.0-33.0 | Voltron in lightning |
| 33.0-35.0 | Star panel |
| 35.0-38.0 | Face reveal, eyes ignite |
| 38.0-41.0 | Gold hero |
| 41.0-43.5 | Flight |
| 43.5-46.0 | Sun disc |
| 46.0-48.5 | Robeast raises sword |
| 48.5-51.5 | Blazing Sword ignition |
| 51.5-54.0 | Overhead swing |
| 54.0-56.0 | Sword ray |
| 56.0-59.5 | Finisher slash + explosion |
| 59.5-62.5 | Hero pull-back with lightning |
| 62.5-65.5 | Title card |
| 65.5-67.5 | 1080p gold hero |
| 67.5-70.0 | End card |

## Known limits (honest)

- **720p sources:** 21 of 23 video shots were generated at 1280x720 (Kling std) and upscaled in the
  edit; only Keith and the final hero are native 1080p. A 1080p pass (pro mode, 10 credits per 5 s)
  is the next quality step.
- **Clip length:** Kling returns 5 s; shots longer than 5 s were trimmed (all are <= 4 s) and shots
  shorter than 5 s were cut; no shot needed extension.
- **No sound effects:** only music + voice. Roar, beam, sword hum and explosion are missing; the
  SFX model (`mirelo_text_to_sfx_2`, ~1.9 credits per clip) can add them.
- **Motion is gentle:** camera moves and secondary animation; no new choreography. The finisher shot
  is an explosion rather than a sword impact.
- **Voice:** one synthetic narrator (ElevenLabs "John"); the five-pilot unison line is not voiced.
- **No lip-sync:** pilot shots are not driven by the narration.
- **Rights:** fan-made concept; 1984 designs are World Events Productions IP.

## Cost

56 credits (storyboard pass) + 3 fix boards (6) + 23 video shots (~158) + music (13.1) + 9 TTS
lines (1.4) = ~235 credits; balance 579.2.
