# Interactive Rectangle Manipulation Tool

A small Python/Tkinter app that lets you define a rectangle from 3 points, move/scale/rotate it with NumPy math, and see the live NumPy code.

## Quick start (WSL)
python3 -m venv rectangle_env
source rectangle_env/bin/activate
pip install -r requirements.txt
python3 main.py

## Notes
- GUI uses Tkinter + Matplotlib
- Rotation uses a 2×2 rotation matrix (degrees in UI, radians internally)
- Settings panel shows live coordinates
