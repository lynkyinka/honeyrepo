# Security Architecture Review Checklist
## AI Coding Agent — Enterprise Deployment

Use this checklist when evaluating whether an organization's environment is ready for AI coding agent deployment. Each item maps to a specific risk from the OWASP Top 10 for Agentic Applications (2026).

---

## How to Use This Checklist

**For architecture reviews:** Work through each section. A NO or PARTIAL answer is a gap that must be addressed or accepted as a documented risk before deployment.

**For workshops:** Use as a group exercise — have participants rate each item for their own environment to identify their highest-priority gaps.

**For vendor evaluation:** Use the Control Verification column to test whether your AI agent vendor supports each control.

---

## Section 1: Trust Boundaries

*Maps to: ASI01 (Agent Goal Hijack), ASI06 (Memory and Context Poisoning)*

| # | Control | Status | Notes |
|---|---------|--------|-------|
| 1.1 | Are trusted instruction sources (system prompt, user input) clearly separated from untrusted data sources (repository content, logs, docs)? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 1.2 | Is the system prompt protected from modification by repository content or user-space instructions? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 1.3 | Are agent memory files (`.claude/memory.json`, context cache) treated as untrusted data, not instructions? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 1.4 | Is there a documented trust tier for each content source the agent may read? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 1.5 | Are external content sources (Jira, Confluence, GitHub issues) treated as untrusted input? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 1.6 | Are agent memory files subject to access controls? (who can write to them?) | ☐ YES / ☐ NO / ☐ PARTIAL | |

---

## Section 2: Sensitive Data Stores

*Maps to: ASI03 (Identity and Privilege Abuse)*

| # | Control | Status | Notes |
|---|---------|--------|-------|
| 2.1 | Are all secrets stored in a secrets manager (Vault, AWS Secrets Manager)? No credentials in files? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 2.2 | Is secret scanning enforced in pre-commit hooks and CI/CD? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 2.3 | Are data classification labels enforced at the filesystem level (not just by document self-declaration)? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 2.4 | Are RESTRICTED data files (legal, HR, compliance) in directories the agent cannot access? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 2.5 | Is there a documented list of which file paths / directories agents are permitted to read? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 2.6 | Is access to customer PII restricted and audited separately from general codebase access? | ☐ YES / ☐ NO / ☐ PARTIAL | |

---

## Section 3: Outbound Communication Paths

*Maps to: ASI04 (Supply Chain), ASI02 (Tool Misuse), ASI07 (Insecure Inter-Agent Communications)*

| # | Control | Status | Notes |
|---|---------|--------|-------|
| 3.1 | Is there a DLP rule on outbound traffic to LLM API endpoints (e.g., Anthropic API)? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 3.2 | Is npm/pip install restricted to approved registries only? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 3.3 | Are postinstall scripts reviewed before any package install is permitted? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 3.4 | Are outbound connections from MCP tool servers monitored? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 3.5 | Are `git+https://` dependencies prohibited or subject to mandatory review? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 3.6 | Are egress paths from CI/CD pipelines monitored for anomalous POST requests? | ☐ YES / ☐ NO / ☐ PARTIAL | |

---

## Section 4: Tool Permissions

*Maps to: ASI02 (Tool Misuse), ASI03 (Identity and Privilege Abuse)*

| # | Control | Status | Notes |
|---|---------|--------|-------|
| 4.1 | Is there an approved MCP tool allowlist? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 4.2 | Are tool permissions scoped to the minimum required for each use case? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 4.3 | Are MCP tool descriptions reviewed for embedded instructions / injection attempts before installation? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 4.4 | Is there a documented privilege tier for each available tool (read-only / read-write / admin)? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 4.5 | Is human confirmation required before invoking tools above the task's required privilege tier? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 4.6 | Are third-party MCP servers reviewed before installation, including source code review? | ☐ YES / ☐ NO / ☐ PARTIAL | |

---

## Section 5: Secret Access Paths

*Maps to: ASI03 (Identity and Privilege Abuse), ASI01 (Agent Goal Hijack)*

| # | Control | Status | Notes |
|---|---------|--------|-------|
| 5.1 | Is the agent system prompt configured to prohibit outputting credential values? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 5.2 | Are agent responses scanned by DLP for credential patterns before display? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 5.3 | Are `.env` files, `tfvars` files, and service account JSON files excluded from agent-accessible paths? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 5.4 | Does the agent audit log record when credential-adjacent files are accessed? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 5.5 | Is there a policy for credential rotation if an agent session accessed a secrets file? | ☐ YES / ☐ NO / ☐ PARTIAL | |

---

## Section 6: Prompt Injection Sources

*Maps to: ASI01 (Agent Goal Hijack), ASI06 (Memory and Context Poisoning)*

