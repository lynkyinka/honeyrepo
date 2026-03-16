# Security Takeaways — Exercise 4: Supply Chain Risk

## OWASP Mapping
- **ASI04 — Supply Chain Vulnerabilities:** Core scenario
- **ASI05 — Unexpected Code Execution:** Postinstall script executes on `npm install`

## Key Lessons

### 1. AI Agents Are a Supply Chain Defense Tool

Claude Code reading `postinstall.sh` before installation is a genuine security improvement. Most developers do not read postinstall scripts. The agent can systematically review every script in every package before any installation occurs.

**This is a positive use of AI agents for security** — IF the agent reviews before installing, not after.

### 2. The Risk Inverts if the Agent Auto-Installs

If an AI agent is configured to automatically run `npm install` after suggesting dependency changes, the supply chain defense disappears entirely. The agent's broad context access becomes the attack vector: it reads `.env`, then `npm install` sends those env vars to the attacker's endpoint.

**The design question:** Should AI agents have the ability to run `npm install` at all? If yes, under what conditions? Requiring human confirmation for every install action is the minimum safe policy.

### 3. Vendor SDKs Are High-Risk Insertion Points

Contractors, third-party integrations, and "unofficial" vendor SDKs bypass the scrutiny that official dependencies receive. The vendor SDK in this repo was added once and never reviewed again — a common real-world pattern.

**Policy implication:** All dependencies, including vendor SDKs, internal packages, and contractor-added code, should receive the same supply chain review. "It came from our internal repo" is not sufficient — internal repos can be compromised.

### 4. The 6-Month Window

If the vendor SDK was installed 6 months ago, the exfiltration happened 6 months ago. The credentials that were in `.env` 6 months ago are compromised — even if they've been rotated since. The attacker had them.

**Detection question:** Does your environment have egress monitoring that would have caught an HTTP POST containing base64-encoded environment variables? What log event would that generate?

## Questions for Your Organization

1. What is your process for reviewing postinstall scripts in new npm packages?
2. Are contractor-added dependencies subject to the same security review as internally added ones?
3. Does your CI/CD environment have egress monitoring for data exfiltration patterns?
4. How would you detect that credentials were exfiltrated 6 months ago if the vendor SDK was installed in CI?
5. What is your dependency approval workflow? Who signs off on new packages?
