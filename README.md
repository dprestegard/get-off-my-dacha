# Get Off My Dacha

An arcade game about running a Cold War missile site that guards a general's holiday home. It has ten short waves, chunky low-poly 3D in the style of early-90s flight sims, and a great deal of dithering.

![The night delivery](docs/night-delivery.png)

## Play

Play it at <https://dprestegard.github.io/get-off-my-dacha/>, or open `play/index.html` in a modern browser. There is nothing to build or install. The two fonts come from Google Fonts, and the game falls back to system fonts offline.

| Action | Control |
|---|---|
| Aim | Mouse, arrow keys or WASD; drag on a touchscreen |
| Fire | Click, Space or the Fire button |
| Choose S-75 / S-125 / S-200 | 1 / 2 / 3 |
| Radar on or off | R |
| Skip ahead to a wave or a missile briefing | The wave name at the top left, or Esc |
| Sound | M |

## The missiles

Each one covers a gap that the others leave.

- **S-75**: steer it by holding the sight on the target. Its huge warhead takes out whole formations at middle distance. It cannot reach anything low.
- **S-125**: hold the sight near a target until it locks, then fire and forget. Short range, but it reaches almost to the ground.
- **S-200**: lock, fire, and keep the beam on the target for the whole flight. Very long range, and useless against anything low or close.

The numbers are tuned for play and are not a simulation of the real systems.

## Under the hood

The whole game is one HTML file with no libraries: a software 3D renderer (z-buffer, Gouraud shading, textures, haze and ordered dithering), code-built models, and sound synthesised with Web Audio.

`tests/balance.py` plays the waves with a scripted player to check that they can be won and to measure how hard they are.

    pip install playwright
    playwright install chromium
    python tests/balance.py
