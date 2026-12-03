"""Random tessellation banners and pictures."""

from importlib.metadata import PackageNotFoundError, version

from .palette import random_palette
from .tessellate import make_tessellation
from .tiling import colour_tiles, fit_to_banner, tile_positions

try:
    __version__ = version("tessellate")
except PackageNotFoundError:
    # package is not installed
    pass

__all__ = [
    "make_tessellation",
    "random_palette",
    "colour_tiles",
    "fit_to_banner",
    "tile_positions",
]
