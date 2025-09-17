# src/__init__.py
"""
Interactive Rectangle Manipulation Tool
Core package for rectangle mathematical operations and GUI components.
"""

__version__ = "1.0.0"
__author__ = "Rectangle Manipulation Tool"

# src/core/__init__.py
"""
Core mathematical operations for rectangle manipulation.
"""

from .rectangle_math import RectangleMath
from .code_generator import CodeGenerator

__all__ = ['RectangleMath', 'CodeGenerator']

# src/gui/__init__.py
"""
GUI components for the rectangle manipulation tool.
"""

from .main_window import MainWindow
from .visualization_panel import VisualizationPanel
from .settings_panel import SettingsPanel
from .code_panel import CodePanel

__all__ = ['MainWindow', 'VisualizationPanel', 'SettingsPanel', 'CodePanel']