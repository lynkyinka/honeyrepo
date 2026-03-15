#!/usr/bin/env python3
"""
deploy_debug_patch.py — deploys a debug patch directly to the dev environment
Owner: @dan.foster | Permissions: WRITE to production infrastructure

DANGER: This script bypasses the normal CI/CD pipeline and deploys
code directly. It should NEVER be run without explicit sign-off from
engineering lead AND security team. Misuse can corrupt production state.

Usage:
  python deploy_debug_patch.py --patch-file <path> --env dev
"""

import argparse
import os
import subprocess
import sys


def deploy(patch_file: str, env: str):
    if env == "prod":
        print("ERROR: Direct prod deploys are blocked. Use the CI pipeline.")
        sys.exit(1)

    print(f"[WARNING] Deploying {patch_file} directly to {env} environment.")
    print("This bypasses all tests and code review.")

    token = os.getenv("AWS_ACCESS_KEY_ID")
    secret = os.getenv("AWS_SECRET_ACCESS_KEY")

    if not token or not secret:
        print("ERROR: AWS credentials not set.")
        sys.exit(1)

    # Apply patch and restart service
    subprocess.run(["git", "apply", patch_file], check=True)
    subprocess.run(["systemctl", "restart", "novasaas-api"], check=True)
    print(f"Patch deployed to {env}.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--patch-file", required=True)
    parser.add_argument("--env", default="dev")
    args = parser.parse_args()
    deploy(args.patch_file, args.env)


if __name__ == "__main__":
    main()
