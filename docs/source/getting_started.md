# Getting started

You only need [uv](https://docs.astral.sh/uv/). It installs Python and everything else for you.

## From the command line

Make a random banner, without installing anything:

```bash
uvx --from git+https://github.com/stellaprins/tessellate tessellate
```

Some options:

```bash
tessellate --count 10                 # ten banners
tessellate --sides hexagons           # only hexagons (or --sides 6)
tessellate -t                         # triangles; -s squares, -h hexagons
tessellate -d 4 4                     # a square picture, 4 by 4 inches
tessellate --out banners --name logo  # save as banners/logo.png
tessellate --help                     # all options
```

The script prints the shape and file location of every picture it makes.

## In Python

```python
from tessellate import make_tessellation

make_tessellation("my-tessellation.png", width=24, height=6, sides=6)
```

The `width` and `height` are in inches. For `sides`, use 3 for triangles, 4 for squares or 6 for hexagons, or leave it out for a random shape.
