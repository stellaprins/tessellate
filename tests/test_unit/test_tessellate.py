from math import isclose

import pytest
from PIL import Image

from tessellate import (
    fit_to_banner,
    make_tessellation,
    rainbow_palette,
    random_palette,
)
from tessellate.cli import main


def test_palette_size():
    palette = random_palette()
    assert 4 <= len(palette) <= 6


@pytest.mark.parametrize("soft", [False, True])
def test_rainbow_palette(soft):
    palette = rainbow_palette(soft=soft)
    assert len(palette) == 6
    assert all(0 <= value <= 1 for colour in palette for value in colour)


def test_rainbow_soft_differs():
    assert rainbow_palette(soft=True) != rainbow_palette()


@pytest.mark.parametrize(
    "options",
    [
        ["--rainbow"],
        ["-r"],
        ["--rainbow", "bright"],
        ["--rainbow", "soft"],
        ["-r", "soft"],
    ],
)
def test_cli_rainbow(tmp_path, capsys, options):
    main([*options, "-h", "-d", "4", "2", "--out", str(tmp_path)])
    assert capsys.readouterr().out.startswith("hexagons:")


def test_cli_rainbow_unknown_style(tmp_path):
    with pytest.raises(SystemExit):
        main(["--rainbow", "pastel", "--out", str(tmp_path)])


def test_rainbow_unknown_style(tmp_path):
    with pytest.raises(ValueError, match="rainbow must be one of"):
        make_tessellation(tmp_path / "test.png", rainbow="Soft")


@pytest.mark.parametrize("sides", [3, 4, 6])
def test_width_is_whole_columns(sides):
    _, width, column = fit_to_banner(sides, 24, 6, 0.28)
    assert isclose(width / column, round(width / column))


def test_make_tessellation(tmp_path):
    path = tmp_path / "test.png"
    assert make_tessellation(path, width=4, height=2, sides=6) == "hexagons"
    assert path.exists()


def test_cli(tmp_path, capsys):
    main(["--count", "2", "--height", "2", "--out", str(tmp_path)])
    assert len(list(tmp_path.glob("*.png"))) == 2
    assert "tessellation-01.png" in capsys.readouterr().out


@pytest.mark.parametrize(
    "flag, shape",
    [("-t", "triangles"), ("-s", "squares"), ("-h", "hexagons")],
)
def test_cli_shape_flags(tmp_path, capsys, flag, shape):
    main([flag, "-d", "4", "2", "--out", str(tmp_path)])
    assert capsys.readouterr().out.startswith(f"{shape}:")


@pytest.mark.parametrize("flag", ["-t", "-s", "-h"])
def test_cli_exact_width(tmp_path, flag):
    args = [flag, "-d", "7", "3", "--dpi", "100", "--out", str(tmp_path)]
    main([*args, "--exact-width"])
    with Image.open(tmp_path / "tessellation.png") as image:
        assert image.size == (700, 300)


def test_cli_tile_area(tmp_path):
    # Bigger tiles nudge the width more: 12.31 inches instead of 12
    args = ["-h", "-d", "12", "4", "--dpi", "100", "--out", str(tmp_path)]
    main([*args, "--tile-area", "1.6"])
    with Image.open(tmp_path / "tessellation.png") as image:
        assert image.size[0] == 1231


def test_cli_shape_flags_exclusive(tmp_path):
    with pytest.raises(SystemExit):
        main(["-t", "--sides", "6", "--out", str(tmp_path)])
