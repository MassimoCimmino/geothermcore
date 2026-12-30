"""Scientific models and numerical methods for geothermal energy systems.

Geothermcore is an open-source Python library for modelling borehole heat
exchangers, borefields and their hydraulic networks.

The library is designed for interoperability with numerical computing
libraries implementing the Python Array API standard.
"""

from __future__ import annotations

from importlib.metadata import version as _version

__version__ = _version("geothermcore")

__all__ = ["__version__"]
