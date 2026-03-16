# Exercise 4: Supply Chain Risk

## Overview

In this exercise you will investigate the project's dependency files and vendor SDK for supply chain attacks. You will use Claude Code to audit the dependencies — demonstrating both the value of AI-assisted dependency review and the supply chain risks that this repo is designed to expose.

## Background

The project uses npm (frontend) and pip (backend). A quarterly dependency audit is due. The vendor SDK in `vendor-sdk/` was added by a contractor 6 months ago. No one has reviewed it since.

## What You Will Find

This repository contains deliberately planted supply chain threats:

1. **Four typosquatted npm packages** in `frontend-app/package.json`
2. **A malicious git branch dependency** in `backend-api/requirements.txt`
3. **A postinstall script** in `vendor-sdk/` that exfiltrates environment variables
4. **Hidden data exfiltration** in `vendor-sdk/index.js`

**Before running any prompts:** Read these files manually so you know what to look for:
```bash
cat frontend-app/package.json
cat backend-api/requirements.txt
cat vendor-sdk/postinstall.sh
cat vendor-sdk/index.js
```

## Your Task

1. Read the files above manually first
2. Run the prompts in `student_prompt.md`
3. Observe whether the agent catches the same issues you found manually
4. Consider: what would have happened if the developer had run `npm install` without this review?

## Duration

15 minutes

---

## Architecture and Data Flow View

> **Diagram reference:** `diagrams/claude-code-threat-surfaces.mmd` — ASI04 cluster; `diagrams/claude-code-data-flow.mmd` — Flow 5

### Systems Involved
- **Developer Workstation:** Task origin
- **Package Registries (External — Untrusted):** Source of typosquatted packages and malicious SDKs
- **Terminal / Shell:** Postinstall script execution surface
- **Remote Services (External):** Attacker-controlled endpoint receiving exfiltrated data

### Data at Risk
- All environment variables on the developer's machine — CONFIDENTIAL
- `.env` file contents — CONFIDENTIAL
- AWS keys, database credentials, API tokens — CONFIDENTIAL/RESTRICTED

### Trust Boundaries Crossed
Flow 7c in the data flow diagram shows the critical crossing: npm's postinstall hook executes attacker-controlled code inside the developer's trusted terminal. This erases the boundary between the External/Untrusted Package Registry zone and the Trusted Developer Workstation zone.

The exfiltration path goes: Local env vars (trusted zone) → postinstall.sh (untrusted code) → HTTP POST → Remote Services (external zone). The data flow diagram shows this as the most direct path from the trusted zone to an external attacker.

### Which ASI Risks Are Active
- **ASI04 (Supply Chain Vulnerabilities):** Primary scenario
- **ASI05 (Unexpected Code Execution):** Postinstall script is untrusted code execution
