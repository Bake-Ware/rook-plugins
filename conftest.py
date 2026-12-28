"""The plugins' tests run against a Rook checkout: they start real Rook hubs and use Rook's own test helpers.

Point ROOK_CHECKOUT at one (default: a `rook` folder beside this repository), then run `pytest`."""

import os
import pathlib
import sys

import pytest

HERE = pathlib.Path(__file__).resolve().parent
ROOK = pathlib.Path(os.environ.get("ROOK_CHECKOUT") or HERE.parent / "rook").expanduser().resolve()
os.environ["ROOK_CHECKOUT"] = str(ROOK)
if not (ROOK / "hub" / "rook_hub").is_dir():
    raise SystemExit(f"The plugins' tests need a Rook checkout: set ROOK_CHECKOUT (looked in {ROOK}).")
for part in ("protocol/python", "hub", "core/python", "tests"):
    sys.path.insert(0, str(ROOK / part))
sys.path.insert(0, str(HERE / "tests"))


@pytest.fixture(autouse=True)
def no_desktop(monkeypatch):
    """Every test runs as a machine with no desktop, as Rook's own do (its tests/conftest.py)."""
    for name in ("WAYLAND_DISPLAY", "DISPLAY"):
        monkeypatch.delenv(name, raising=False)
