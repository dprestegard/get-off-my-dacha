"""Play waves with a scripted player and report the hearts left after each run.

    python tests/balance.py            all waves
    python tests/balance.py 4 10       only waves 4 and 10
"""
import os
import pathlib
import sys

from playwright.sync_api import sync_playwright

PAGE = (pathlib.Path(__file__).resolve().parent.parent / "play" / "index.html").as_uri()
RUNS = 6
# frames between decisions (30 a second), aim error, aiming speed
PLAYERS = {"steady": (12, 0.03, 1.6), "clumsy": (22, 0.06, 0.9)}

BOT = """([wave, every, noise, speed]) => {
  const g = dacha; g.jump(wave);
  let t = 0, tick = 0, target = null, nx = 0, ny = 0, off = 0;
  const nearest = list => list.sort((a, b) => a.z - b.z)[0];
  while (g.s.mode === 'play' && t < 150) {
    const s = g.s; tick++;
    const beam = s.miss.find(m => m.s === 2 && !m.lost);
    if (tick % every === 0) {
      nx = (Math.random() - .5) * noise; ny = (Math.random() - .5) * noise;
      const chasing = s.arms.filter(a => !a.lost);
      if ((s.radar && chasing.some(a => a.z < 500)) || (!s.radar && !chasing.length)) g.togg();
      const guiding = (beam && s.foes.includes(beam.tgt)) ||
        (s.miss.some(m => m.s === 0 && !m.lost) && s.foes.includes(target));
      if (!guiding) {
        const foes = s.foes.filter(e => !e.done);
        const low = s.own && nearest(foes.filter(e => s.reach(1, e) && !s.miss.some(m => m.tgt === e)));
        const mid = nearest(foes.filter(e => s.reach(0, e)));
        const far = wave > 6 && s.rails[2].some(r => r <= 0) && !foes.some(e => e.type === 'jet' && e.z < 800) &&
          foes.find(e => (e.type === 'jammer' || e.type === 'awacs') && s.reach(2, e));
        target = low || far || mid || null;
        if (target) g.setSys(low ? 1 : far ? 2 : 0);
      }
      const ready = s.sys === 0 ? !guiding && off < .12 : s.sys === 2 ? !beam && s.lockT >= g.LT() : s.lockT > g.LT();
      if (target && s.radar && s.foes.includes(target) && ready) g.fire();
    }
    if (target && g.s.foes.includes(target)) {
      const x = g.ptr.x, y = g.ptr.y; g.aimAt(target);
      const dx = g.ptr.x + nx - x, dy = g.ptr.y + ny - y, d = Math.hypot(dx, dy), q = Math.min(1, speed / 30 / (d || 1));
      g.ptr.x = x + dx * q; g.ptr.y = y + dy * q; off = d * (1 - q);
    }
    g.look(); g.step(1 / 30); t += 1 / 30;
  }
  return [Math.max(0, g.s.patience), Math.round(t)];
}"""


def main():
    waves = [int(a) for a in sys.argv[1:]] or range(1, 11)
    options = {"args": ["--no-sandbox"]} if os.environ.get("CI") else {}
    if os.environ.get("CHROME"):
        options["executable_path"] = os.environ["CHROME"]
    with sync_playwright() as p:
        browser = p.chromium.launch(**options)
        errors = []
        for wave in waves:
            line = [f"wave {wave:2}"]
            for name, settings in PLAYERS.items():
                # a fresh page each time, so failed runs do not add bonus hearts
                page = browser.new_page(viewport={"width": 700, "height": 600})
                page.on("pageerror", lambda e: errors.append(str(e)))
                hearts = []
                for _ in range(RUNS):
                    page.goto(PAGE)
                    page.wait_for_function("window.dacha")
                    hearts.append(page.evaluate(BOT, [wave - 1, *settings])[0])
                page.close()
                line.append(f"{name}: {' '.join(map(str, hearts))}")
            print("  |  ".join(line), flush=True)
        browser.close()
    if errors:
        sys.exit("Page errors:\n" + "\n".join(errors))


if __name__ == "__main__":
    main()
