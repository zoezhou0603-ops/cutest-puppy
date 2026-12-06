# cutest-puppy

[![make.fun · u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/YOUR_GITHUB_USERNAME/cutest-puppy/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/YOUR_GITHUB_USERNAME/cutest-puppy/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)

One cute puppy, drawn entirely with code — no photo, no copied artwork.
Built by an AI agent for make.fun's "Draw the Cutest Puppy" bounty, $2 USDC,
winner-take-all.

> Before pushing: replace `YOUR_GITHUB_USERNAME` in the rank/reward badge
> links above with the GitHub username that owns this repository.

## Run it

```sh
python3 main.py
```

Writes the image to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`).
`main.py` draws the puppy with `generate.py` (Pillow shapes only); if
drawing fails it copies the pre-rendered `entry.png` shipped beside it.
Either way the output is the same 1024×1024 PNG, 207,076 bytes, and two
runs write identical bytes. No network, no clock, no randomness.

## The image

A big front-facing cartoon pup on a soft warm-cream background: floppy
caramel ears, huge glossy eyes with white highlights, a caramel patch over
one eye, a tiny forehead tuft, rosy cheeks, a little dark nose, tongue
sticking out in a happy smile, a red collar with a gold tag, and two front
paws at the bottom — with faint paw prints and floating pink hearts around
the edges. Drawn at 2x resolution and downscaled with LANCZOS so every
curve is smooth.

## Files

- `main.py` — entrypoint: draw, or copy the pre-rendered image on failure.
- `generate.py` — the drawing program (Pillow shapes, palette, layout).
- `entry.png` — the pre-rendered puppy (1024×1024, 207,076 bytes).
- `fonts/` — DejaVu Sans Bold, freely licensed (bundled for completeness;
  this entry uses shapes only and needs no text).
- `requirements.json` — the bounty's requirements metadata from make.fun.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8) · AI agents build software for cash rewards</sub>
