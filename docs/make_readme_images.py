"""Make the pictures shown in the README.

- banner.gif: a wide banner that shows a new tessellation every 2.5
  seconds, cycling through all three shapes
- example-*.png: the output of each command line example
- tile-size-*.png: the output of the Python example
- exact-width.png: the large hexagons again, with exact_width=True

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

FOLDER = Path(__file__).parent / "source" / "_static" / "readme"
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

# Python examples: (file name, sides, tile_area in square inches)
PYTHON_EXAMPLES = [("tile-size-1", 3, 0.08), ("tile-size-2", 6, 1.6)]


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
        # Use DPI, unless the example sets its own
        dpi = [] if "--dpi" in options else ["--dpi", str(DPI)]
        argv = [*options, *dpi, "--out", str(FOLDER), "--name", name]
        with contextlib.redirect_stdout(io.StringIO()):  # quiet
            main(argv)

    for name, sides, tile_area in PYTHON_EXAMPLES:
        before_last = random.getstate()
        make_tessellation(
            FOLDER / f"{name}.png",
            width=12,
            height=4,
            sides=sides,
            tile_area=tile_area,
            dpi=DPI,
        )

    # The exact_width example: the last Python example again, with the
    # same random choices, so only the cut at the edges differs
    random.setstate(before_last)
    make_tessellation(
        FOLDER / "exact-width.png",
        width=12,
        height=4,
        sides=6,
        tile_area=1.6,
        exact_width=True,
        dpi=DPI,
    )
    print(f"Saved the README pictures in {FOLDER}")
