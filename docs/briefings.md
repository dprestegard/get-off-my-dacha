# The manual: a briefing for each missile system

Status: **draft**. The S-75 briefing is a working prototype; the S-125 and S-200 are storyboards only.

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

The unboxing cards stay as they are. **Skip** (or Escape) is always there, and **Again** appears at the end. Each briefing plays once per page load, so retries and new games do not sit through it. With reduced motion on, drawings appear complete instead of drawing themselves.

## Storyboards

### S-75, "The Big One" (prototype)

1. The launcher swings up its missile. "Comrade. The S-75. I have read the manual. Most of page one."
2. Cutaway: warhead ("frankly ridiculous"), radio ears, fuel and acid, booster. Red pencil rings the warhead: "my favourite bit". "Two stages of national pride. One of them falls off."
3. Your sight leads, the missile rides the line to it, one bang takes three bombers. A jet then strolls underneath. "Three! The low ones go underneath. We shall discuss it."

### S-125, "The Quick One"

1. The crate bursts and four stubby missiles stand up on one mount. "This one is short. So is its temper."
2. Cutaway: two solid stages, short fins, a nose with "its own opinions". Spec list: "Rails: four. Count them. I did, twice." Red pencil: "no acid! progress."
3. Lock box closes on a jet (beep), Fire, the missile turns by itself while your sight moves to the next jet. The new envelope drops almost to the grass, over the dashed S-75 one. "Lock. Fire. Forget. I have been forgetting for years."

### S-200, "The Long One"

1. The missile is too big for the picture; the camera has to back away twice. The train is still parked behind it. "It came with its own train. I have kept the train."
2. Exploded view: core, four strap-on boosters peeling off in a cross, the tracking radar. Red pencil on the boosters: "four! neighbour will be thrilled."
3. A beam reaches all the way to the gramophone. Let the sight drift and the line frays. The dead zone under and near is hatched out: "S-75 and S-125 still have jobs." "Hold the beam on him. ALL the way. No sneezing."

## Still to decide

- Does the manual-page look suit the game, or should it be closer to the turquoise console?
- Should wave cards offer **Read the manual** to replay a briefing later?

## Code

`play/index.html`, section "the manual". `PAGES[k]` holds one system: length, timed cues (speech and sound), and `hero`, `plate`, `anatomy` and `action` drawing functions. `manual(k, then)` skips straight to `then` when `PAGES[k]` does not exist yet. For testing, `dacha.manual(0)` replays the S-75 one.
