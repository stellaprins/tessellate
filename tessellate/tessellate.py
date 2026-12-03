"""Draw a tessellation and save it as an image."""

import random

# Figure draws straight to a file, without pyplot or a window
from matplotlib.figure import Figure
from matplotlib.patches import RegularPolygon

from .palette import rainbow_palette, random_palette
from .tiling import colour_tiles, fit_to_banner, tile_positions

SHAPE_NAMES = {3: "triangles", 4: "squares", 6: "hexagons"}
RAINBOW_STYLES = ["bright", "soft"]


def make_tessellation(
    path,
    width=24,
    height=6,
    tile_area=0.28,
    dpi=150,
    sides=None,
    exact_width=False,
    rainbow=None,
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
    rainbow: use the six rainbow pride flag colours instead of a random
    palette: "bright" (or True) for bright colours, or "soft" for
    lighter, softer colours.

    Returns the name of the chosen shape.
    """
    if rainbow is True:
        rainbow = "bright"
    if rainbow and rainbow not in RAINBOW_STYLES:
        raise ValueError(
            f"rainbow must be one of {', '.join(RAINBOW_STYLES)}, "
            f"not {rainbow!r}"
        )
    sides = sides or random.choice([3, 4, 6])
    radius, fitted_width, column = fit_to_banner(
        sides, width, height, tile_area
    )
    positions = tile_positions(sides, radius, fitted_width, height)
    # Note: hexagons with only four colours can lock into regular
    # patterns (see the blog post).
    if rainbow:
        palette = rainbow_palette(soft=rainbow == "soft")
    else:
        palette = random_palette()
    tiles = colour_tiles(sides, radius, positions, palette)

    if exact_width:
        # Centre the picture on a clean line, so both sides are cut the
        # same way
        centre = round(width / 2 / column) * column
        left = centre - width / 2
    else:
        width, left = fitted_width, 0

    fig = Figure(figsize=(width, height))
    ax = fig.add_subplot()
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
    fig.subplots_adjust(0, 0, 1, 1)  # no white border
    fig.savefig(path, dpi=dpi)
    return SHAPE_NAMES[sides]
