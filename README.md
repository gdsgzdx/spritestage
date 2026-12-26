# spritestage

Zero-dependency, offline single-file HTML 2D pixel sprite-sheet animator and grid playground. Drop any PNG/WebP sprite sheet—or play with 3 built-in pixel-art animations (Slime Bounce, Knight Run, Fireball)—tweak grid/FPS/zoom, toggle onion-skinning to catch frame jitter, click frames to customize loops, and export CSS `@keyframes` or JSON frame atlases in one click.

One HTML file. Zero installs. Zero build step. Works offline or on GitHub Pages.

![spritestage animated pixel preview](assets/demo.svg)

## What Problem Does This Solve?

When you generate 2D character sheets with AI skills (like `agent-sprite-forge`) or draw pixel art for Godot/Phaser/web games, quickly checking whether frames align and animate smoothly shouldn't require opening a heavy editor or uploading assets to an ad-filled website:

| Without `spritestage` | With `spritestage` | Result |
| :--- | :--- | :--- |
| Opening Unity / Aseprite / Photoshop just to test an 8-frame walk cycle | Double-click `index.html` and drag & drop your PNG | Instant crisp nearest-neighbor pixel animation with auto-guessed grid |
| Subtle 1–2px frame jitter goes unnoticed until it's inside your game | Toggle **Onion Skin** + step frame-by-frame (`<` / `>`) | Previous frame ghosts behind current frame so misalignment pops out immediately |
| Sheet has blank or extra frames at the end of a row | Click any tile on the live sheet grid | Include/exclude individual frames from the playback sequence |
| Writing CSS `steps()` or JSON frame coordinates by hand | Click **Copy CSS** or **Copy JSON Atlas** | Ready-to-paste CSS `@keyframes` or Phaser/Godot-friendly frame JSON |

## Quick Start

No Python, Node, or `npm install` required—just open `index.html` in any modern browser:

```bash
git clone https://github.com/gdsgzdx/spritestage.git
cd spritestage
python -m http.server 8000
```

Then open `http://localhost:8000` (or simply double-click `index.html` directly from your file explorer).

To run the bundled self-check test suite (expected exit code `0`):

```bash
python -m unittest -v test_spritestage.py
```

## Features

- **3 built-in procedural pixel-art demos**: Slime Bounce, Knight Run, and Fireball Cast (also downloadable as PNG sheets to test your own tools).
- **Drag-and-drop PNG / WebP sprite sheets**: Auto-estimates square `(cols, rows)` on drop, with instant manual override.
- **Animator controls**: FPS (1–30), pixel-perfect Zoom (2x–12x), Play/Pause, Step Prev/Next, Loop / Ping-Pong, Flip X, Onion Skinning, and 4 stage backdrops (`Checker`, `Night`, `Meadow`, `Sky`).
- **Interactive frame picker**: Click frames directly on the sheet overview to enable/disable them in your animation loop.
- **1-click export**: Copy CSS `@keyframes` (`steps()`), copy JSON Atlas (`{frame, x, y, w, h, durationMs}`), or download the current sprite sheet PNG.

## Known Limitations

- **Uniform grid sheets only**: Assumes equal-sized cells (`cols × rows`); does not parse variable-size packed texture atlases (e.g. TexturePacker trimmed JSON).
- **No GIF/APNG video encoder**: Exports CSS `@keyframes`, JSON Atlas, and PNG sheets rather than encoding `.gif`/`.mp4` files (keeps the entire app a single zero-dependency HTML file).
- **Client-side memory**: Very large high-resolution sheets (e.g. > 8192×8192) are limited by browser Canvas size caps.
