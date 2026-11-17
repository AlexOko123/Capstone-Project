"""CLI entrypoint and convenience wrapper for scientific hypothesis/conclusion preprocessing.

Delegates directly to `src.preprocessing.clean_pairs`.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Ensure repository root is on sys.path
REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.preprocessing.clean_pairs import (
    build_xy_dataset,
    clean_scientific_text,
    extract_hypothesis_candidate,
    normalize_unicode,
    main,
)

__all__ = [
    "build_xy_dataset",
    "clean_scientific_text",
    "extract_hypothesis_candidate",
    "normalize_unicode",
    "main",
]

if __name__ == "__main__":
    main()
