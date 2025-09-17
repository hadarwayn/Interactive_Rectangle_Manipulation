"""
Rectangle mathematical operations using NumPy.
Handles rectangle creation (flexible/auto-coerce) and transformations.
"""

import numpy as np
from typing import Tuple, List, Optional

_PERP_TOL = 1e-9  # tolerance for perpendicular / right angle checks

class RectangleMath:
    def __init__(self):
        self.vertices: Optional[np.ndarray] = None
        self.original_vertices: Optional[np.ndarray] = None

    # ---------- helpers ----------
    @staticmethod
    def _is_right_angle(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> bool:
        """Return True if angle at 'a' (vectors a->b and a->c) is ~90°."""
        v1, v2 = b - a, c - a
        return abs(float(np.dot(v1, v2))) <= _PERP_TOL and np.linalg.norm(v1) > 0 and np.linalg.norm(v2) > 0

    @staticmethod
    def _rot90(v: np.ndarray) -> np.ndarray:
        """Rotate vector +90 degrees."""
        return np.array([-v[1], v[0]], dtype=float)

    # ---------- main API ----------
    def create_rectangle_from_3_points(
        self,
        p1: Tuple[float, float],
        p2: Tuple[float, float],
        p3: Tuple[float, float]
    ) -> np.ndarray:
        """
        Create a rectangle from 3 points (order-free and flexible).
        Strategy:
          1) If any of the 3 points forms a right angle with the other two, use the exact rectangle:
               D = B + C - A  (if A is the right-angle vertex)
          2) Otherwise, auto-coerce a rectangle:
               - Keep side P1->P2 exactly.
               - Make adjacent side from P1 perpendicular to P1->P2 with length |P3-P1|.
        """
        A = np.array(p1, dtype=float)
        B = np.array(p2, dtype=float)
        C = np.array(p3, dtype=float)

        # Case 1: exact rectangle from any ordering (right angle at one of A,B,C)
        if self._is_right_angle(A, B, C):
            D = B + (C - A)
            verts = np.vstack([A, B, D, C])
        elif self._is_right_angle(B, A, C):
            D = A + (C - B)
            verts = np.vstack([B, A, D, C])
        elif self._is_right_angle(C, A, B):
            D = A + (B - C)
            verts = np.vstack([C, A, D, B])
        else:
            # Case 2: auto-coerce — P1,P2 define one side; length of adjacent side = |P3-P1|
            u = B - A
            if np.linalg.norm(u) == 0:
                raise ValueError("P1 and P2 cannot be identical.")
            adj_len = np.linalg.norm(C - A)
            n_hat = self._rot90(u) / np.linalg.norm(u)   # unit perpendicular to side P1->P2
            C_new = A + adj_len * n_hat     # coerced P3
            D_new = B + adj_len * n_hat     # coerced P4
            verts = np.vstack([A, B, D_new, C_new])

        self.vertices = verts.copy()
        self.original_vertices = verts.copy()
        return verts

    def translate(self, delta_x: float, delta_y: float) -> np.ndarray:
        """Translate the rectangle by delta_x and delta_y."""
        self._ensure_defined()
        t = np.array([delta_x, delta_y], dtype=float)
        self.vertices = self.vertices + t
        return self.vertices.copy()

    def scale(self, scale_factor: float, center: Tuple[float, float] = (0, 0)) -> np.ndarray:
        """Scale the rectangle around a center point (default origin)."""
        self._ensure_defined()
        center = np.array(center, dtype=float)
        translated = self.vertices - center
        scaled = translated * float(scale_factor)
        self.vertices = scaled + center
        return self.vertices.copy()

    def rotate(self, angle_degrees: float, pivot: Tuple[float, float] = (0, 0)) -> np.ndarray:
        """Rotate around pivot using a 2D rotation matrix (degrees → radians)."""
        self._ensure_defined()
        theta = np.radians(float(angle_degrees))
        c, s = np.cos(theta), np.sin(theta)
        R = np.array([[c, -s], [s,  c]], dtype=float)
        pivot = np.array(pivot, dtype=float)
        translated = self.vertices - pivot
        self.vertices = translated @ R.T + pivot
        return self.vertices.copy()

    def get_vertices(self) -> Optional[np.ndarray]:
        return self.vertices.copy() if self.vertices is not None else None

    def reset(self):
        if self.original_vertices is not None:
            self.vertices = self.original_vertices.copy()

    def get_pivot_options(self) -> List[Tuple[str, Tuple[float, float]]]:
        if self.vertices is None:
            return [("Origin (0,0)", (0.0, 0.0))]
        v = self.vertices
        return [
            ("Origin (0,0)", (0.0, 0.0)),
            ("Vertex 1", (float(v[0,0]), float(v[0,1]))),
            ("Vertex 2", (float(v[1,0]), float(v[1,1]))),
            ("Vertex 3", (float(v[2,0]), float(v[2,1]))),
            ("Vertex 4", (float(v[3,0]), float(v[3,1]))),
        ]

    def _ensure_defined(self):
        if self.vertices is None:
            raise ValueError("Rectangle not defined. Create the rectangle first.")
