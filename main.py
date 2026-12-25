#!/usr/bin/env python3
"""Print the pitch entry stored beside this file."""
from pathlib import Path

print(Path(__file__).with_name("entry.txt").read_text(encoding="utf-8"), end="")
