# Plotverse

[![PyPI](https://img.shields.io/pypi/v/plotverse)](https://pypi.org/project/plotverse/)
[![Python](https://img.shields.io/pypi/pyversions/plotverse)](https://pypi.org/project/plotverse/)
[![GitHub tag](https://img.shields.io/github/v/tag/sk-sanju/plotverse?label=github)](https://github.com/sk-sanju/plotverse/releases)

> **One library to rule them all — Pandas + Matplotlib + Seaborn**

---

## Overview

**Plotverse** is a unified Python library combining:

- **Pandas** — full data manipulation capabilities directly at the top level (`pv.DataFrame`, `pv.read_csv`, etc.)
- **Matplotlib** — `pyplot` APIs exposed with the `plt_` prefix (`pv.plt_plot`, `pv.plt_subplots`, etc.)
- **Seaborn** — visualization APIs exposed with the `sns_` prefix (`pv.sns_heatmap`, `pv.sns_lineplot`, etc.)

It provides a single, consistent namespace for data analysis and visualization.

---

## Installation

Requires **Python 3.9+**.

```bash
pip install plotverse
```

---

## Usage

```python
import plotverse as pv

df = pv.DataFrame({
    "x": [1, 2, 3, 4],
    "y": [4, 5, 6, 8],
})

pv.plt_plot(df["x"], df["y"])
pv.plt_title("Sample Line Plot")
pv.plt_show()

pv.sns_heatmap(df.corr(), annot=True)
pv.plt_show()
```

---

## Themes

Themes can be imported from `plotverse.theme` or called directly from `plotverse`:

```python
from plotverse.theme import dark_mode, light_mode

dark_mode()
# Switch back to light mode
light_mode()
```

Or via the top-level module:

```python
import plotverse as pv

pv.dark_mode()
pv.light_mode()
```

---

## Features

- Unified namespace combining **Pandas**, **Matplotlib**, and **Seaborn**
- Access `matplotlib.pyplot` APIs using the `plt_` prefix without leaking stdlib internals
- Access `seaborn` APIs using the `sns_` prefix
- Built-in `dark_mode()` and `light_mode()` theme helpers
- Clean `from plotverse import *` support without mutating upstream `pandas.__all__`

---

## Development

```bash
pip install -e ".[dev]"
pytest -v
```

---

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.
