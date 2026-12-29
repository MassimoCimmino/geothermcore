from __future__ import annotations

import importlib.metadata

import geothermcore as m


def test_version() -> None:
    assert importlib.metadata.version("geothermcore") == m.__version__
