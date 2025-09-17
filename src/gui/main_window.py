# src/gui/main_window.py
"""
Main application window that coordinates all panels and operations.
"""

import tkinter as tk
from tkinter import ttk, messagebox

from src.gui.visualization_panel import VisualizationPanel
from src.gui.settings_panel import SettingsPanel
from src.gui.code_panel import CodePanel
from src.core.rectangle_math import RectangleMath
from src.core.code_generator import CodeGenerator


class MainWindow:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Interactive Rectangle Manipulation Tool")
        self.root.geometry("1400x800")

        # Core state
        self.rectangle_math = RectangleMath()
        self.code_generator = CodeGenerator()
        self.current_color = "green"

        self._build_ui()

    # ---------------- UI ----------------
    def _build_ui(self):
        # Top-level horizontal split: left (visualization) | right (settings+code)
        main_paned = ttk.PanedWindow(self.root, orient="horizontal")
        main_paned.pack(fill="both", expand=True, padx=5, pady=5)

        # Left side: visualization
        left = ttk.Frame(main_paned)
        main_paned.add(left, weight=2)

        self.visualization_panel = VisualizationPanel(left)
        self.visualization_panel.get_frame().pack(fill="both", expand=True)

        # Right side: vertical split -> settings (top) | code (bottom)
        right = ttk.PanedWindow(main_paned, orient="vertical")
        main_paned.add(right, weight=1)

        # Make settings taller by default (weight=3) and code a bit smaller (weight=2)
        settings_frame = ttk.Frame(right)
        right.add(settings_frame, weight=3)

        self.settings_panel = SettingsPanel(settings_frame, self._handle_action)
        self.settings_panel.get_frame().pack(fill="both", expand=True)

        code_frame = ttk.Frame(right)
        right.add(code_frame, weight=2)

        self.code_panel = CodePanel(code_frame)
        self.code_panel.get_frame().pack(fill="both", expand=True)

        # Status bar
        self.status_var = tk.StringVar(value="Ready — create a rectangle to get started")
        ttk.Label(self.root, textvariable=self.status_var, relief="sunken").pack(side="bottom", fill="x")

    # ------------- Controller -------------
    def _handle_action(self, operation: str, **kwargs):
        try:
            if operation == "create":
                self._create_rectangle(kwargs["points"])
            elif operation == "color":
                self._change_color(kwargs["color"])
            elif operation == "translate":
                self._translate(kwargs["delta_x"], kwargs["delta_y"])
            elif operation == "scale":
                self._scale(kwargs["scale_factor"])
            elif operation == "start_rotation":
                self._start_rotation(kwargs["pivot_text"], kwargs["angle_step"], kwargs["interval"])
            elif operation == "stop_rotation":
                self._stop_rotation()
            elif operation == "reset":
                self._reset()
        except Exception as e:
            messagebox.showerror("Error", f"Operation failed: {e}")
            self.status_var.set(f"Error: {e}")

    # ------------- Actions -------------
    def _create_rectangle(self, points):
        p1, p2, p3 = points
        vertices = self.rectangle_math.create_rectangle_from_3_points(p1, p2, p3)

        self.code_generator.reset()
        self.code_generator.set_rectangle_creation(p1, p2, p3, vertices)
        self.code_generator.set_color(self.current_color)

        color_value = self.settings_panel.get_color_value(self.current_color)
        self.visualization_panel.draw_rectangle(vertices, color_value)

        self.settings_panel.update_coordinates(vertices)
        self.settings_panel.update_pivot_options(self.rectangle_math.get_pivot_options())
        self.code_panel.update_code(self.code_generator.get_current_code())
        self.status_var.set("Rectangle created")

    def _change_color(self, color_name: str):
        self.current_color = color_name
        self.code_generator.set_color(color_name)

        vertices = self.rectangle_math.get_vertices()
        if vertices is not None:
            self.visualization_panel.draw_rectangle(vertices, self.settings_panel.get_color_value(color_name))
            self.settings_panel.update_coordinates(vertices)

        self.code_panel.update_code(self.code_generator.get_current_code())
        self.status_var.set(f"Color changed to {color_name}")

    def _translate(self, dx: float, dy: float):
        vertices = self.rectangle_math.translate(dx, dy)
        self.code_generator.add_translation(dx, dy)

        self.visualization_panel.draw_rectangle(vertices, self.settings_panel.get_color_value(self.current_color))
        self.settings_panel.update_coordinates(vertices)
        self.settings_panel.update_pivot_options(self.rectangle_math.get_pivot_options())
        self.code_panel.update_code(self.code_generator.get_current_code())
        self.status_var.set(f"Moved by ({dx}, {dy})")

    def _scale(self, scale_factor: float):
        vertices = self.rectangle_math.scale(scale_factor)
        self.code_generator.add_scaling(scale_factor)

        self.visualization_panel.draw_rectangle(vertices, self.settings_panel.get_color_value(self.current_color))
        self.settings_panel.update_coordinates(vertices)
        self.settings_panel.update_pivot_options(self.rectangle_math.get_pivot_options())
        self.code_panel.update_code(self.code_generator.get_current_code())
        self.status_var.set(f"Scaled to {scale_factor*100:.0f}%")

    def _start_rotation(self, pivot_text: str, angle_step: float, interval: int):
        # Resolve pivot from label
        pivot = (0.0, 0.0)
        for name, pt in self.rectangle_math.get_pivot_options():
            if name == pivot_text:
                pivot = pt
                break

        color_value = self.settings_panel.get_color_value(self.current_color)
        self.visualization_panel.start_rotation_animation(
            self.rectangle_math, angle_step, interval, pivot, color_value, callback=self._on_rotation_frame
        )
        self.status_var.set(f"Rotating around {pivot_text} by {angle_step}° every {interval} ms")

    def _on_rotation_frame(self):
        vertices = self.rectangle_math.get_vertices()
        if vertices is not None:
            self.settings_panel.update_coordinates(vertices)

    def _stop_rotation(self):
        self.visualization_panel.stop_rotation_animation()

        # Record a single rotation step in the generated code so users see the matrix
        pivot = self.rectangle_math.get_pivot_options()[0][1] if self.rectangle_math.get_pivot_options() else (0.0, 0.0)
        angle_step = self.settings_panel.angle_step_var.get()
        self.code_generator.add_rotation(angle_step, pivot)
        self.code_panel.update_code(self.code_generator.get_current_code())
        self.status_var.set("Rotation stopped")

    def _reset(self):
        self.rectangle_math.reset()
        vertices = self.rectangle_math.get_vertices()
        if vertices is not None:
            self.visualization_panel.draw_rectangle(vertices, self.settings_panel.get_color_value(self.current_color))
            self.settings_panel.update_coordinates(vertices)
            self.settings_panel.update_pivot_options(self.rectangle_math.get_pivot_options())
        self.status_var.set("Rectangle reset to original position")
