# src/gui/settings_panel.py
"""
Settings panel with all user controls for rectangle manipulation.
Includes live display of current rectangle coordinates (P1..P4).
"""

import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
from src.gui.scrollable_frame import ScrollableFrame

class SettingsPanel:
    def __init__(self, parent, on_rectangle_change=None):
        self.parent = parent
        self.on_rectangle_change = on_rectangle_change

        # Outer labeled frame users can see/drag in the paned window
        self.wrapper = ttk.LabelFrame(parent, text="Rectangle Settings", padding="6")

        # Scrollable content area inside the wrapper
        self.scroller = ScrollableFrame(self.wrapper)
        self.scroller.pack(fill="both", expand=True)

        # Build all controls into this inner frame:
        self.frame = self.scroller.interior

        self.colors = [
            ("Green","green"),("Red","red"),("Blue","blue"),
            ("Yellow","yellow"),("Orange","orange"),("Purple","purple"),
            ("Pink","pink"),("Cyan","cyan"),("Magenta","magenta"),("Gray","gray")
        ]
        self.coord_labels = []
        self._build_ui()

    def _build_ui(self):
        # 1) Rectangle Definition
        definition = ttk.LabelFrame(self.frame, text="Rectangle Definition", padding="5")
        definition.pack(fill="x", pady=(0,10))

        points = ttk.Frame(definition); points.pack(fill="x")
        self.point_vars = []
        for i in range(3):
            row = ttk.Frame(points); row.pack(fill="x", pady=2)
            ttk.Label(row, text=f"Point {i+1}:", width=8).pack(side="left")
            ttk.Label(row, text="X:", width=2).pack(side="left", padx=(5,0))
            xv = tk.DoubleVar(value=0); ttk.Entry(row, textvariable=xv, width=8).pack(side="left", padx=(0,5))
            ttk.Label(row, text="Y:", width=2).pack(side="left")
            yv = tk.DoubleVar(value=0); ttk.Entry(row, textvariable=yv, width=8).pack(side="left")
            self.point_vars.append((xv,yv))

        # friendly defaults
        self.point_vars[0][0].set(-3); self.point_vars[0][1].set(-1)
        self.point_vars[1][0].set( 2); self.point_vars[1][1].set(-1)
        self.point_vars[2][0].set(-2); self.point_vars[2][1].set( 2)

        ttk.Button(definition, text="Create Rectangle", command=self.create_rectangle).pack(pady=5)

        # 2) Live Coordinates
        coords = ttk.LabelFrame(self.frame, text="Current Coordinates (updates live)", padding="5")
        coords.pack(fill="x", pady=(0,10))
        hdr = ttk.Frame(coords); hdr.pack(fill="x")
        ttk.Label(hdr, text="Vertex", width=8).pack(side="left")
        ttk.Label(hdr, text="X", width=10).pack(side="left")
        ttk.Label(hdr, text="Y", width=10).pack(side="left")
        for i in range(4):
            row = ttk.Frame(coords); row.pack(fill="x", pady=1)
            n = ttk.Label(row, text=f"P{i+1}:", width=8)
            xl = ttk.Label(row, text="—", width=10)
            yl = ttk.Label(row, text="—", width=10)
            n.pack(side="left"); xl.pack(side="left"); yl.pack(side="left")
            self.coord_labels.append((n,xl,yl))

        # 3) Appearance
        appearance = ttk.LabelFrame(self.frame, text="Appearance", padding="5")
        appearance.pack(fill="x", pady=(0,10))
        ttk.Label(appearance, text="Color:").pack(anchor="w")
        self.color_var = tk.StringVar(value="green")
        color_combo = ttk.Combobox(appearance, textvariable=self.color_var,
                                   values=[name for name,_ in self.colors], state="readonly")
        color_combo.pack(fill="x", pady=2)
        color_combo.bind("<<ComboboxSelected>>", self.on_color_change)

        # 4) Transformations (ALWAYS VISIBLE; scroll if too tall)
        xforms = ttk.LabelFrame(self.frame, text="Transformations (Move / Scale / Rotate)", padding="5")
        xforms.pack(fill="x", pady=(0,10))

        # ---- Move ----
        move = ttk.LabelFrame(xforms, text="Move", padding="5")
        move.pack(fill="x", pady=4)
        row = ttk.Frame(move); row.pack(fill="x")
        ttk.Label(row, text="ΔX:", width=4).pack(side="left")
        self.delta_x_var = tk.DoubleVar(value=0.0)
        ttk.Entry(row, textvariable=self.delta_x_var, width=8).pack(side="left", padx=2)
        ttk.Label(row, text="ΔY:", width=4).pack(side="left", padx=(10,0))
        self.delta_y_var = tk.DoubleVar(value=0.0)
        ttk.Entry(row, textvariable=self.delta_y_var, width=8).pack(side="left", padx=2)
        ttk.Button(move, text="Move Rectangle", command=self.move_rectangle).pack(pady=2)

        # ---- Scale ----
        scale = ttk.LabelFrame(xforms, text="Scale", padding="5")
        scale.pack(fill="x", pady=4)
        row = ttk.Frame(scale); row.pack(fill="x")
        ttk.Label(row, text="Scale %:", width=8).pack(side="left")
        self.scale_var = tk.DoubleVar(value=100.0)
        ttk.Entry(row, textvariable=self.scale_var, width=8).pack(side="left", padx=2)
        ttk.Button(scale, text="Scale Rectangle", command=self.scale_rectangle).pack(pady=2)

        # ---- Rotate ----
        rotate = ttk.LabelFrame(xforms, text="Rotate", padding="5")
        rotate.pack(fill="x", pady=4)
        piv = ttk.Frame(rotate); piv.pack(fill="x")
        ttk.Label(piv, text="Pivot:", width=6).pack(side="left")
        self.pivot_var = tk.StringVar(value="Origin (0,0)")
        self.pivot_combo = ttk.Combobox(piv, textvariable=self.pivot_var, state="readonly", width=20)
        self.pivot_combo.pack(side="left", padx=2)

        afr = ttk.Frame(rotate); afr.pack(fill="x", pady=2)
        ttk.Label(afr, text="Step (°):", width=8).pack(side="left")
        self.angle_step_var = tk.DoubleVar(value=5.0)
        ttk.Entry(afr, textvariable=self.angle_step_var, width=6).pack(side="left", padx=2)
        ttk.Label(afr, text="Interval (ms):", width=12).pack(side="left", padx=(10,0))
        self.interval_var = tk.IntVar(value=50)
        ttk.Entry(afr, textvariable=self.interval_var, width=8).pack(side="left", padx=2)

        btns = ttk.Frame(rotate); btns.pack(fill="x", pady=2)
        self.rotate_button = ttk.Button(btns, text="Rotate Rectangle", command=self.start_rotation)
        self.rotate_button.pack(side="left", padx=(0,6))
        self.stop_button = ttk.Button(btns, text="Stop Rotate", command=self.stop_rotation, state="disabled")
        self.stop_button.pack(side="left")

        # Reset
        ttk.Button(self.frame, text="Reset Rectangle", command=self.reset_rectangle).pack(pady=10)

    # ===== live coordinate updates =====
    def update_coordinates(self, vertices: np.ndarray | None):
        if vertices is None or len(self.coord_labels) != 4:
            for _, xl, yl in self.coord_labels: xl.config(text="—"); yl.config(text="—")
            return
        for i in range(4):
            x, y = float(vertices[i,0]), float(vertices[i,1])
            self.coord_labels[i][1].config(text=f"{x:.3f}")
            self.coord_labels[i][2].config(text=f"{y:.3f}")

    # ===== handlers =====
    def create_rectangle(self):
        try:
            points = [(x.get(), y.get()) for (x,y) in self.point_vars]
            if self.on_rectangle_change:
                self.on_rectangle_change('create', points=points)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to create rectangle: {str(e)}")

    def on_color_change(self, _=None):
        if self.on_rectangle_change:
            self.on_rectangle_change('color', color=self.color_var.get())

    def move_rectangle(self):
        try:
            dx, dy = self.delta_x_var.get(), self.delta_y_var.get()
            if self.on_rectangle_change:
                self.on_rectangle_change('translate', delta_x=dx, delta_y=dy)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to move rectangle: {str(e)}")

    def scale_rectangle(self):
        try:
            s = float(self.scale_var.get()) / 100.0
            if self.on_rectangle_change:
                self.on_rectangle_change('scale', scale_factor=s)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to scale rectangle: {str(e)}")

    def start_rotation(self):
        try:
            pivot_text = self.pivot_var.get()
            angle_step = self.angle_step_var.get()
            interval = self.interval_var.get()
            if self.on_rectangle_change:
                self.on_rectangle_change('start_rotation', pivot_text=pivot_text,
                                         angle_step=angle_step, interval=interval)
            self.rotate_button.config(state="disabled")
            self.stop_button.config(state="normal")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to start rotation: {str(e)}")

    def stop_rotation(self):
        if self.on_rectangle_change:
            self.on_rectangle_change('stop_rotation')
        self.rotate_button.config(state="normal")
        self.stop_button.config(state="disabled")

    def reset_rectangle(self):
        if self.on_rectangle_change:
            self.on_rectangle_change('reset')

    def update_pivot_options(self, options):
        self.pivot_combo['values'] = [o[0] for o in options]
        if options: self.pivot_combo.set(options[0][0])

    def get_color_value(self, color_name):
        for name, val in self.colors:
            if name == color_name: return val
        return "green"

    def get_frame(self):
        # return the outer visible frame
        return self.wrapper
