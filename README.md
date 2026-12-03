[![Tests](https://img.shields.io/github/actions/workflow/status/stellaprins/tessellate/test_and_deploy.yml?branch=main&label=tests)](https://github.com/stellaprins/tessellate/actions/workflows/test_and_deploy.yml)
[![Docs](https://img.shields.io/github/actions/workflow/status/stellaprins/tessellate/docs_build_and_deploy.yml?branch=main&label=docs)](https://github.com/stellaprins/tessellate/actions/workflows/docs_build_and_deploy.yml)
[![Python](https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-blue)](https://github.com/stellaprins/tessellate/blob/main/pyproject.toml)
[![Licence](https://img.shields.io/badge/licence-BSD--3--Clause-orange)](LICENSE)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit)](https://github.com/pre-commit/pre-commit)

![A tessellation banner that changes every 2.5 seconds](docs/source/_static/readme/banner.gif)

# tessellate

Make random tessellation banners and pictures with regular polygons: triangles, squares or hexagons.

Each picture gets its own random palette, and tiles that share a side never have the same colour.

## How it works

Each picture uses one of the three regular polygons that can tessellate on their own: equilateral triangles, squares or regular hexagons.

### Palette

Each picture gets its own palette of 4 to 6 colours:

- **Hue:** a random main colour on the colour wheel, from 0 to 1 (e.g. 0 is red, 0.33 green and 0.66 blue).
- **Spread:** how far each colour may drift from the main hue: 0.15, 0.35 or 0.5.
- **Lightness:** evenly spaced between 0.15 and 0.95, where 0 is black and 1 is white.
- **Saturation:** random between 0.5 and 1, where 0 is grey and 1 is full colour.

### Neighbours

Tiles that share a side always have different colours. The tiles are coloured one by one, each picking at random from the palette colours that its neighbours don't already use.

> [!NOTE]
> **Interesting to know**
>
> With four colours, hexagons can form regular patterns despite the random
> choice. The hexagons are coloured row by row, so after the first row and
> column, three neighbours of each hexagon already have a colour:
>
> - If those neighbours use two different colours, one of the two remaining
>   colours is picked at random.
> - If they use three different colours, only one colour is left, so there
>   is no choice.
>
> These forced choices can reinforce patterns that are already there and
> create patches of regular colouring.

### Size and edges

By default the tiles are scaled to cover roughly the same area, so triangles, squares and hexagons look similar in size and the width is nudged a little so the edges of the created image fall on whole or half tiles. To keep the exact width instead, see [Exact width](#exact-width).

## Make a tessellation

You only need [uv](https://docs.astral.sh/uv/). It installs Python and everything else for you.

```bash
uvx --from git+https://github.com/stellaprins/tessellate tessellate
```

This saves `tessellation.png` in the current folder. Running it again replaces that file.

<img src="docs/source/_static/readme/example-default.png" width="799" height="200" alt="A random tessellation banner">

To use `tessellate` without `uvx --from ...` every time, install it once:

```bash
uv tool install git+https://github.com/stellaprins/tessellate
```

### Examples

Three hexagon tessellations, each with its own palette, saved as `hexagons-01.png`, `hexagons-02.png` and `hexagons-03.png`:

```bash
tessellate -h --count 3 --name hexagons
```

<img src="docs/source/_static/readme/example-count-01.png" width="799" height="200" alt="The first hexagon banner">
<img src="docs/source/_static/readme/example-count-02.png" width="799" height="200" alt="The second hexagon banner">
<img src="docs/source/_static/readme/example-count-03.png" width="799" height="200" alt="The third hexagon banner">

A 12 by 4 inch banner of triangles, saved as `banners/header.png` (the `banners` folder is made if needed):

```bash
tessellate --sides triangles -d 12 4 --out banners -n header
```

<img src="docs/source/_static/readme/example-triangles.png" width="596" height="200" alt="A banner of triangles">

A 4 by 4 inch square of squares at 200 dots per inch (800 by 800 pixels), saved as `tessellation.png`:

```bash
tessellate -s --width 4 --height 4 --dpi 200
```

<img src="docs/source/_static/readme/example-squares.png" width="200" height="200" alt="A square of squares">

`-t`, `-s` and `-h` are short for `--sides triangles`, `--sides squares` and `--sides hexagons` (or `--sides 3`, `4` and `6`). To see all options, run:

```bash
tessellate --help
```

## Use it in Python

```python
from tessellate import make_tessellation

make_tessellation(
    "small-triangles.png", width=12, height=4, sides=3, tile_area=0.08
)
make_tessellation(
    "large-hexagons.png", width=12, height=4, sides=6, tile_area=1.6
)
```

This saves `small-triangles.png` and `large-hexagons.png` in the current folder:

<img src="docs/source/_static/readme/tile-size-1.png" width="598" height="200" alt="A banner of small triangles">
<img src="docs/source/_static/readme/tile-size-2.png" width="616" height="200" alt="A banner of large hexagons">

The `width` and `height` are in inches. For `sides`, use 3 for triangles, 4 for squares or 6 for hexagons, or leave it out for a random shape. The `tile_area` sets the size of one tile in square inches (default 0.28).

### Exact width

The two pictures above are not quite the same width, although both ask for 12 inches. By default the width is nudged so the left and right edges fall on whole or half tiles. Small triangles only need a tiny nudge (11.96 inches), but large hexagons need a bigger one (12.31 inches).

To keep the exact width, add `exact_width=True`. The tiles stay the same, and the edges are cut through them instead, the same way on both sides:

```python
make_tessellation(
    "large-hexagons.png",
    width=12,
    height=4,
    sides=6,
    tile_area=1.6,
    exact_width=True,
)
```

Default (12.31 inches wide):

<img src="docs/source/_static/readme/tile-size-2.png" width="616" height="200" alt="Large hexagons, with the width nudged to fit the tiles">

With `exact_width=True` (exactly 12 inches wide):

<img src="docs/source/_static/readme/exact-width.png" width="600" height="200" alt="The same large hexagons, cut at exactly 12 inches">

On the command line, use `--exact-width`:

```bash
tessellate -h -d 12 4 --exact-width
```

All pictures in this README are made by [`docs/make_readme_images.py`](docs/make_readme_images.py).

## Licence

BSD 3-Clause. See [LICENSE](LICENSE).

## Acknowledgements

This package was set up with the [cookiecutter-python-package](https://github.com/neuroinformatics-unit/python-cookiecutter) template from the [Neuroinformatics Unit](https://neuroinformatics.dev/).
