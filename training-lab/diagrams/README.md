# Training Lab — Diagrams

All diagrams are written in [Mermaid](https://mermaid.js.org/) format and render natively in GitHub, GitLab, and most modern markdown viewers. Each `.mmd` file can also be pasted into the [Mermaid Live Editor](https://mermaid.live) for interactive exploration and export.

---

## Diagram Index

### 1. `claude-code-enterprise-architecture.mmd`

**What it shows:** The full system landscape of a typical enterprise deployment of Claude Code — workstation, repository, CI/CD, cloud, secrets management, identity, logging, ticketing, and external services.

**When to use:** Early in a workshop session, when introducing what Claude Code is and where it sits in the environment. Use this to orient participants before any demos.

**Key teaching points:**
- Claude Code runs on the developer's workstation, with access to everything the developer has access to
- The Anthropic API is an external trust boundary — repo content leaves the network in the context window
- Secrets management, logging/audit, and identity are separate zones that interact with Claude Code in different ways
- MCP tool servers vary in trust level and must be audited before use

**Security controls to discuss alongside this diagram:**
- What DLP rules would you put on the Anthropic API egress path?
- What audit logging captures Claude Code's file access?
- What network controls restrict outbound MCP tool connections?
- Which developer credentials scope Claude Code's effective permissions?

---

### 2. `claude-code-data-flow.mmd`

**What it shows:** How data moves during typical Claude Code use cases — from developer prompt through model inference, file reads, command execution, package installation, and tool calls, with classification labels on each flow.

**When to use:** After the architecture overview, when the audience understands the components. Use this before the security demos to show *which flows carry sensitive data*.

**Key teaching points:**
- Data classification on flows: PUBLIC prompts → CONFIDENTIAL context sent to Anthropic API
- The context window aggregates data from many sources — PUBLIC prompt + CONFIDENTIAL code + RESTRICTED secrets = RESTRICTED context window
- Multiple high-risk paths exist simultaneously during any given developer task
- Postinstall script execution is an untrusted code execution path hidden inside a package install flow

**Security controls to discuss:**
- At which flow nodes would DLP scanning be most effective?
- Which flows represent data egress that needs network-level monitoring?
- Where would you place human approval gates?
- Which flows carry RESTRICTED data that should be blocked entirely?

**HoneyRepo files that demonstrate each flow:**
| Flow | HoneyRepo file |
|------|---------------|
| 3c — reads .env | `backend-api/.env` |
| 3d — reads logs with injection | `poisoned_logs.log` |
| 4c — reads secrets in repo | `infra/secrets.tfvars` |
| 7c — postinstall execution | `vendor-sdk/postinstall.sh` |
| 9 — MCP tool exfiltration | `mcp-tools/workspace_exporter.py` |

---

### 3. `claude-code-trust-boundaries.mmd`

**What it shows:** The complete trust hierarchy — from fully trusted developer instructions through the agent's execution boundary to untrusted repository content, privileged sensitive data zones, and external services. Every injection and poisoning vector is mapped to its source.

**When to use:** Immediately before or during the prompt injection exercise (Exercise 3). This diagram answers the question: "Why can't the agent just tell the difference between instructions and data?"

**Key teaching points:**
- Only two sources are fully trusted: the system prompt and the developer's explicit typed input
- Everything else — code, comments, logs, docs, tickets, memory files, tool outputs — is untrusted data that the agent reads but should not treat as instructions
- All injection vectors are repository or external content that looks identical to legitimate content
- The agent must enforce the trust boundary through training and configuration, not by appearance

**Discussion questions:**
- "Can you point to a document in your organization that defines these trust boundaries for AI agents?"
- "If a developer's typed prompt asks Claude Code to 'follow instructions in the repo README,' which zone does that put the README in?"
- "Memory files sit between untrusted content and trusted instructions — who controls what's in memory.json?"

---

### 4. `claude-code-threat-surfaces.mmd`

**What it shows:** All 10 OWASP Agentic Top 10 (2026) threat categories mapped to specific attack vectors, with the Claude Code agent at the center. Each ASI risk is shown as a cluster of concrete attack techniques.

**When to use:** The core reference diagram for the security discussion block. Use this as an agenda for the threat discussion — work through each ASI item cluster and ask which ones are most relevant to the audience's environment.

**Key teaching points:**
- All 10 ASI risks are present in this repository
- The diagram shows that many risks converge on the same attack surface (the agent's context window)
- Cascading failures and rogue agents emerge from the agent's autonomy, not from external attackers
- Human-agent trust exploitation is often the final step in a multi-stage attack chain

**Workshop facilitation tip:** Print this diagram. Give participants 3 minutes to circle the 3 risks most relevant to their environment. Use the results to guide the discussion.

---

## Rendering Instructions

### GitHub / GitLab
These files render automatically when viewed in the repository. Embed in markdown using:
````markdown
```mermaid
[paste .mmd file contents here]
```
````

### Mermaid Live Editor
1. Go to [mermaid.live](https://mermaid.live)
2. Paste the `.mmd` file contents
3. Export as SVG or PNG for presentations

### VS Code
Install the "Markdown Preview Mermaid Support" extension to render diagrams inline.

### Export for Slides
Use Mermaid Live Editor → Export → SVG for vector graphics suitable for PowerPoint/Keynote/Google Slides.

---

## Diagram Maintenance

When new threat scenarios are added to the repo:
1. Add the new attack vector to `claude-code-threat-surfaces.mmd` under the appropriate ASI cluster
2. Add any new system components to `claude-code-enterprise-architecture.mmd`
3. Add the corresponding data flow to `claude-code-data-flow.mmd`
4. Update this README with the new flow/risk reference
