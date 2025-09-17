# src/gui/scrollable_frame.py
import tkinter as tk
from tkinter import ttk

class ScrollableFrame(ttk.Frame):
    """
    A minimal scrollable frame:
      container = ScrollableFrame(parent)
      inner = container.interior  # put your content in .interior
      container.pack(fill="both", expand=True)
    """
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)

        self.canvas = tk.Canvas(self, highlightthickness=0)
        self.vsb = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.vsb.set)

        self.vsb.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.interior = ttk.Frame(self.canvas)
        self._win = self.canvas.create_window((0, 0), window=self.interior, anchor="nw")

        # Keep scrollregion and width in sync
        self.interior.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.bind("<Configure>", lambda e: self.canvas.itemconfig(self._win, width=e.width))

        # Mouse wheel support (Windows/Linux)
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)     # Windows
        self.canvas.bind_all("<Button-4>", lambda e: self.canvas.yview_scroll(-1, "units"))  # Linux up
        self.canvas.bind_all("<Button-5>", lambda e: self.canvas.yview_scroll( 1, "units"))  # Linux down

    def _on_mousewheel(self, event):
        # On Windows event.delta is multiples of 120
        self.canvas.yview_scroll(-int(event.delta/120), "units")
