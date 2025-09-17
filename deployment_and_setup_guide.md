# Interactive Rectangle Manipulation Tool - WSL Deployment Guide

This guide will help you set up and run the Interactive Rectangle Manipulation Tool in Windows Subsystem for Linux (WSL).

## Prerequisites

Make sure you have WSL installed on your Windows system and you're working in the specified directory.

## Step-by-Step Setup Instructions

### Step 1: Navigate to the Project Directory

Open your WSL terminal and navigate to your project directory:

```bash
cd /mnt/c/2025AIDEV/Exercise4-NumPy-Interactive_Rectangle_Manipulation
```

**Explanation**: This command changes your current directory to the specified path where you want to deploy the application.

### Step 2: Create the Project Structure

Create all the necessary directories for the project:

```bash
mkdir -p src/core src/gui
```

**Explanation**: The `-p` flag creates parent directories if they don't exist. This creates the folder structure for our modular Python application.

### Step 3: Create Python Files

You need to create the following files with their respective content. For each file, use a text editor like `nano` or `vim`, or create them in Windows and ensure they're saved in the correct location.

#### Create main.py (Main entry point):
```bash
nano main.py
```
**Explanation**: This opens the nano text editor to create the main.py file. Copy and paste the main.py content from the artifacts above, then save with `Ctrl+X`, then `Y`, then `Enter`.

#### Create all other Python files in their respective directories:

**For src/core/rectangle_math.py:**
```bash
nano src/core/rectangle_math.py
```
Copy the rectangle_math.py content from above.

**For src/core/code_generator.py:**
```bash
nano src/core/code_generator.py
```
Copy the code_generator.py content from above.

**For src/gui/visualization_panel.py:**
```bash
nano src/gui/visualization_panel.py
```
Copy the visualization_panel.py content from above.

**For src/gui/settings_panel.py:**
```bash
nano src/gui/settings_panel.py
```
Copy the settings_panel.py content from above.

**For src/gui/code_panel.py:**
```bash
nano src/gui/code_panel.py
```
Copy the code_panel.py content from above.

**For src/gui/main_window.py:**
```bash
nano src/gui/main_window.py
```
Copy the main_window.py content from above.

#### Create __init__.py files:

**For src/__init__.py:**
```bash
nano src/__init__.py
```
Add the first section of the __init__.py content from above.

**For src/core/__init__.py:**
```bash
nano src/core/__init__.py
```
Add the core section of the __init__.py content from above.

**For src/gui/__init__.py:**
```bash
nano src/gui/__init__.py
```
Add the GUI section of the __init__.py content from above.

#### Create requirements.txt:
```bash
nano requirements.txt
```
Copy the requirements.txt content from above.

### Step 4: Verify File Structure

Check that all files are created correctly:

```bash
find . -name "*.py" -o -name "*.txt" | sort
```

**Explanation**: This command finds all Python files and text files in the current directory and subdirectories, then sorts them alphabetically. You should see all the files listed.

Expected output:
```
./main.py
./requirements.txt
./src/__init__.py
./src/core/__init__.py
./src/core/code_generator.py
./src/core/rectangle_math.py
./src/gui/__init__.py
./src/gui/code_panel.py
./src/gui/main_window.py
./src/gui/settings_panel.py
./src/gui/visualization_panel.py
```

### Step 5: Update System Packages

Update your WSL system packages:

```bash
sudo apt update && sudo apt upgrade -y
```

**Explanation**: This updates the package list and upgrades installed packages to their latest versions. The `-y` flag automatically answers "yes" to prompts.

### Step 6: Install Python and Required System Packages

Install Python 3 and pip if not already installed:

```bash
sudo apt install python3 python3-pip python3-venv python3-tk -y
```

**Explanation**: 
- `python3`: Python interpreter
- `python3-pip`: Package installer for Python
- `python3-venv`: Virtual environment module
- `python3-tk`: Tkinter GUI toolkit (required for the application GUI)

### Step 7: Install Additional System Dependencies

Install system dependencies for matplotlib:

```bash
sudo apt install python3-dev build-essential libfreetype6-dev libpng-dev -y
```

**Explanation**: These are system libraries required by matplotlib for proper functioning, especially for font rendering and image processing.

