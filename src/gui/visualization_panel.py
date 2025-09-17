"""
Visualization panel for the coordinate system and rectangle display.
Uses matplotlib with tkinter integration.
"""

import tkinter as tk
from tkinter import ttk
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import threading, time

class VisualizationPanel:
    def __init__(self, parent):
        self.parent = parent
        self.frame = ttk.LabelFrame(parent, text="Coordinate System Visualization", padding="5")

        self.fig = Figure(figsize=(6, 6), dpi=100)
        self.ax = self.fig.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.fig, self.frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        self.is_rotating = False
        self.rotation_thread = None

        # keep fixed axes
        self._xlim = (-20, 20)
        self._ylim = (-20, 20)
        self.setup_plot()

    def setup_plot(self):
        self.ax.clear()
        self.ax.set_xlim(*self._xlim)
        self.ax.set_ylim(*self._ylim)
        self.ax.grid(True, alpha=0.3)
        self.ax.set_xlabel('X'); self.ax.set_ylabel('Y')
        self.ax.set_title('Rectangle Visualization')
        self.ax.set_aspect('equal')
        self.ax.plot(0, 0, 'ko', markersize=6, label='Origin (0,0)')
        self.ax.legend()
        self.canvas.draw()

    def draw_rectangle(self, vertices, color='green', alpha=0.3):
        if vertices is None:
            self.setup_plot(); return
        self.ax.clear()
        # re-draw static axes
        self.setup_plot()
        # close path
        closed = np.vstack([vertices, vertices[0]])
        self.ax.plot(closed[:,0], closed[:,1], 'o-', color=color, linewidth=2, markersize=8, label='Rectangle')
        self.ax.fill(closed[:,0], closed[:,1], color=color, alpha=alpha)
        for i, v in enumerate(vertices):
            self.ax.annotate(f'P{i+1}', (v[0], v[1]), xytext=(5,5), textcoords='offset points', fontsize=10, fontweight='bold')
        self.canvas.draw()

    def start_rotation_animation(self, rectangle_math, angle_step, interval_ms, pivot, color='green', callback=None):
        if self.is_rotating: return
        self.is_rotating = True

        def animate():
            while self.is_rotating:
                try:
                    vertices = rectangle_math.rotate(angle_step, pivot)
                    self.parent.after(0, lambda: self.draw_rectangle(vertices, color))
                    if callback: self.parent.after(0, callback)
                    time.sleep(interval_ms / 1000.0)
                except Exception as e:
                    print(f"Animation error: {e}"); break

        self.rotation_thread = threading.Thread(target=animate, daemon=True); self.rotation_thread.start()

    def stop_rotation_animation(self):
        self.is_rotating = False
        if self.rotation_thread: self.rotation_thread.join(timeout=1.0)

    def get_frame(self):
        return self.frame
