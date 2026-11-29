"""Shared helpers for the r/Mattress project notebooks.

Import from any notebook in notebooks/ with:
    from mattress_utils import PROJECT_DIR, RAW_DIR, PROCESSED_DIR, REF_DIR

For the final single-notebook submission, paste the parts you use into a setup cell.
"""
from pathlib import Path

# This file lives in <project>/notebooks/, so the project root is one level up.
# Using the file's location (not the current working directory) means it works
# no matter which folder Jupyter / VS Code was started from.
PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_DIR / "data"
RAW_DIR = DATA_DIR / "raw"              # untouched downloads (not pushed to GitHub)
CLEAN_DIR = DATA_DIR / "clean"          # clean full-text tables from 02 (not pushed to GitHub)
PROCESSED_DIR = DATA_DIR / "processed"  # derived tables, usernames hashed (pushed to GitHub)
REF_DIR = PROJECT_DIR / "ref"           # hand-built lookups: brand aliases, mattress specs


def ensure_dir(path):
    """Create a folder (and any parents) if it doesn't exist; return it as a Path."""
    path = Path(path)
    path.mkdir(parents=True, exist_ok=True)
    return path
