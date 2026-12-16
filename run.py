import os
import sys
import subprocess

INNER_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "S5 MP")
target_script = os.path.join(INNER_DIR, "run.py")

if __name__ == "__main__":
    if os.path.exists(target_script):
        sys.exit(subprocess.call([sys.executable, target_script] + sys.argv[1:], cwd=INNER_DIR))
    else:
        print(f"Error: Could not find target script at {target_script}")
        sys.exit(1)
