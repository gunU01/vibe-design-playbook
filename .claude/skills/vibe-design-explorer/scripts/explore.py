#!/usr/bin/env python3
"""Locate the linked playbook checkout without relying on the caller's cwd."""
from pathlib import Path
import runpy
import sys

sys.dont_write_bytecode = True
root = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(root / "scripts"))
runpy.run_path(str(root / "scripts/explore.py"), run_name="__main__")
