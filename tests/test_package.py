from __future__ import annotations

from importlib.metadata import version

from packaging.version import Version

import geothermcore as gtc


def test_version() -> None:
    """Verify that the public version matches the installed distribution."""
    assert gtc.__version__ == version("geothermcore")


def test_version_format() -> None:
    """Verify that the public version is a canonical PEP 440 version."""
    assert isinstance(gtc.__version__, str)
    assert str(Version(gtc.__version__)) == gtc.__version__
