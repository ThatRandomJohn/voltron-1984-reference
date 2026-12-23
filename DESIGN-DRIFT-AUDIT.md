# Design-drift audit: Higgsfield Nano Banana Pro restyle vs the 1984 Voltron

Test: `01-hero-sunburst-restyled.png` (2752x1536) restyled from `00-hero-sunburst-1984-source.jpg`
(formation clip, t=1:06.4, hero standing in the gold sunburst).

Verdict: the rendering upgrade works (clean ink, cel shading, rim light, bloom). The
**design fidelity does not** — the model invented a generic super-robot. Do not use this frame
as a design reference until the items below are fixed.

## Must fix (design-breaking)

| # | Element | 1984 | Restyle | Fix |
|---|---|---|---|---|
| 1 | Head / helmet | Lion-head helmet: wide white face-guard, black crown, large **gold horns** on both sides of the head, blue brow band, **two glowing yellow eyes**, white face plate with a stern mouth line | Head is ~30% too small and narrow; reads as Optimus/Gundam. Only one yellow eye is clearly lit; the blue brow reads as a second pair of eyes (this is the "missing eyes"). Left horn is missing; right horn is a thin gold fin. | Use a head close-up from the 1984 footage as a second reference image and state: two symmetric gold horns, two yellow eyes, white face plate, blue brow band. Or better: start from the game's 3D Voltron head, which is on-model. |
| 2 | Chest crest | Shield with **five colour stripes** (red / green / blue / yellow / white) and a gold lion-V emblem | Shield with a gold **cross** on red/blue/green blocks | Pass the crest close-up (formation clip 0:56.0) as a reference; describe "five vertical stripes, gold V-shaped lion emblem, no cross". |
| 3 | Proportions | Boxy, stocky: wide chest, huge forearms, short thick legs, narrow gap between legs | Tall, heroic, long slim legs, pinched waist, small fists — Gundam-like | Lock silhouette: "stocky 1984 proportions, forearms thicker than upper arms, legs one third of height". Overlay the source silhouette at 50% to check. |
| 4 | Arms | Red shoulder, **white upper arm**, red/green forearm, dark hand | Right arm is red from shoulder to fist; left shoulder is green | State per-arm colour order. |
| 5 | Feet | White/blue (right) and white/yellow (left) blocky feet | White feet with green accent strips | Add "no green on feet". |
| 6 | Wings | Red/white wing panels sit symmetrically high on the back/shoulders | Right wing sits high behind the shoulder, left wing sits lower on the shoulder | Symmetry check. |
| 7 | Background | Pure gold/cream sunburst, no floor, no ground shadow | Olive-green sunburst with a glowing floor pool under the feet | "gold sunburst, floating in space, no ground, no shadow". |

## Secondary (quality)

- Line weight is thin and uniform; the 1984 upgrade should keep a bold outer ink line and thinner interior lines.
- Eyes should glow (warm yellow core, soft bloom); they are flat here.
- The face has heavy grey shading that muddies the white plate.
- Belt: star is right, but the belt body should be white with red/black blocks, gold star frame.

## What worked

- Overall finish: clean vector-like edges, two-tone cel shading, rim light, painted background, subtle grain.
- Palette is close (red torso, green left arm, blue/yellow legs) — only the placement details drifted.
- 2 credits per image; 1–2 attempts per shot is affordable.

## Recommended production rule (to avoid drift in every shot)

1. Build one **design sheet** per character (front / 3-4 / side / back, head close-up, crest, belt,
   colour chips, proportion bars). Sources: 1984 key frames + the game's 3D renders.
2. Every restyle/generation call passes: the shot's source frame **plus** the design sheet
   (Nano Banana Pro accepts several image references), and a prompt that lists the 7 fixed items above.
3. Reject and retry any frame that fails the checklist: eyes (2, lit), horns (2), crest stripes,
   arm colour order, feet colour, silhouette ratio, background.
4. For video, use start-image + end-image from approved key frames so the model interpolates
   between two on-model frames rather than inventing.
