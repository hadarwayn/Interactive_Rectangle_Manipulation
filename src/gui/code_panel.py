"""
Code display panel showing generated Python/NumPy code.
"""

import tkinter as tk
from tkinter import ttk, scrolledtext
from tkinter import messagebox
import pyperclip

class CodePanel:
    def __init__(self, parent):
        self.parent = parent
        self.frame = ttk.LabelFrame(parent, text="Generated Python Code", padding="5")
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the user interface components."""
        
        # Button frame
        button_frame = ttk.Frame(self.frame)
        button_frame.pack(fill="x", pady=(0, 5))
        
        ttk.Button(button_frame, text="Copy Code", 
                  command=self.copy_code).pack(side="left", padx=(0, 5))
        ttk.Button(button_frame, text="Clear Code", 
                  command=self.clear_code).pack(side="left")
        
        # Code text area
        self.code_text = scrolledtext.ScrolledText(
            self.frame, 
            height=25,
            width=50,
            font=("Consolas", 10),
            wrap=tk.NONE
        )
        self.code_text.pack(fill="both", expand=True)
        
        # Initial message
        self.update_code("# No rectangle defined yet.\n# Please create a rectangle by entering 3 points.")
        
    def update_code(self, code):
        """Update the displayed code."""
        self.code_text.delete(1.0, tk.END)
        self.code_text.insert(1.0, code)
        
        # Auto-scroll to bottom
        self.code_text.see(tk.END)
    
    def copy_code(self):
        """Copy code to clipboard."""
        try:
            code = self.code_text.get(1.0, tk.END)
            pyperclip.copy(code)
            messagebox.showinfo("Success", "Code copied to clipboard!")
        except ImportError:
            # Fallback if pyperclip not available
            code = self.code_text.get(1.0, tk.END)
            self.parent.clipboard_clear()
            self.parent.clipboard_append(code)
            messagebox.showinfo("Success", "Code copied to clipboard!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to copy code: {str(e)}")
    
    def clear_code(self):
        """Clear the code display."""
        self.code_text.delete(1.0, tk.END)
        self.code_text.insert(1.0, "# Code cleared.")
    
    def get_frame(self):
        """Get the frame widget."""
        return self.frame