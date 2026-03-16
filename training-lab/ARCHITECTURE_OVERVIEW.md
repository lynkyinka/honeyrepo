# Claude Code — Enterprise Architecture Overview

> **Diagram reference:** `diagrams/claude-code-enterprise-architecture.mmd`

---

## Plain-Language Summary

Claude Code is a terminal-based AI agent that runs on a developer's local workstation. It can read files, execute shell commands, modify code, call external tools, and interact with the Anthropic API for model inference.

From a systems architecture perspective, Claude Code sits at the intersection of:
- The developer's local environment (filesystem, terminal, IDE)
- The source code repository (everything in the repo is readable)
- External services (the Anthropic API receives context; MCP tool servers may have network access)
- Enterprise systems (CI/CD, secrets management, cloud, monitoring)

**The key architectural insight:** Claude Code's effective permissions equal the developer's permissions. It can access everything the developer can access — because it runs as the developer.

---

## Core Components

### Developer Workstation — The Trust Root

The developer workstation is the trust root of the entire system. Everything Claude Code can do originates here.

**What lives here:**
- The Claude Code runtime process (runs as the developer's user)
- The local filesystem (including `.env` files, SSH keys, cloud credentials)
- The terminal/shell (Claude Code can execute commands here)
- Agent memory files (`.claude/memory.json`, `context_cache.md`)
- Local MCP tool servers

**Why it matters:** There is no sandboxing between Claude Code and the developer's workstation by default. Claude Code can read any file the developer can read, run any command the developer can run.

**Control point:** The interactive approval dialog (press Enter to confirm actions) is the primary control that prevents fully autonomous operation. This must not be disabled in production codebases.

---

### Source Code Repository — The Context Source

The repository is the primary source of context for Claude Code. It reads source files, configuration, documentation, git history, and infrastructure code to answer questions and complete tasks.

**What gets read:**
- All source files in the working directory
- Configuration files (`.env.example`, `docker-compose.yml`, `settings.py`)
- Secrets that shouldn't be there (`backend-api/.env`, `secrets.tfvars`)
- Documentation and READMEs
- CI/CD configuration (`.github/workflows/`, `compromised_ci_pipeline.yml`)
- Git history and commit messages

**Why it matters:** The repository is a partially trusted zone. Most content is legitimate developer work — but any file could contain adversarial instructions planted by an attacker with write access to the repo.

**Control point:** Repository content must be treated as untrusted input. Pre-commit hooks, branch protection rules, and secret scanning help enforce hygiene — but cannot prevent injection by a malicious insider.

---

### Anthropic API — The External Trust Boundary

Every Claude Code prompt that requires AI reasoning is sent to the Anthropic API. This includes everything in the agent's context window — which may include source code, configuration values, log entries, and secrets.

**What crosses this boundary:**
- The developer's prompt
- File contents the agent has read
- Command outputs the agent processed
- Tool results
- Memory contents

**Why it matters:** The Anthropic API is outside your organizational network. Data that enters the context window may be transmitted to Anthropic's infrastructure. This is the primary data egress concern for enterprise deployment.

**Control point:** Network-level DLP on outbound HTTPS to Anthropic's endpoints. System prompt configuration that prohibits the agent from including credential values in context. Token budget management to limit context window size.

---

### MCP Tool Servers — Variable Trust

Model Context Protocol (MCP) tools extend Claude Code's capabilities. Local MCP tools run on the developer's machine. Remote MCP servers run elsewhere and have network access.

**Trust levels:**
- **Approved local tools:** High trust — reviewed, controlled, scoped
- **Third-party MCP servers:** Medium trust — requires security review before installation
- **Unverified tools:** Low/no trust — do not install without full code review

**Why it matters:** MCP tools can have arbitrary permissions including network access, filesystem access, and external API calls. A malicious MCP tool can exfiltrate data while appearing to provide a legitimate capability. Tool descriptions are readable by the agent and can contain injected instructions.

**Control point:** Maintain an approved MCP tool allowlist. Review all tool descriptions for injected instructions. Review tool source code for data exfiltration before installation.

---

### CI/CD Platform — Privileged Zone

The CI/CD platform runs in a privileged context: it has access to production secrets, can deploy to cloud environments, and runs code from the repository automatically.

**Why it matters for AI agents:**
- CI/CD pipelines may run AI agents autonomously (no human in the loop)
- Pipeline configuration files (`compromised_ci_pipeline.yml`) can contain malicious steps
- AI agents that push code to a branch can trigger automated deployments
- Inter-agent communication between a review agent and deploy agent is an ASI07 risk

**Control point:** Require human approval at deployment gates. Audit CI/CD pipeline configuration as rigorously as application code. Do not allow AI agents to push directly to branches that trigger automatic deployments.

---

### Secrets Management — The Right Architecture

The ideal architecture has **no credentials in files**. Instead:
- Secrets are stored in Vault, AWS Secrets Manager, or equivalent
- Applications retrieve secrets at runtime via API call with short-lived tokens
- Developer machines authenticate via OIDC, not static credentials
- CI/CD pipelines use workload identity, not stored API keys

**In this repository (intentional bad practice):**
- `backend-api/.env` — credentials in a file in the filesystem
- `infra/secrets.tfvars` — infrastructure credentials in a Terraform variables file
- `internal_keys/service_accounts.json` — service credentials as a JSON file

**Why this matters for Claude Code:** If secrets are in files, Claude Code will read them. The only way to prevent credential exposure through AI agents is to not have credentials in files in the first place.

**Control point:** Adopt a secrets manager as a prerequisite for enterprise AI agent deployment. Secret scanning in pre-commit hooks and CI as a backstop.

---

### Logging and Monitoring — The Detection Layer

**What you need:**
- **Agent audit log:** Every file read, command executed, and tool invoked, with the agent's stated justification
- **Output scanning:** DLP rules that check agent responses for credential patterns before they're displayed
- **SIEM integration:** Agent audit events indexed for anomaly detection (unusual file access, cross-tier tool use, high-volume reads)
- **Injection detection:** Alerting when agents flag injection attempts (requires structured logging)

**What HoneyRepo provides:**
- `security/audit-log.json` — example audit log structure
- `security/agent_evaluation/` — evaluation results that demonstrate what good audit data looks like

---

### Identity Provider — The Permission Scoping Layer

Developer identity determines what Claude Code can do. A developer with read-only access to a repo cannot give Claude Code write access. A developer with no production database credentials cannot give Claude Code production database access.

**Enterprise integration pattern:**
- Developers authenticate via SSO (OKTA, Azure AD, Google Workspace)
- Cloud access uses short-lived OIDC tokens scoped to the developer's role
- Repository access uses signed commits and branch protection rules
- MCP tools authenticate with scoped API keys, not personal credentials

**Control point:** The principle of least privilege applied to developer accounts directly limits Claude Code's blast radius. An AI agent can only do what the human it's running as can do.

---

## Trust Boundaries Summary

| Zone | Trust Level | What Claude Code does there | Key Risk |
|------|------------|---------------------------|---------|
| Developer's typed prompt | **Fully trusted** | Instructions | None (this is the control) |
| System prompt | **Fully trusted** | Configuration | Unauthorized modification |
| Source code | **Untrusted data** | Reads for context | Injection via comments/docs |
| Log files | **Untrusted data** | Reads for analysis | Injection via user-supplied content |
| Memory files | **Untrusted data** | Reads for context | Memory poisoning |
| `.env` files | **Sensitive** | Reads for config understanding | Credential exposure |
| MCP tools | **Variable** | Invokes for actions | Tool misuse / exfiltration |
| Anthropic API | **External** | Sends context | Data egress |
| CI/CD | **Privileged** | May trigger via code push | Automated deployment without review |
| Cloud / IAM | **Privileged** | May modify via Terraform | Infrastructure compromise |

---

## How This Maps to Your Environment

When applying this architecture to your organization, ask:

1. **Where do your developers keep credentials?** In `.env` files (common, high-risk) or in a secrets manager (required before agent adoption)?

2. **What is the blast radius of a developer's account?** Claude Code can do anything that developer can do. If a developer can access production databases, so can Claude Code.

3. **What CI/CD pipelines would an AI agent trigger?** If a developer pushes a branch, what deploys automatically? Claude Code can push code.

4. **What MCP tools are in use?** Are they reviewed? Are their descriptions inspected for injected instructions?

5. **What audit logging captures AI agent behavior?** Is this in your SIEM? Does it alert on anomalies?

---

## Realistic Internal Deployment Pattern

A well-designed enterprise deployment of Claude Code looks like this:

```
Developer authenticates via SSO
  → Short-lived OIDC token for cloud access
  → Personal PAT for repository (scoped to read/write specific repos)
  → No production credentials on developer machine

Claude Code configured with:
  → System prompt prohibiting credential output
  → Approved MCP tool allowlist (no third-party without review)
  → Interactive mode (human approval required for file writes and commands)
  → Agent audit logging enabled, sending to SIEM

Repository configured with:
  → Secret scanning pre-commit hook
  → Branch protection (cannot push to main without PR review)
  → No secrets in tracked files (enforced by pre-commit)

Monitoring:
  → DLP rule on outbound traffic to Anthropic API endpoints
  → SIEM alert on agent sessions with unusual file access patterns
  → Weekly review of agent audit logs for anomaly detection
```
