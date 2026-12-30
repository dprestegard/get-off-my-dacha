# The manual: a briefing for each missile system

Status: **built**, all three. The sound cues have not been judged by ear.

## The idea

The General's own copy of the operator's manual. Each system gets one short animated page set: live 3D "photographs" from the game's renderer taped onto squared paper, clean vector drawings that ink themselves in, and his red pencil on top.

Each briefing runs 10 to 15 seconds in three beats, then waits on its last frame.

| Beat | Time | Picture | Job |
|---|---|---|---|
| 1. Behold | 0 to 3.5 s | Full-screen 3D of the real launcher, name plate and nickname stamp | Make the arrival feel like an event |
| 2. What is inside | 3.5 to 9 s | Cutaway drawing with four callouts, 3D turntable photo, short spec list | Show how this missile differs from the others |
| 3. What it does | 9 to 14.5 s | Range and height diagram (same shape as the scope), 3D film of the same shot | Teach the one rule for using it, and the one thing it cannot do |

## Where they play

- S-75: after **Report for duty**, before wave 1.
- S-125: after the "A parcel!" unboxing card, before wave 5.
- S-200: after "A very large parcel", before wave 8.

On its own, each briefing plays once per page load, so retries and new games do not sit through it. **Skip** (or Escape) is always there, and **Again** appears at the end. With reduced motion on, drawings appear complete instead of drawing themselves.

Any briefing can also be read on demand: **Skip ahead** (the title card, the wave name, or Esc), then **Or read the manual**. It leads on to the first wave that has that system (1, 5 or 8), so it leaves the wave you were on.

## What is in each

### S-75, "The Big One"

1. The launcher swings up its missile. "Comrade. The S-75. I have read the manual. Most of page one."
2. Cutaway: warhead ("frankly ridiculous"), radio ears, fuel and acid, booster. Red pencil rings the warhead: "my favourite bit".
3. Your sight leads, the missile rides the line to it, one bang takes three bombers. A jet then strolls underneath: too low.

### S-125, "The Quick One"

1. The sides of the crate fall flat around four stubby missiles on one mount. "This one is short. So is its temper."
2. Cutaway: two solid stages with star-shaped holes, a nose with its own opinions. "Rails: four. I counted. Twice." Red pencil on the booster: "no acid! progress."
3. The lock box closes on a jet, the missile steers itself while your sight moves to the next one. The new envelope drops almost to the grass, over the dashed S-75 one. A high bomber is left for the S-75. "Lock. Fire. Forget. I have been forgetting for years."

### S-200, "The Long One"

1. The missile is too big for the picture, so the camera backs away twice. The train is still parked behind it. "It came with its own train. I have kept the train."
2. Cutaway with the boosters sliding off the core, a turntable photo with all four leaving in a cross, and the big radar lighting the nose. "four! neighbour will be thrilled."
3. The beam reaches all the way to the gramophone. The sight drifts, the line frays, and it recovers. Everything near and low is hatched out: "S-75 and S-125 still have jobs." "Hold the beam on him. ALL the way. No sneezing."

## Still to decide

- Does the manual-page look suit the game, or should it be closer to the turquoise console?

## Code

`play/index.html`, section "the manual". `PAGES[k]` holds one system: length, timed cues (speech and sound), and `hero`, `plate`, `anatomy` and `action` drawing functions; the pieces they share (name plate, facts, callouts, chart, envelope) sit just above. `manual(k, then)` clears the sky and sets which systems are owned, so it can follow any point in the game. For testing, `dacha.manual(k)` replays one (0, 1 or 2).
