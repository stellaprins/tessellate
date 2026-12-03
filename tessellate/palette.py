"""Random colour palettes."""

import colorsys
import random


def random_palette(min_colours=4):
    """Make a list of random colours that are easy to tell apart.

    The palette has between min_colours and 6 colours.
    Each colour is an (r, g, b) tuple with values from 0 to 1.
    """
    n_colours = random.randint(min_colours, 6)

    # Hue is the position on the colour wheel, from 0 to 1:
    # 0 = red, 0.33 = green, 0.67 = blue, and back to red at 1.
    main_hue = random.random()

    # Spread is how far each colour may drift from the main hue,
    # in either direction:
    # 0.15 = neighbouring colours, 0.35 = most of the wheel,
    # 0.5 = anywhere on the wheel.
    # (0.5 is the most it can be: half a turn either way already
    # covers the whole wheel.)
    spread = random.choice([0.15, 0.35, 0.5])

    # Lightness goes from 0 (black) to 1 (white). Each colour gets its
    # own lightness, evenly spaced between 0.15 (dark) and 0.95 (light).
    darkest, lightest = 0.15, 0.95
    lightness_levels = [
        darkest + (lightest - darkest) * i / (n_colours - 1)
        for i in range(n_colours)
    ]
    random.shuffle(lightness_levels)

    # Build each colour from its own hue, lightness and saturation
    palette = []
    for lightness in lightness_levels:
        # % 1 wraps around the wheel
        hue = (main_hue + random.uniform(-spread, spread)) % 1
        # 0 = grey, 1 = full colour
        saturation = random.uniform(0.5, 1)
        palette.append(colorsys.hls_to_rgb(hue, lightness, saturation))
    return palette
