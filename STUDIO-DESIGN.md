# Lion Force Studio - agentic studio design (draft v0.1)

Goal: an agent-run studio that takes the 72-episode 1984 Lion Force archive (plus the 18 reference clips),
studies its animation grammar, and produces new episodes at higher visual quality with stronger
storytelling and a continuity bible that lets the show evolve (new technology for Voltron, new
antagonists, new formats).

This is a design, not a built system. Each phase names the agent, its inputs, its output artifact
and how we know it worked.

## 0. Source of truth (already collected)

- Google Drive: `My Drive/Voltron 1984 - Lion Force (Full Series)/`
  - `S01E01 ... S02E20` - 72 episodes, 640x480, H.264, English, named in broadcast order.
  - `Reference Clips/` - 18 clips, 1920x1080, 24 fps, English audio, cut from the official 1080p uploads.
- `SHOT-BREAKDOWN.md` - clip-relative and source timestamps for formation, Blazing Sword, and 7 battles.
- Provenance: archive.org item `voltron-lion-force` (72 episodes) and YouTube channel `@Voltron`
  (official 1080p uploads; clip source timestamps are in the breakdown).

Rights note: this is World Events Productions' IP. Everything below is for study and for the
fan/game project; a commercial release needs a license.

## 1. What the studio has to learn from the archive

Five analysis agents run once over the 72 episodes and produce a machine-readable bible:

| Agent | Input | Output |
|---|---|---|
| Shot detector | all 72 episodes | `shots.json`: start/end frame, palette, motion energy, cut type |
| Style analyst | sampled frames per shot | `style.json`: palette per scene type, line weight, shading steps, background treatment, speed-line styles |
| Beat tagger | shots + audio | `beats.json`: formation, sword draw, finisher, pilot cutaway, villain reveal, base attack, comic relief |
| Character bible | shots tagged with a character | `characters.json`: Lion/Voltron/Robeast/pilot designs, proportions, colour chips, signature poses |
| Script analyst | episode subtitles + beats | `structure.json`: cold open, threat, pilot problem, formation, fight, finisher, tag; recurring lines ("Form feet and legs...") |

The first pass can be done on the existing Mac with ffmpeg scene detection plus frame sampling;
the 1080p reference clips are the ground truth for style because the episodes are 480p.

## 2. The production pipeline (one episode)

Every stage is an agent with a typed hand-off file. Nothing moves on until the previous file passes
its check.

1. **Showrunner** - owns the season arc and the canon. Writes `episode-brief.json`: premise,
   which pilot is the emotional centre, which Robeast, what Voltron learns, what changes in canon.
2. **Story room** - writes a beat sheet (7-9 beats) and a script with the 1984 cadence (narrator
   open, pilot banter, Coran/Allura stakes, formation call-out, sword call-out, tag). Output:
   `script.md` + `beats.json`.
3. **Continuity keeper** - checks the script against `canon.json`: no character knows something
   they have not learned, tech upgrades have a cost and a first appearance, dead Robeasts stay dead.
4. **Design** - Robeast, new Lion tech, new locations. Output: colour keys, orthographic sheets,
   material notes. New tech must be drawn as a modification of the existing Voltron silhouette,
   not a new robot.
5. **Boards** - one board per shot with camera, pose, and timing in frames at 24 fps, using the
   reference clips for the formation and sword beats. Output: `boards.json` + animatic.
6. **Layout + animation** - 3D or 2D rigs. The existing project already has articulated Lion,
   Voltron, sword, and Robeast rigs; the studio reuses them and adds new parts.
7. **FX** - lightning cocoons, colour columns, chest star flare, blade ignition, rays, hit flashes,
   smoke. These are the identity of the show; they should be authored as reusable, parameterised
   effects, not per-shot work.
8. **Lighting / comp** - three stock backdrops (space embers, gold sunburst, blue speed lines)
   plus scene-specific ones. Output: graded frames.
9. **Sound** - narrator VO, pilot VO, Robeast roars, sword hum, the formation call-out. A music
   bed in the 1984 synth-orchestral idiom.
10. **Editor** - assembles, checks rhythm against the beat sheet, and produces a 22-minute cut.
11. **Critic panel** - three reviewers: a style reviewer (does it look like the same show at higher
    fidelity?), a story reviewer (does the pilot arc land?), and a rules reviewer (does it respect
    canon and the tech economy?). They score against the reference clips and the previous episode.
    A failed score sends the episode back to the named stage, not to the top.

## 3. How the show evolves

- `canon.json` is append-only. Every episode adds facts: new tech, new allies, new enemies, scars
  on the Castle, changes to the Lions. The Showrunner can only use facts that exist, or propose a
  new fact with a cost.
- **Tech tree** - Voltron upgrades are nodes (e.g. Blazing Sword variants, Lion combination
  modes, shield tech, flight pack). Each node needs: an in-story discovery, a first-use episode,
  a drawback, and a visual change that the Design agent has drawn. No upgrade is free.
- **Antagonist ladder** - Robeasts come from a roster with power tiers, signature weapons, and
  weaknesses already established on screen, so a fight can be won by cleverness rather than a
  bigger sword.
- **Formats** - the same studio can produce: 22-minute episodes, 90-second shorts, "Robeast file"
  lore cards, and in-game cutscenes that drop straight into the browser game.

## 4. What "higher quality" means (measurable)

- **Visual**: 1080p/4K, consistent line and colour model, 24 fps animation on twos where the
  original does, richer lighting and FX, no off-model frames. Check: side-by-side frames with the
  reference clips, plus a style-consistency score.
- **Story**: each episode has one clear pilot arc, one escalation, one cost. Check: the story
  reviewer's rubric and a viewer test.
- **Continuity**: zero contradictions with `canon.json`. Check: automated fact diff.
- **Production**: hours and dollars per finished minute, tracked per stage.

## 5. Phasing

- **P0 (now)** - archive + reference clips + breakdown + this design. Done when the full series is
  in Drive and the breakdown is reviewed.
- **P1** - run the five analysis agents over the 72 episodes; produce `canon.json`, `style.json`,
  `beats.json`, `structure.json`.
- **P2** - a 60-90 second proof-of-concept: re-create the formation + sword draw at 1080p using
  the existing rigs, graded against the reference clips. This is the first real quality test.
- **P3** - one full new episode with the pipeline, a critic pass, and a public "before/after"
  comparison against the 1984 footage.
- **P4** - season mode: the Showrunner plans 13 episodes with a tech tree and an antagonist ladder;
  the studio runs them in parallel with continuity checks between episodes.

## 6. Decisions needed from you

1. **Style target**: cel-shaded 2D that looks like a restored 1984 film, or 3D that keeps the 1984
   designs? (The game is 3D; the show could be either.)
2. **Who is the studio for**: internal proof-of-concept first, or a public series from episode one?
3. **Rights**: study/fan project, or pursue a license before P3?
4. **Budget and compute**: local Mac only for P1-P2, or cloud render for P3+?
