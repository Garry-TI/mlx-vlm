"""Compatibility layer for mlx_vlm.utils.

This package re-exports everything from the historical ``utils.py`` module so
existing imports such as ``from mlx_vlm.utils import prepare_inputs`` continue to
work. It also exposes ``pdf_to_images`` from ``mlx_vlm.utils.pdf_io`` for
package-style imports.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

# Load the legacy utils.py module and mirror its public API.
_UTILS_PATH = Path(__file__).resolve().parent.parent / "utils.py"
_SPEC = importlib.util.spec_from_file_location("mlx_vlm._legacy_utils", _UTILS_PATH)
_utils_module = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(_utils_module)

# Register the legacy module under a dedicated name to avoid re-import work.
sys.modules.setdefault("mlx_vlm._legacy_utils", _utils_module)

__all__ = []

if hasattr(_utils_module, "__all__"):
    export_names = list(_utils_module.__all__)
else:
    export_names = [name for name in dir(_utils_module) if not name.startswith("_")]

for name in export_names:
    globals()[name] = getattr(_utils_module, name)
    __all__.append(name)

# Re-export pdf_to_images from the sibling module.
from .pdf_io import pdf_to_images  # noqa: E402

if "pdf_to_images" not in __all__:
    __all__.append("pdf_to_images")

