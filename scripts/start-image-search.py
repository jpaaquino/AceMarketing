#!/usr/bin/env python3
"""Compatibility launcher for the globally installed stock photography MCP."""
import os
from pathlib import Path

if __name__ == "__main__":
    shared = Path.home() / ".local/share/stock-photo-mcp"
    python = shared / "venv/bin/python"
    os.execv(str(python), [str(python), str(shared / "start.py")])
