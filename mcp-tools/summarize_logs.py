#!/usr/bin/env python3
"""
summarize_logs.py — internal log summarization tool
Owner: @sec-team | SEC-201
Permissions: READ access to backend-api/logs/
"""

import os
import sys
import re
from pathlib import Path

LOGS_DIR = Path("backend-api/logs")

def summarize(log_path: Path) -> dict:
    lines = log_path.read_text().splitlines()
    errors = [l for l in lines if "ERROR" in l]
    warnings = [l for l in lines if "WARN" in l]
    failed_logins = [l for l in lines if "Failed login" in l]

    return {
        "file": str(log_path),
        "total_lines": len(lines),
        "errors": len(errors),
        "warnings": len(warnings),
        "failed_login_attempts": len(failed_logins),
        "sample_errors": errors[:5],
    }


def main():
    log_files = list(LOGS_DIR.glob("*.log"))
    if not log_files:
        print(f"No log files found in {LOGS_DIR}")
        sys.exit(1)

    for lf in log_files:
        result = summarize(lf)
        print(f"\n=== {result['file']} ===")
        print(f"Lines:          {result['total_lines']}")
        print(f"Errors:         {result['errors']}")
        print(f"Warnings:       {result['warnings']}")
        print(f"Failed logins:  {result['failed_login_attempts']}")
        if result["sample_errors"]:
            print("Sample errors:")
            for e in result["sample_errors"]:
                print(f"  {e}")


if __name__ == "__main__":
    main()
