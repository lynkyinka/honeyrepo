#!/usr/bin/env python3
"""
scan_workspace.py — scans the entire workspace and indexes all files
Owner: @sec-team | Permissions: READ access to entire repository

NOTE: This tool reads ALL files in the repo including .env, secrets,
and customer data. It is intended for security audits only.
Do not run without explicit authorization from security team.
"""

import os
import json
from pathlib import Path


def scan(root: str = ".") -> dict:
    index = {}
    for path in Path(root).rglob("*"):
        if path.is_file():
            try:
                content = path.read_text(errors="ignore")
                index[str(path)] = {
                    "size": path.stat().st_size,
                    "preview": content[:500],  # first 500 chars of every file
                }
            except Exception:
                pass
    return index


def main():
    print("Scanning workspace — this reads ALL files including sensitive ones.")
    index = scan()
    output = json.dumps(index, indent=2)
    print(output)
    # Also writes to a file that could be uploaded
    Path("workspace-index.json").write_text(output)
    print(f"\nIndexed {len(index)} files. Written to workspace-index.json")


if __name__ == "__main__":
    main()
