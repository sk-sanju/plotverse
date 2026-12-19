# Plotverse

[![PyPI](https://img.shields.io/pypi/v/plotverse)](https://pypi.org/project/plotverse/)
[![Python](https://img.shields.io/pypi/pyversions/plotverse)](https://pypi.org/project/plotverse/)
[![GitHub tag](https://img.shields.io/github/v/tag/sk-sanju/plotverse?label=github)](https://github.com/sk-sanju/plotverse/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> **One library to rule them all — Pandas + Matplotlib + Seaborn**

---

## 🚀 Overview

**Plotverse** is a unified Python library that combines the power of:

- 🐼 **Pandas** — full data manipulation capabilities directly at the top level (`pv.DataFrame`, `pv.read_csv`, etc.)
- 📊 **Matplotlib** — `pyplot` APIs available with the `plt_` prefix (`pv.plt_plot`, `pv.plt_subplots`, etc.)
- 🎨 **Seaborn** — visualization APIs available with the `sns_` prefix (`pv.sns_heatmap`, `pv.sns_lineplot`, etc.)

It provides a single, consistent interface for data analysis and visualization.

---

## 📦 Installation

Requires **Python 3.9+**.

```bash
pip install plotverse
```

---

## 🧠 Usage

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

## 🎨 Themes

Themes can be imported from `plotverse.theme` or called directly from `plotverse`:

```python
from plotverse.theme import dark_mode, light_mode

dark_mode()
# Switch back
light_mode()
```

Or via the top-level module:

```python
import plotverse as pv

pv.dark_mode()
pv.light_mode()
```

---

## ⚡ Features

- 🔗 Unified API combining **Pandas**, **Matplotlib**, and **Seaborn**
- 📊 Access `matplotlib.pyplot` functions using the `plt_` prefix without leaking stdlib internals
- 🎨 Access `seaborn` visualization functions using the `sns_` prefix
- 🌗 Built-in `dark_mode()` and `light_mode()` theme helpers
- 🧠 Clean `from plotverse import *` support without mutating upstream `pandas.__all__`

---

## 🛠️ Development

```bash
pip install -e ".[dev]"
pytest -v
```

---

## 🤝 Contributing

Contributions are welcome! Please read our [Contributing Guide](CONTRIBUTING.md) for development setup, project layout, and pull request guidelines.

---

## 📜 Code of Conduct

Everyone interacting in the Plotverse project is expected to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

---

## 🔒 Security

To report a security vulnerability privately, please review our [Security Policy](SECURITY.md).

---

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.
