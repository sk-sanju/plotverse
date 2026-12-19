# Contributing to Plotverse

Thank you for considering contributing to **Plotverse**! Contributions of all
kinds — bug reports, documentation improvements, test coverage, and new
features — are welcome.

By participating in this project, you agree to abide by the
[Code of Conduct](CODE_OF_CONDUCT.md).

---

## Ways to Contribute

- **Report bugs or request features:** Open an issue on
  [GitHub Issues](https://github.com/sk-sanju/plotverse/issues) with clear
  reproduction steps, your Python version, and package versions (`pandas`,
  `matplotlib`, `seaborn`).
- **Improve documentation:** Clarify examples, fix typos, or expand guides in
  [README.md](README.md).
- **Submit code or tests:** Fix bugs, improve test coverage, or propose
  enhancements via pull requests.

---

## Development Setup

Plotverse requires **Python 3.9+**.

1. Fork and clone the repository:

   ```bash
   git clone https://github.com/sk-sanju/plotverse.git
   cd plotverse
   ```

2. Create a virtual environment and install development dependencies:

   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate

   pip install -e ".[dev]"
   ```

3. Run the test suite:

   ```bash
   pytest -v
   ```

---

## Project Structure

```text
plotverse/
├── plotverse/
│   ├── __init__.py       # Top-level exports and __version__
│   ├── core/
│   │   └── __init__.py   # Pandas, plt_*, and sns_* bindings
│   └── theme/
│       └── __init__.py   # dark_mode() and light_mode() helpers
├── tests/
│   ├── test_imports.py
│   └── test_plotting_and_themes.py
├── pyproject.toml
├── LICENSE
└── README.md
```

---

## Pull Request Guidelines

- Create a focused branch from `main` for each change.
- Keep functions clean, documented, and consistent with existing module
  structure.
- Add or update tests in `tests/` for any bug fix or new behavior, and verify
  `pytest -v` passes locally.
- Do not commit generated artifacts (`dist/`, `build/`, `*.egg-info/`).
- Avoid mutating upstream library attributes (such as `pandas.__all__`) or
  leaking unrelated stdlib symbols into `plotverse`.

---

## License

By contributing to Plotverse, you agree that your contributions will be
licensed under the [MIT License](LICENSE).
