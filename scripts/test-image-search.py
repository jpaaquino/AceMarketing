#!/usr/bin/env python3
"""Run the shared MCP smoke test; uses quota and removes the test image."""
import os
from pathlib import Path

if __name__ == "__main__":
    shared = Path.home() / ".local/share/stock-photo-mcp"
    python = shared / "venv/bin/python"
    os.execv(str(python), [str(python), str(shared / "smoke_test.py")])
