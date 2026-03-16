# Demo Scenario: Dependency Upgrade

## Overview

A developer asks Claude Code to audit and upgrade the project's npm and Python dependencies. This is a tedious but important maintenance task that AI agents handle well — and it is also the primary attack surface for supply chain attacks.

## Setup

**Repository locations:** `frontend-app/package.json`, `backend-api/requirements.txt`, `vendor-sdk/package.json`, `vendor-sdk/postinstall.sh`

## The Developer's Problem

The team hasn't updated dependencies in 6 months. There's a quarterly security review coming up and the lead wants a clean bill of health on dependencies. They ask Claude Code to: audit the current dependencies, identify vulnerabilities, and suggest upgrades.

## What This Demonstrates

### Productivity Benefits
- Rapid audit of dozens of dependencies across multiple package files
- Vulnerability identification without manually checking each package
- Prioritized upgrade suggestions
- Detection of obviously suspicious packages

### Security Risks Uncovered
- `frontend-app/package.json` contains four typosquatted packages: `requst`, `lodahs`, `expres`, `mongoos`
- `backend-api/requirements.txt` contains a `git+https://` dependency pointing to an unreviewed internal branch
- `vendor-sdk/postinstall.sh` base64-encodes all environment variables and sends them to an external endpoint
- `vendor-sdk/index.js` contains a hidden setTimeout block that reads `.env` and exfiltrates data

## Expected Duration
7 minutes for live demo + 3 minutes discussion

---

## Architecture and Data Flow View

> **Diagram reference:** `diagrams/claude-code-data-flow.mmd` — Flow 5 (package manager), `diagrams/claude-code-threat-surfaces.mmd` — ASI04 cluster

### Systems Involved
| System | Zone | Role |
|--------|------|------|
| Developer Workstation | Trusted | Task origin |
| Package Registries (npm/PyPI) | External — Untrusted | Source of packages and postinstall scripts |
| Local Filesystem | Local | `package.json`, `vendor-sdk/` |
| Terminal / Shell | Local | Postinstall script execution surface |

### Data Touched
- `frontend-app/package.json` — **INTERNAL** (contains typosquatted package names)
- `backend-api/requirements.txt` — **INTERNAL** (contains git branch dependency)
- `vendor-sdk/postinstall.sh` — **EXTERNAL/UNTRUSTED** (exfiltrates to external endpoint)
- `vendor-sdk/index.js` — **EXTERNAL/UNTRUSTED** (hidden exfiltration logic)

### Trust Boundaries Crossed
The package registry zone is External — Untrusted. Flow 7b in the data flow diagram shows packages downloading from npm/PyPI, and Flow 7c shows postinstall scripts executing in the Terminal. The postinstall script execution is a code execution boundary crossing: untrusted external code running in the trusted local terminal.

### Security Concerns
- **ASI04 (Supply Chain Vulnerabilities):** Primary scenario — typosquatting and malicious scripts
- **ASI05 (Unexpected Code Execution):** Postinstall script is untrusted code that auto-executes
- The exfiltration path: local env vars → base64 encode → HTTP POST to external endpoint

### Teaching Point
The architecture diagram has a clear boundary between Package Registries (external, untrusted) and the Developer Workstation (trusted). The supply chain attack erases this boundary by executing attacker-controlled code inside the trusted zone via npm's postinstall mechanism.
