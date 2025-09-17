"""
Python/NumPy code generator.
Generates executable Python code based on rectangle operations.
"""

import numpy as np
from typing import Tuple

class CodeGenerator:
    def __init__(self):
        self.operations = []
        self.current_vertices = None
        self.color = "green"

    def reset(self):
        self.operations = []
        self.current_vertices = None

    def set_rectangle_creation(self, p1: Tuple[float, float],
                               p2: Tuple[float, float],
                               p3: Tuple[float, float],
                               vertices: np.ndarray):
        """Record rectangle creation with robust (exact or coerce) logic."""
        self.operations = []  # reset
        self.current_vertices = vertices

        code = f"""# Create rectangle from 3 points (exact if right-angle found, else auto-coerce)
import numpy as np

p1 = np.array({list(p1)}, dtype=float)
p2 = np.array({list(p2)}, dtype=float)
p3 = np.array({list(p3)}, dtype=float)

_PERP_TOL = 1e-9

def is_right(a, b, c):
    v1, v2 = b - a, c - a
    return abs(float(np.dot(v1, v2))) <= _PERP_TOL and np.linalg.norm(v1) > 0 and np.linalg.norm(v2) > 0

def rot90(v):
    return np.array([-v[1], v[0]], dtype=float)

if is_right(p1, p2, p3):
    p4 = p2 + (p3 - p1); vertices = np.vstack([p1, p2, p4, p3])
elif is_right(p2, p1, p3):
    p4 = p1 + (p3 - p2); vertices = np.vstack([p2, p1, p4, p3])
elif is_right(p3, p1, p2):
    p4 = p1 + (p2 - p3); vertices = np.vstack([p3, p1, p4, p2])
else:
    # auto-coerce: keep side p1->p2; make adjacent side perpendicular with length |p3-p1|
    u = p2 - p1
    if np.linalg.norm(u) == 0:
        raise ValueError("P1 and P2 cannot be identical.")
    adj_len = np.linalg.norm(p3 - p1)
    n_hat = rot90(u) / np.linalg.norm(u)
    p3_new = p1 + adj_len * n_hat
    p4_new = p2 + adj_len * n_hat
    vertices = np.vstack([p1, p2, p4_new, p3_new])

print("Rectangle vertices:")
print(vertices)"""
        self.operations.append(code)

    def add_translation(self, delta_x: float, delta_y: float):
        self.operations.append(f"""
# Move (translation)
translation_vector = np.array([{delta_x}, {delta_y}], dtype=float)
vertices = vertices + translation_vector
print(f"After move by ({delta_x}, {delta_y}):")
print(vertices)""")

    def add_scaling(self, scale_factor: float, center: Tuple[float, float] = (0, 0)):
        self.operations.append(f"""
# Scale around origin (0,0) by factor {scale_factor}
center = np.array({list(center)}, dtype=float)
translated = vertices - center
vertices = translated * {scale_factor} + center
print("After scaling:")
print(vertices)""")

    def add_rotation(self, angle_degrees: float, pivot: Tuple[float, float] = (0, 0)):
        self.operations.append(f"""
# Rotate by {angle_degrees} degrees around pivot {list(pivot)}
angle_rad = np.radians({angle_degrees})
c, s = np.cos(angle_rad), np.sin(angle_rad)
R = np.array([[c, -s],[s, c]], dtype=float)
pivot = np.array({list(pivot)}, dtype=float)
translated = vertices - pivot
vertices = translated @ R.T + pivot
print("After rotation:")
print(vertices)""")

    def set_color(self, color: str):
        self.color = color

    def generate_complete_code(self) -> str:
        if not self.operations:
            return "# No rectangle defined yet.\n# Please create a rectangle by entering 3 points."

        viz_code = f"""
# Visualization (optional)
try:
    import matplotlib.pyplot as plt
    closed = np.vstack([vertices, vertices[0]])
    plt.figure(figsize=(8,6))
    plt.plot(closed[:,0], closed[:,1], 'o-', color='{self.color}', linewidth=2, markersize=8)
    plt.fill(closed[:,0], closed[:,1], color='{self.color}', alpha=0.3)
    for i, v in enumerate(vertices, start=1):
        plt.annotate(f'P{{i}}', (v[0], v[1]), xytext=(5,5), textcoords='offset points')
    plt.grid(True, alpha=0.3)
    plt.axis('equal'); plt.xlabel('X'); plt.ylabel('Y'); plt.title('Rectangle')
    plt.show()
except ImportError:
    print("Matplotlib not available. Install with: pip install matplotlib")
"""
        return "\n".join(self.operations + [viz_code])

    def get_current_code(self) -> str:
        return self.generate_complete_code()