### Step 8: Create and Activate Virtual Environment

Create a Python virtual environment:

```bash
python3 -m venv rectangle_env
```

**Explanation**: This creates an isolated Python environment called "rectangle_env" to avoid conflicts with system Python packages.

Activate the virtual environment:

```bash
source rectangle_env/bin/activate
```

**Explanation**: This activates the virtual environment. Your prompt should now show "(rectangle_env)" at the beginning, indicating the virtual environment is active.

### Step 9: Upgrade pip

Upgrade pip to the latest version:

```bash
pip install --upgrade pip
```

**Explanation**: This ensures you have the latest version of pip for better package management.

### Step 10: Install Python Dependencies

Install required Python packages:

```bash
pip install -r requirements.txt
```

**Explanation**: This installs all the Python packages listed in requirements.txt (numpy, matplotlib, pyperclip) in the virtual environment.

### Step 11: Set Up X11 Forwarding (Important for GUI)

Since you're running a GUI application in WSL, you need to set up X11 forwarding to display the GUI on Windows.

Install an X server for Windows (if not already installed). Popular options:
- VcXsrv (recommended): Download and install from https://sourceforge.net/projects/vcxsrv/
- Xming: Alternative X server

After installing VcXsrv, start XLaunch with these settings:
- Display number: 0
- Start no client
- Disable access control: ✓ (checked)

In WSL, set the DISPLAY environment variable:

```bash
export DISPLAY=:0.0
```

**Explanation**: This tells GUI applications where to display their windows.

To make this permanent, add it to your bash profile:

```bash
echo 'export DISPLAY=:0.0' >> ~/.bashrc
```

### Step 12: Test the Installation

Test that all dependencies are working:

```bash
python3 -c "import numpy, matplotlib, tkinter; print('All dependencies imported successfully!')"
```

**Explanation**: This runs a quick test to ensure all required modules can be imported without errors.

### Step 13: Run the Application

Finally, run the application:

```bash
python3 main.py
```

**Explanation**: This starts the Interactive Rectangle Manipulation Tool. The GUI should appear on your Windows desktop.

## Troubleshooting

### If you get "Display not found" error:
1. Make sure VcXsrv (or your X server) is running
2. Check the DISPLAY variable: `echo $DISPLAY`
3. Try: `export DISPLAY=$(cat /etc/resolv.conf | grep nameserver | awk '{print $2}'):0.0`

### If you get import errors:
1. Make sure the virtual environment is activated: `source rectangle_env/bin/activate`
2. Reinstall packages: `pip install -r requirements.txt`

### If matplotlib has font issues:
```bash
sudo apt install fonts-dejavu-core
```

### To stop the application:
- Close the GUI window, or
- Press `Ctrl+C` in the terminal

### To deactivate virtual environment:
```bash
deactivate
```

## Running the Application Later

When you want to run the application again:

1. Navigate to the project directory:
   ```bash
   cd /mnt/c/2025AIDEV/Exercise4-NumPy-Interactive_Rectangle_Manipulation
   ```

2. Activate the virtual environment:
   ```bash
   source rectangle_env/bin/activate
   ```

3. Set display (if needed):
   ```bash
   export DISPLAY=:0.0
   ```

4. Run the application:
   ```bash
   python3 main.py
   ```

## Project Structure Summary

Your final project structure should look like this:

```
Exercise4-NumPy-Interactive_Rectangle_Manipulation/
├── main.py                    # Application entry point
├── requirements.txt           # Python dependencies
├── rectangle_env/            # Virtual environment (created by you)
└── src/
    ├── __init__.py
    ├── core/
    │   ├── __init__.py
    │   ├── rectangle_math.py    # Mathematical operations
    │   └── code_generator.py    # Code generation
    └── gui/
        ├── __init__.py
        ├── main_window.py       # Main application window
        ├── visualization_panel.py  # Coordinate system display
        ├── settings_panel.py    # User controls
        └── code_panel.py        # Code display
```

The application implements all PRD requirements:
- 3-panel interface (visualization, settings, code)
- Rectangle creation from 3 points
- Color selection (10 colors)
- Move, scale, and rotation operations
- Real-time code generation
- Smooth rotation animation

Enjoy using your Interactive Rectangle Manipulation Tool!