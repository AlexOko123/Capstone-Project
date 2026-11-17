"""Statistical analysis and geometric profiling of latent activations."""

from .difference_magnitude import get_magnitude, detect_outliers, main as run_magnitude_analysis

__all__ = [
    "get_magnitude",
    "detect_outliers",
    "run_magnitude_analysis",
]
