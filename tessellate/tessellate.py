"""Draw a tessellation and save it as an image."""

import random

import matplotlib

matplotlib.use("Agg")  # draw to files only, no window
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import RegularPolygon  # noqa: E402

from .palette import random_palette  # noqa: E402
from .tiling import colour_tiles, fit_to_banner, tile_positions  # noqa: E402

SHAPE_NAMES = {3: "triangles", 4: "squares", 6: "hexagons"}


def make_tessellation(
    path,
    width=24,
    height=6,
    tile_area=0.28,
    dpi=150,
    sides=None,
    exact_width=False,
):
    """Create a tessellation and save it as a PNG image.

    width and height are the image dimensions in inches.

    tile_area is the area of a single polygon in square inches.
    sides is 3 (triangle), 4 (square) or 6 (hexagon).
    If not specified, the shape is chosen at random.
    exact_width: by default, the width is adjusted slightly so that
    the left and right edges align neatly with the tile boundaries.
    Set this to True to preserve the exact width, for example when
    creating a square image. The left and right edges will then
    mirror each other.

    Returns the name of the chosen shape.
    """
    sides = sides or random.choice([3, 4, 6])
    radius, fitted_width, column = fit_to_banner(
        sides, width, height, tile_area
    )
    positions = tile_positions(sides, radius, fitted_width, height)
    # Note: hexagons with only four colours can lock into regular
    # patterns (see the blog post).
    palette = random_palette()
    tiles = colour_tiles(sides, radius, positions, palette)

    if exact_width:
        # Centre the picture on a clean line, so both sides are cut the
        # same way
        centre = round(width / 2 / column) * column
        left = centre - width / 2
    else:
        width, left = fitted_width, 0

    fig, ax = plt.subplots(figsize=(width, height))
    for x, y, rotation, colour in tiles:
        ax.add_patch(
            RegularPolygon(
                (x, y),
                sides,
                radius=radius,
                orientation=rotation,
                color=colour,
                linewidth=0,
            )
        )
    ax.set(xlim=(left, left + width), ylim=(0, height), aspect="equal")
    ax.axis("off")
    plt.subplots_adjust(0, 0, 1, 1)  # no white border
    plt.savefig(path, dpi=dpi)
    plt.close(fig)
    return SHAPE_NAMES[sides]
