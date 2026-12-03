"""Place and colour the tiles of a tessellation."""

import random
from math import cos, dist, pi, sin

# Triangles look best with at least 3 rows, so they may be a bit smaller
MIN_TRIANGLE_ROWS = 3


def fit_to_banner(sides, width, height, tile_area):
    """Choose the tile size and width so whole rows fit from top to bottom.

    sides is 3 (triangles), 4 (squares) or 6 (hexagons).
    Returns the radius (centre to corner of a tile), the adjusted width,
    and the width of one tile column (the distance between two clean
    places to cut the picture from top to bottom).
    """
    # Start with the radius that gives every tile the right area,
    # whatever its shape
    radius = (2 * tile_area / (sides * sin(2 * pi / sides))) ** 0.5

    # Height of one row of tiles
    if sides == 4:
        row_height = radius * 2**0.5
    else:
        row_height = radius * 1.5

    # Round to a whole number of rows, then resize the tiles so they
    # fill the height exactly
    min_rows = MIN_TRIANGLE_ROWS if sides == 3 else 1
    rows = max(min_rows, round(height / row_height))
    row_height = height / rows
    radius = row_height / 2**0.5 if sides == 4 else row_height / 1.5

    # Squares: cut between two squares. Triangles and hexagons: cut every
    # half tile, which goes straight through the middle of a tile or
    # along the side between two.
    column = radius * 2**0.5 if sides == 4 else radius * 3**0.5 / 2

    # Round the width to a whole number of columns so the right edge
    # is clean too
    width = max(1, round(width / column)) * column
    return radius, width, column


def tile_positions(sides, radius, width, height):
    """List the centre and rotation of every tile, row by row from the bottom.

    The tiles are placed so the edges of the picture fall on clean lines:
    along the sides of squares and triangles, or straight through the
    middle of hexagons.
    """
    if sides == 4:
        # Squares sit on a plain grid
        step_x = step_y = radius * 2**0.5
    else:
        # Triangles and hexagons
        step_x, step_y = radius * 3**0.5, radius * 1.5

    positions = []
    # Start just outside the picture
    for row in range(-1, round(height / step_y) + 2):
        for col in range(-1, round(width / step_x) + 2):
            x, y = col * step_x, row * step_y
            if sides == 4:
                # Move half a square up and right, so the edges run
                # along the sides
                positions.append((x + step_x / 2, y + step_y / 2, pi / 4))
            elif sides == 6:
                # Every other row shifts half a tile
                x += step_x / 2 * (row % 2)
                positions.append((x, y, 0))
            else:
                # Every other row shifts half a tile
                x += step_x / 2 * (row % 2)
                # Lift so the bottom edge runs along a row
                y += radius / 2
                # One triangle pointing up, one pointing down
                positions.append((x, y, 0))
                positions.append((x + step_x / 2, y + radius / 2, pi))
    return positions


def colour_tiles(sides, radius, positions, palette):
    """Give every tile a random colour that none of its neighbours have.

    Returns a list of (x, y, rotation, colour).
    """
    # Tiles that share a side have their centres
    # 2 * radius * cos(pi / sides) apart. Tiles that only touch at a
    # corner are further away. Allow 10% extra for rounding.
    neighbour_distance = 1.1 * 2 * radius * cos(pi / sides)

    tiles = []
    for x, y, rotation in positions:
        # Colours already used by neighbours are not allowed for this tile
        taken = [
            c
            for (other_x, other_y, _, c) in tiles
            if dist((x, y), (other_x, other_y)) < neighbour_distance
        ]
        colour = random.choice([c for c in palette if c not in taken])
        tiles.append((x, y, rotation, colour))
    return tiles
