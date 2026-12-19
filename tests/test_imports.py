from pathlib import Path
import re

import pandas as pd


def test_top_level_exports():
    import plotverse as pv

    assert hasattr(pv, "__version__")
    pyproject = (Path(__file__).resolve().parent.parent / "pyproject.toml").read_text(
        encoding="utf-8"
    )
    match = re.search(r'^version\s*=\s*"([^"]+)"', pyproject, flags=re.MULTILINE)
    assert match is not None
    assert pv.__version__ == match.group(1)

    for attr in (
        "DataFrame",
        "Series",
        "read_csv",
        "plt_plot",
        "plt_subplots",
        "plt_close",
        "plt_style",
        "plt_rcParams",
        "sns_heatmap",
        "sns_lineplot",
        "sns_palettes",
        "dark_mode",
        "light_mode",
        "theme",
    ):
        assert hasattr(pv, attr), f"Missing expected top-level attribute: {attr}"


def test_theme_submodule_imports():
    import plotverse as pv
    from plotverse.theme import dark_mode, light_mode

    assert dark_mode is pv.dark_mode
    assert light_mode is pv.light_mode


def test_all_exports_exist_and_star_import():
    import plotverse as pv
    from plotverse import core

    assert pv.__all__
    for name in pv.__all__:
        assert hasattr(pv, name), f"{name} listed in plotverse.__all__ but missing"

    for name in core.__all__:
        assert hasattr(core, name), f"{name} listed in plotverse.core.__all__ but missing"

    namespace = {}
    exec("from plotverse import *", namespace)
    assert "DataFrame" in namespace
    assert "plt_plot" in namespace
    assert "sns_heatmap" in namespace
    assert "dark_mode" in namespace


def test_pandas_all_not_mutated():
    import plotverse as pv
    from plotverse import core

    assert pv.DataFrame is pd.DataFrame
    assert core.__all__ is not pd.__all__
    assert not any(name.startswith(("plt_", "sns_")) for name in pd.__all__)


def test_no_leaked_stdlib_or_typing_exports():
    import plotverse as pv

    leaked = (
        "plt_AbstractContextManager",
        "plt_Enum",
        "plt_ExitStack",
        "plt_TYPE_CHECKING",
        "plt_annotations",
        "plt_cast",
        "plt_functools",
        "plt_importlib",
        "plt_inspect",
        "plt_logging",
        "plt_np",
        "plt_overload",
        "plt_re",
        "plt_sys",
        "plt_threading",
        "plt_time",
    )
    for name in leaked:
        assert not hasattr(pv, name), f"Unexpected leaked attribute: {name}"
