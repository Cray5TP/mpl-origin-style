"""Make matplotlib figures look like publication-ready OriginLab graphs in one line."""
from .core import CYCLE, DOUBLE, SINGLE, STYLE_PATH, figsize, use
from .check import Issue, check
from .helpers import break_axis, double_y, export, inset, label_panels, stack

__version__ = "0.1.0"
__all__ = ["use", "figsize", "check", "Issue", "stack", "break_axis", "inset",
           "label_panels", "double_y", "export", "SINGLE", "DOUBLE", "CYCLE", "STYLE_PATH"]
