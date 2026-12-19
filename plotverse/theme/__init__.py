"""Theme helpers for Plotverse charts."""

from __future__ import annotations

import matplotlib.pyplot as plt
import seaborn as sns

__all__ = ["dark_mode", "light_mode"]


def dark_mode() -> None:
    """Apply a dark background theme with Seaborn darkgrid styling."""
    plt.style.use("default")
    sns.set_theme(style="darkgrid")
    plt.style.use("dark_background")


def light_mode() -> None:
    """Apply a clean light theme with Seaborn whitegrid styling."""
    plt.style.use("default")
    sns.set_theme(style="whitegrid")
