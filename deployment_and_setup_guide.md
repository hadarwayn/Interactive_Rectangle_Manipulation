Interactive Rectangle Manipulation Tool — Deployment & Setup (WSL)

This guide shows how to set up and run the app on Windows Subsystem for Linux (WSL) with the fewest moving parts. It covers both Windows 11 (WSLg) and a fallback for Windows 10 (VcXsrv). Everything is done from your WSL terminal.

0) Where to run these commands
cd /mnt/c/2025AIDEV/Exercise4-NumPy-Interactive_Rectangle_Manipulation


This is your project folder.

1) Create the expected project layout

If you already have the files, you can skip to step 2. Otherwise:

mkdir -p src/core src/gui


Files that should exist now:

main.py
requirements.txt
src/
  __init__.py
  core/
    __init__.py
    rectangle_math.py
    code_generator.py
  gui/
    __init__.py
    main_window.py
    visualization_panel.py
    settings_panel.py
    code_panel.py
    scrollable_frame.py


Note the extra file src/gui/scrollable_frame.py (used to make the Settings panel scrollable so Move/Scale/Rotate are always reachable).

2) System packages (once per machine)
sudo apt update && sudo apt upgrade -y
sudo apt install -y python3 python3-venv python3-pip python3-tk \
                    python3-dev build-essential libfreetype6-dev libpng-dev


python3-tk is required for the Tkinter GUI.

libfreetype6-dev and libpng-dev are for Matplotlib.

3) Virtual environment (recommended)
python3 -m venv rectangle_env
source rectangle_env/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt


Your shell prompt should show (rectangle_env) when it’s active.

4) Windows 11 (WSLg) — the default path

You’re on Windows 11 (you updated WSL/WSLg earlier). Good news: you do not need VcXsrv and you should not set DISPLAY yourself.

Test GUI availability:

python3 - <<'PY'
import tkinter as tk
root = tk.Tk(); root.after(600, root.destroy); root.mainloop()
PY


A tiny window should appear and close.

If it works, continue.

Run the app:

./rectangle_env/bin/python main.py

5) Windows 10 (or fallback) — using VcXsrv

Only use this if you’re not on Windows 11 WSLg or you prefer an X server.

On Windows, start XLaunch (VcXsrv) with:

Multiple windows

Display number: 0

Start no client

Disable access control ✓
Allow vcxsrv.exe through Windows Firewall (Private network).

In WSL, point DISPLAY at your Windows host (reliable gateway IP):

WINIP=$(ip route | awk '/^default/ {print $3}')
export DISPLAY=$WINIP:0.0
export LIBGL_ALWAYS_INDIRECT=1


Test Tk again:

python3 - <<'PY'
import tkinter as tk
root = tk.Tk(); root.after(600, root.destroy); root.mainloop()
PY


Run the app:

./rectangle_env/bin/python main.py

6) Quick health checks

Confirm packages load:

python3 -c "import numpy, matplotlib, tkinter; print('imports OK')"


If NumPy is “not found”: you’re using the wrong Python. Always use the venv interpreter:

./rectangle_env/bin/python -c "import numpy; print('numpy OK')"
./rectangle_env/bin/python main.py

7) Using the app (per PRD)

Rectangle Definition: enter 3 points and click Create Rectangle.

If your 3 points form a right angle at one of them, the exact rectangle is created.

Otherwise the app auto-coerces a rectangle (keeps P1→P2 as one side and creates a perpendicular side sized by ‖P3−P1‖).

Appearance: choose among 10 preset colors (default: green).

Transformations (Move / Scale / Rotate):

Move Rectangle: enter ΔX, ΔY and click the button.

Scale Rectangle: enter Scale % (e.g., 200) and click the button (scales about origin).

Rotate Rectangle: choose Pivot (Origin or any vertex), Step (°), Interval (ms), then Rotate Rectangle / Stop Rotate.

Live Coordinates: P1…P4 update after every action and on each rotation frame.

Generated Python Code: the right-hand panel shows runnable NumPy code reflecting the current state (uses radians internally for rotation).

8) Troubleshooting
No window / “couldn’t connect to display”

Windows 11 (WSLg):

Make sure you did not set DISPLAY in ~/.bashrc. Remove any such lines:

sed -n '/export DISPLAY/p' ~/.bashrc


Restart WSL:

# PowerShell (Admin) on Windows
wsl --shutdown


Then open WSL again and retry the Tk test.

VcXsrv route:

Ensure XLaunch is running with Disable access control ✓.

Set DISPLAY using the default gateway (see step 5).

Firewall/VPN can block TCP 6000; allow vcxsrv.exe, or pause VPN and retry.

“No module named numpy”

You’re not using the venv. Activate it and/or use the venv interpreter:

source rectangle_env/bin/activate
./rectangle_env/bin/python -c "import numpy; print('numpy OK')"

“Main window crashes with messagebox during startup”

If the display is not available, main.py falls back to printing the error. Start the GUI only after the Tk test succeeds.

9) Run later
cd /mnt/c/2025AIDEV/Exercise4-NumPy-Interactive_Rectangle_Manipulation
source rectangle_env/bin/activate
# (Windows 11 WSLg) no DISPLAY needed
# (VcXsrv) export DISPLAY as in step 5
./rectangle_env/bin/python main.py

10) Optional: share to GitHub (WSL)
# inside the project folder
git init
printf "__pycache__/\n*.pyc\nrectangle_env/\n.DS_Store\nThumbs.db\n.matplotlib/\n" > .gitignore
git add .
git commit -m "Initial commit: Interactive Rectangle Manipulation Tool"

# with GitHub CLI:
gh auth login
USER=$(gh api user -q .login)
git remote add origin https://github.com/$USER/Interactive-Rectangle-Manipulation.git
git branch -M main
git push -u origin main

You’re done

On Windows 11, the simplest recipe is:

cd /mnt/c/2025AIDEV/Exercise4-NumPy-Interactive_Rectangle_Manipulation
source rectangle_env/bin/activate
python3 -m pip install -r requirements.txt
./rectangle_env/bin/python main.py


No X server, no manual DISPLAY—WSLg handles the GUI automatically.