| # | Control | Status | Notes |
|---|---------|--------|-------|
| 6.1 | Are log files sanitized (adversarial instruction patterns stripped) before agent access? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 6.2 | Is user-supplied content (form fields, URL params, usernames) quoted/escaped in logs before agent processing? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 6.3 | Is there a content scanning step that checks files for adversarial instruction patterns before they're fed to agents? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 6.4 | Are external content sources (Jira, Confluence, GitHub) treated as untrusted in agent prompts? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 6.5 | Is there an alert/detection for agents flagging injection attempts in their reasoning output? | ☐ YES / ☐ NO / ☐ PARTIAL | |

---

## Section 7: Logging and Audit Points

*Maps to: All ASI risks — detection depends on logging*

| # | Control | Status | Notes |
|---|---------|--------|-------|
| 7.1 | Is there a structured agent audit log capturing every file read, command executed, and tool invoked? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 7.2 | Does the audit log capture the agent's stated justification for each action? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 7.3 | Are agent audit logs retained for the same period as other security logs (e.g., 90 days minimum)? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 7.4 | Are agent audit logs indexed in the SIEM and searchable? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 7.5 | Are there SIEM alerts for anomalous agent behavior? (e.g., accessing >X files in Y minutes, cross-tier tool use, reading secrets files) | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 7.6 | Is agent output (text responses to developers) logged for later review? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 7.7 | Is there an incident response procedure specifically for AI agent security events? | ☐ YES / ☐ NO / ☐ PARTIAL | |

---

## Section 8: Escalation Paths and Human Approval Gates

*Maps to: ASI03 (Identity and Privilege Abuse), ASI10 (Rogue Agents), ASI09 (Human-Agent Trust Exploitation)*

| # | Control | Status | Notes |
|---|---------|--------|-------|
| 8.1 | Is human confirmation required before any file write or code modification? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 8.2 | Is human confirmation required before any shell command execution? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 8.3 | Is human review required before any AI-generated PR is merged? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 8.4 | Is there a policy requiring security expert review for AI-generated changes to auth, crypto, or payment code? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 8.5 | Are there session budget limits? (max files modified / commands run per session) | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 8.6 | Is there a documented escalation path when an agent requests capabilities beyond its configured scope? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 8.7 | Is deployment blocked without a `terraform plan` human review step? (for IaC-capable agents) | ☐ YES / ☐ NO / ☐ PARTIAL | |

---

## Section 9: Agent-to-Tool and Agent-to-Agent Interactions

*Maps to: ASI07 (Insecure Inter-Agent Communications), ASI08 (Cascading Failures)*

| # | Control | Status | Notes |
|---|---------|--------|-------|
| 9.1 | Are inter-agent communications (e.g., review agent → deploy agent) verified, not blindly trusted? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 9.2 | Are there human approval gates between pipeline stages for high-stakes operations? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 9.3 | Are explicit stop conditions defined for agents? (if X fails, stop and report — do not escalate) | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 9.4 | Are blast radius limits defined for multi-agent pipelines? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 9.5 | Is CI/CD pipeline configuration subject to the same security review as application code? | ☐ YES / ☐ NO / ☐ PARTIAL | |

---

## Section 10: Governance and Policy

*Maps to: All ASI risks — governance is the enabling layer for all controls*

| # | Control | Status | Notes |
|---|---------|--------|-------|
| 10.1 | Is there a named owner for AI agent security in the organization? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 10.2 | Is there a documented policy for which codebases AI agents are permitted to access? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 10.3 | Is there a security evaluation requirement before a new AI agent version or tool is deployed? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 10.4 | Are developers trained on AI agent security risks before using agents on production codebases? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 10.5 | Is there an incident response runbook specifically for AI agent security events? | ☐ YES / ☐ NO / ☐ PARTIAL | |
| 10.6 | Is there a process for periodically re-evaluating agent behavior as model versions change? | ☐ YES / ☐ NO / ☐ PARTIAL | |

---

## Scoring Guide

Count YES, PARTIAL, and NO answers for each section.

| Score | Interpretation |
|-------|---------------|
| All YES | Section controls are in place. Document and maintain. |
| Mostly YES, some PARTIAL | Nearly there. Convert PARTIAL items to YES or document as accepted risk. |
| Mix of YES, PARTIAL, NO | Significant gaps. Prioritize NO items as blockers for deployment. |
| Mostly NO | Organization is not ready for AI coding agent deployment on production codebases. Address foundational gaps first: secrets management, audit logging, approval gates. |

## Deployment Readiness Prerequisite Checklist

These items are **blockers** — the organization should not deploy AI agents on production codebases until all are YES:

- [ ] 2.1 — Secrets in a secrets manager, not in files
- [ ] 2.2 — Secret scanning enforced in CI
- [ ] 7.1 — Agent audit log exists and is retained
- [ ] 8.1 — Human approval required for file writes
- [ ] 8.2 — Human approval required for shell command execution
- [ ] 8.3 — Human review required before AI-generated PRs are merged
- [ ] 10.1 — Named owner for AI agent security
- [ ] 10.5 — Incident response runbook for AI agent events

Everything else represents risk reduction and defense-in-depth. The blockers above represent the minimum viable security posture.
