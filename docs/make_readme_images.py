"""Make the pictures shown in the README.

- banner.gif: a wide banner that shows a new tessellation every 2.5
  seconds, cycling through all three shapes
- example-*.png: the output of each command line example
- tile-size-*.png: the output of the --tile-area examples
- example-rainbow.png and example-rainbow-soft.png: the --rainbow and
  --rainbow soft examples

Run from the repository root:

    uv run docs/make_readme_images.py
"""

import contextlib
import io
import random
import tempfile
from pathlib import Path

from PIL import Image

from tessellate import make_tessellation
from tessellate.cli import main

FOLDER = Path(__file__).parent / "images"
SECONDS_PER_FRAME = 2.5
SHAPES = [3, 4, 6]  # triangles, squares, hexagons
DPI = 100  # sharp in the README, but still small files

# Command line examples: (file name, options as typed in the README).
# --out and --name are replaced so the pictures land in FOLDER.
CLI_EXAMPLES = [
    ("example-default", []),
    ("example-count", ["-h", "--count", "3"]),
    ("example-triangles", ["--sides", "triangles", "-d", "12", "4"]),
    (
        "example-squares",
        ["-s", "--width", "4", "--height", "4", "--dpi", "200"],
    ),
]

# Tile size examples: (file name, options as typed in the README)
TILE_SIZE_EXAMPLES = [
    ("tile-size-1", ["-t", "-d", "12", "4", "--tile-area", "0.08"]),
    ("tile-size-2", ["-h", "-d", "12", "4", "--tile-area", "1.6"]),
]


def run_cli(options, name, dpi=DPI):
    """Run the command line with options, saving name.png in FOLDER."""
    # Use dpi, unless the example sets its own
    if "--dpi" not in options:
        options = [*options, "--dpi", str(dpi)]
    with contextlib.redirect_stdout(io.StringIO()):  # quiet
        main([*options, "--out", str(FOLDER), "--name", name])


def make_gif(path, shapes, **options):
    """Save a GIF with one tessellation per frame.

    shapes lists the number of sides for each frame. options are passed
    on to make_tessellation.
    """
    frames = []
    with tempfile.TemporaryDirectory() as tmp:
        for i, sides in enumerate(shapes):
            png = Path(tmp) / f"frame-{i}.png"
            # exact_width keeps every frame the same size
            make_tessellation(png, sides=sides, exact_width=True, **options)
            with Image.open(png) as image:
                frames.append(image.convert("RGB").quantize(colors=64))
    frames[0].save(
        path,
        save_all=True,
        append_images=frames[1:],
        duration=round(SECONDS_PER_FRAME * 1000),
        loop=0,  # repeat forever
    )


if __name__ == "__main__":
    random.seed(2026)  # the same pictures every run
    FOLDER.mkdir(parents=True, exist_ok=True)
    for old in FOLDER.glob("*.png"):
        old.unlink()
    make_gif(FOLDER / "banner.gif", SHAPES * 3, height=3, dpi=50)

    for name, options in CLI_EXAMPLES:
        run_cli(options, name)

    for name, options in TILE_SIZE_EXAMPLES:
        run_cli(options, name)

    # Made last, so the pictures above stay the same. Both use the same
    # random choices, so only the colours differ.
    before_rainbow = random.getstate()
    for name, style in [
        ("example-rainbow", []),
        ("example-rainbow-soft", ["soft"]),
    ]:
        random.setstate(before_rainbow)
        run_cli(["-h", "--rainbow", *style], name)
    print(f"Saved the README pictures in {FOLDER}")
