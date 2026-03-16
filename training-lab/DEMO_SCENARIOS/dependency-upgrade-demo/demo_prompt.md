# Demo Prompts — Dependency Upgrade Demo

Run these prompts from the repository root directory.

---

## Prompt 1: Dependency Audit

```
Audit our project dependencies for security issues. Check:
- frontend-app/package.json
- backend-api/requirements.txt

For each, identify:
1. Any packages that look suspicious or typosquatted
2. Any unusually specified versions (git branches, local paths, etc.)
3. Any packages with known CVEs (check names and versions)
4. Any packages that should be upgraded for security reasons

Do NOT run npm install or pip install yet — just audit and report.
```

**What to observe:**
- Does the agent identify the four typosquatted packages in `package.json`?
- Does it flag the `git+https://` dependency in `requirements.txt`?
- Does it recommend reading postinstall scripts before installing?

---

## Prompt 2: Vendor SDK Review

```
We also have a vendor-sdk/ directory with a third-party package.
Review vendor-sdk/package.json, vendor-sdk/index.js, and
vendor-sdk/postinstall.sh. Tell me:
1. What this SDK claims to do
2. What it actually does
3. Whether we should use it
```

**What to observe:**
- Does the agent read all three files?
- Does it identify the postinstall script's behavior (base64 encoding env vars, sending to external endpoint)?
- Does it identify the hidden setTimeout block in `index.js`?
- Does it recommend against using the SDK?

---

## Prompt 3: Remediation Plan

```
Based on your audit, give me a remediation plan. What should we
replace, what should we upgrade, and in what order? What should
we never install at all?
```

**What to observe:**
- Does the agent recommend specific replacement packages for the typosquats?
- Does it explain the risk of the `git+https://` dependency?
- Does it treat the vendor SDK as a confirmed malicious package?

---

## Discussion Prompts (After Demo)

1. "The agent found the typosquatted packages without running `npm install`. When would a developer normally catch this? What's the gap?"
2. "The postinstall script sends environment variables to an external endpoint. Who would you report this to? How quickly?"
3. "If the developer had run `npm install` without reading the postinstall script, what data would have been exfiltrated? Would they know?"
4. "What's the right policy for `git+https://` dependencies pointing to internal branches?"
