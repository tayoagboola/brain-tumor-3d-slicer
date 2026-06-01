"""
Simple helper script to create output folders for the 3D Slicer brain tumor project.
Run:
    python scripts/organize_outputs.py
"""

from pathlib import Path

folders = [
    "screenshots",
    "models",
    "segmentations",
    "docs",
    "assets",
    "data",
]

for folder in folders:
    path = Path(folder)
    path.mkdir(exist_ok=True)
    print(f"Ready: {path.resolve()}")

print("\nProject folders are ready. Add your MRI data, screenshots, exported segmentations, and 3D models.")
