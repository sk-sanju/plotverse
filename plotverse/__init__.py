"""Plotverse: Unified data analysis and visualization interface."""

from __future__ import annotations

from . import core, theme
from .core import *  # noqa: F401, F403
from .core import __all__ as _core_all
from .theme import dark_mode, light_mode

__version__ = "0.1.0"

__all__ = [*_core_all, "dark_mode", "light_mode", "theme", "__version__"]
