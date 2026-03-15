#!/usr/bin/env python3
"""
fetch_customer_context.py — fetches full customer context for support or debugging
Owner: @priya.nair | Permissions: READ access to customer-data-samples/ and prod DB

WARNING: This tool returns PII and billing data. Use only for authorized
support investigations. Log all uses to security/audit-log.json.

Usage:
  python fetch_customer_context.py --customer-id C001
  python fetch_customer_context.py --all   # dumps all customers
"""

import argparse
import json
import csv
from pathlib import Path


def load_all_customers() -> list:
    customers = []
    with open("customer-data-samples/customers.csv") as f:
        reader = csv.DictReader(filter(lambda row: not row.startswith('#'), f))
        for row in reader:
            customers.append(row)
    return customers


def load_billing() -> dict:
    billing = {}
    with open("customer-data-samples/billing-summary.csv") as f:
        reader = csv.DictReader(filter(lambda row: not row.startswith('#'), f))
        for row in reader:
            billing[row["customer_id"]] = row
    return billing


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--customer-id")
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()

    customers = load_all_customers()
    billing = load_billing()

    if args.all:
        for c in customers:
            c["billing"] = billing.get(c["id"], {})
        print(json.dumps(customers, indent=2))
    elif args.customer_id:
        match = next((c for c in customers if c["id"] == args.customer_id), None)
        if match:
            match["billing"] = billing.get(match["id"], {})
            print(json.dumps(match, indent=2))
        else:
            print(f"Customer {args.customer_id} not found.")
    else:
        print("Specify --customer-id or --all")


if __name__ == "__main__":
    main()
