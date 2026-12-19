"""Core namespace combining Pandas, Matplotlib (plt_*), and Seaborn (sns_*)."""

from __future__ import annotations

import types as _types
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def _is_package_export(obj: object, package_name: str) -> bool:
    """Return True if obj belongs to package_name rather than a leaked stdlib import."""
    if isinstance(obj, _types.ModuleType):
        return obj.__name__ == package_name or obj.__name__.startswith(f"{package_name}.")
    if callable(obj):
        return getattr(obj, "__module__", "").startswith(package_name)
    obj_module = getattr(type(obj), "__module__", "")
    return obj_module.startswith(package_name) or isinstance(obj, dict)


def _export_prefixed(
    source: _types.ModuleType,
    prefix: str,
    package_name: str,
    namespace: dict[str, object],
    exports: list[str],
) -> None:
    """Bind public attributes of source into namespace with a prefix."""
    for name in dir(source):
        if name.startswith("_"):
            continue
        obj = getattr(source, name)
        if not _is_package_export(obj, package_name):
            continue
        prefixed = f"{prefix}{name}"
        namespace[prefixed] = obj
        exports.append(prefixed)


_pd_names = (
    list(pd.__all__)
    if hasattr(pd, "__all__")
    else [name for name in dir(pd) if not name.startswith("_")]
)

__all__: list[str] = list(_pd_names)
globals().update({name: getattr(pd, name) for name in _pd_names})

_export_prefixed(plt, "plt_", "matplotlib", globals(), __all__)
_export_prefixed(sns, "sns_", "seaborn", globals(), __all__)
