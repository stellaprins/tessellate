"""Make tessellations from the command line.

Examples:
    tessellate                         one random banner
    tessellate --count 10              ten random banners
    tessellate -h                      a banner with hexagons
    tessellate --sides 3               a banner with triangles
    tessellate -s -d 4 4               a 4 by 4 inch picture with squares
    tessellate -h --tile-area 1.6      a banner with large hexagons
    tessellate --rainbow               a banner in rainbow colours
    tessellate --rainbow soft          a banner in soft rainbow colours
"""

import argparse
from pathlib import Path

from .tessellate import RAINBOW_STYLES, make_tessellation

SHAPES = {"triangles": 3, "squares": 4, "hexagons": 6}


def main(argv=None):
    """Read the command line options and make the pictures."""
    # add_help=False frees -h for hexagons; help stays on --help.
    parser = argparse.ArgumentParser(
        prog="tessellate",
        description="Make random tessellation pictures.",
        add_help=False,
    )
    parser.add_argument(
        "--help", action="help", help="show this help message and exit"
    )
    parser.add_argument(
        "--count", type=int, default=1, help="how many pictures to make"
    )
    shape = parser.add_mutually_exclusive_group()
    shape.add_argument(
        "--sides",
        choices=["3", "4", "6", *SHAPES],
        help="3/triangles, 4/squares or 6/hexagons (default: random)",
    )
    shape.add_argument(
        "-t",
        "--triangles",
        dest="sides",
        action="store_const",
        const="3",
        help="use triangles, same as --sides 3",
    )
    shape.add_argument(
        "-s",
        "--squares",
        dest="sides",
        action="store_const",
        const="4",
        help="use squares, same as --sides 4",
    )
    shape.add_argument(
        "-h",
        "--hexagons",
        dest="sides",
        action="store_const",
        const="6",
        help="use hexagons, same as --sides 6",
    )
    parser.add_argument(
        "-d",
        "--dim",
        type=float,
        nargs=2,
        metavar=("WIDTH", "HEIGHT"),
        help="width and height in inches, e.g. -d 12 4",
    )
    parser.add_argument(
        "--width", type=float, default=24, help="width in inches"
    )
    parser.add_argument(
        "--height", type=float, default=6, help="height in inches"
    )
    parser.add_argument(
        "--tile-area",
        type=float,
        default=0.28,
        help="area of one tile in square inches (default: 0.28)",
    )
    parser.add_argument(
        "--exact-width",
        action="store_true",
        help="keep the exact width and cut through the tiles at the edges "
        "(default: nudge the width so the edges fall between tiles)",
    )
    parser.add_argument(
        "-r",
        "--rainbow",
        nargs="?",
        const="bright",
        choices=RAINBOW_STYLES,
        metavar="STYLE",
        help="use rainbow pride flag colours: bright (the default) or soft",
    )
    parser.add_argument("--dpi", type=int, default=150, help="dots per inch")
    parser.add_argument(
        "--out", default=".", help="folder to save the pictures in"
    )
    parser.add_argument(
        "-n", "--name", default="tessellation", help="start of each file name"
    )
    args = parser.parse_args(argv)

    sides = SHAPES.get(args.sides) or (int(args.sides) if args.sides else None)
    width, height = args.dim or (args.width, args.height)

    folder = Path(args.out)
    folder.mkdir(parents=True, exist_ok=True)
    for i in range(1, args.count + 1):
        suffix = f"-{i:02d}" if args.count > 1 else ""
        path = folder / f"{args.name}{suffix}.png"
        shape = make_tessellation(
            path,
            width=width,
            height=height,
            dpi=args.dpi,
            sides=sides,
            tile_area=args.tile_area,
            exact_width=args.exact_width,
            rainbow=args.rainbow,
        )
        print(f"{shape}: {path.resolve()}")


if __name__ == "__main__":
    main()
