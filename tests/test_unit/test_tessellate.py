from math import isclose

import pytest
from PIL import Image

from tessellate import (
    fit_to_banner,
    make_tessellation,
    random_palette,
)
from tessellate.cli import main


def test_palette_size():
    palette = random_palette()
    assert 4 <= len(palette) <= 6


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


def test_cli_shape_flags_exclusive(tmp_path):
    with pytest.raises(SystemExit):
        main(["-t", "--sides", "6", "--out", str(tmp_path)])
