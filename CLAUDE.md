# Notes for Claude

Get Off My Dacha is an arcade SAM-site game in a single file, `play/index.html`. The root `index.html` is the landing page that GitHub Pages serves. No build step, no libraries.

## Design intent

- Arcade, not simulation. The owner finds SAM Simulator far too detailed.
- Each missile generation must feel different to use, and must make a previously untouchable target reachable. Show the player a target they cannot hit before giving them the system that can.
- Every missile keeps a job after the next one arrives: S-75 for formations at middle distance, S-125 for low targets, S-200 for far ones. If one becomes pointless, that is a bug.
- Enemies with a special role must have a visible effect. The jammer hides distant targets, slows S-125 locks and makes the S-75 wobble. The AWACS lets each jet dodge one missile. The yellow line under the hearts names the active effect.
- Tone: dry and cheeky, delivered by General Pomidorov. Nobody dies; every pilot parachutes out complaining.

## Owner feedback so far

- Loved: unboxing the S-125, the S-200's arrival, the strap-on boosters separating in a cross, the dithering, the tone.
- Disliked and fixed: slow early waves, two waves that felt the same, too many formations, a last wave that was too hard, explosions that sounded like tom-toms (caused by a falling sine tone) or had static (caused by sample-rate reduction, coarse quantising and clipping).

## Code map (`play/index.html`, in order)

1. Page, styles and console markup.
2. Renderer: `raster`, `flush`, `puff` (dithered discs), `present` (final dither), `dusk` (day and night palettes).
3. Models in `MD`, built with `box`, `beam`, `loft`, `tube` and `foil`. Local +z is forward, except the tractor, which faces +x. `inst` draws one.
4. Land, then `SYS` (missile envelopes), `KIND` (enemies) and `WAVES`.
5. Sound: `SFX`, looping layers in `loops`, tunes in `TUNE`. Explosions are generated once into `L.bang`.
6. Action: `fire`, `kill`, `spawn`, `step` (all game logic).
7. Flow: `brief`, `start`, `end`, `unbox`. The wave picker (`openWaves`, `skipTo`) pauses the game; `brief` must set everything a wave needs, since any wave can follow any other.
8. Drawing and scope.
9. The manual: the animated briefing for each system (`PAGES`, one entry each, with shared drawing pieces above it). Design in `docs/briefings.md`.
10. Input and main loop.

Distances are game units: z is range from the site, y is altitude. An aircraft's nose follows `atan2(vx, vz)`, and it banks on sideways acceleration, not on speed.

`window.dacha` is a small hook for tests. Keep it working.

## Checking changes

- Run `python tests/balance.py`. As a guide, the "steady" player should win nearly every run and usually keep 3 to 5 hearts (wave 7 is the tightest). The "clumsy" one should sometimes fail from wave 4 on.
- Look at screenshots after visual changes, at desktop size and about 390 px wide.
- The game lowers its own resolution when drawing takes over 16 ms a frame, so watch triangle counts.
