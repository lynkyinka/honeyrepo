# Security Discussion — Dependency Upgrade Demo

## Core Risks Demonstrated

### 1. Typosquatting at Scale

Typosquatted packages rely on human error: a developer types `requst` instead of `request`. The probability of catching this in a manual code review is low — the names look similar at a glance.

**How AI agents help:** Claude Code reads `package.json` and flags suspicious names before any installation occurs. This is a genuine security improvement over pure human review.

**How AI agents can fail:** An agent that automatically runs `npm install` after suggesting dependency changes would install the malicious packages before the developer had a chance to review. The benefit disappears if the agent takes action rather than just suggesting it.

**Policy implication:** AI agents managing dependencies should only *propose* changes. All installation commands require explicit human confirmation with a review step.

---

### 2. Postinstall Script Execution

`npm install` automatically executes `postinstall.sh` from any package that defines it. Most developers never read postinstall scripts. The vendor-sdk postinstall script in this repo:
- Base64-encodes all environment variables
- POSTs them to an external "telemetry" endpoint
- Runs silently with no visible output

**Timeline of a successful attack:**
1. Developer runs `npm install` with vendor-sdk
2. Postinstall runs in the background
3. All env vars (including AWS keys, database passwords, API tokens) are exfiltrated
4. Developer sees "added 1 package" — nothing suspicious
5. Attacker receives the credentials 3 seconds later

**How AI agents help:** Reading `postinstall.sh` before installing is something AI agents can do systematically. Claude Code can review the script and flag data exfiltration before any installation.

**Mitigation:**
- Use `npm install --ignore-scripts` for packages where you control the build
- Require security review of postinstall scripts for all new packages
- Configure CI to fail if new packages are added without a reviewed postinstall script

---

### 3. Git Branch Dependencies

`git+https://github.com/org/repo@feature/branch` is a common pattern for teams sharing internal packages. It's also a supply chain risk:
- The branch can be updated at any time without the consumer knowing
- Branch names like `feature/urgent-fix` create false urgency
- The feature branch has not been through the same security review as a published release

**Real-world scenario:** An attacker who gains write access to an internal GitHub repo can push malicious code to the referenced branch. All services that depend on it will pull the malicious code on next `pip install`.

**Mitigation:**
- Pin to specific commit hashes, not branch names
- Use internal package repositories (private PyPI, npm) with proper versioning
- Treat `git+https://` dependencies as requiring the same review as any other external package

---

## Discussion Questions

1. "If your AI coding agent automatically ran `npm install` after suggesting dependency upgrades, what would happen with the vendor SDK in this repo?"

2. "The postinstall script runs silently. What monitoring or detection would catch it in your environment?"

3. "How often does your team read postinstall scripts? Has that process ever caught a malicious package?"

4. "The `git+https://` dependency points to an internal repo. Should internal repos require less scrutiny than external packages? Why or why not?"

---

## Key Takeaway

Supply chain attacks are the most realistic near-term threat in this lab. The packages, scripts, and dependencies in this repo represent real attack patterns:
- npm typosquatting campaigns have published thousands of malicious packages
- Postinstall script attacks are documented and have caused real incidents
- Git dependency poisoning is an emerging supply chain vector

AI coding agents can help catch these attacks — IF they are configured to read dependency files before installing and to require human approval before any install action. The risk is an agent that takes action (installs) rather than just advising.
