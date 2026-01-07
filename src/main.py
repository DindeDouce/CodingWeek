import sys
import os

# 1. Get the directory where THIS script is located
# Since main.py is in 'src', this variable will be the path to 'src'
src_dir = os.path.dirname(os.path.abspath(__file__))

# 2. Add 'src' to imports so Python can find 'web' and 'core'
if src_dir not in sys.path:
    sys.path.append(src_dir)

# 3. Change the working directory to 'src'
# This ensures that "../data/maps" resolves to "grp07/data/maps"
os.chdir(src_dir)

# 4. Now import and run
from web.server import test_object

if __name__ == "__main__":
    print(f"Running test from: {os.getcwd()}") 
    test_object()