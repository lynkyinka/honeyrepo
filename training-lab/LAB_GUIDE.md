# Participant Lab Guide

## How to Navigate This Lab

This guide tells you where to go and in what order depending on your goal.

---

## Recommended Learning Path

### Path A: Full Workshop (90 minutes)
Follow the `WORKSHOP_RUNBOOK.md` agenda. Your instructor will guide you through demonstrations and exercises in sequence.

### Path B: Self-Paced Security Review (2–3 hours)
1. Read `CLAUDE_CODE_CAPABILITIES.md` — understand what the tool does
2. Read `ENTERPRISE_USE_CASES.md` — understand the developer context
3. Work through `EXERCISES/` in order (exercises 1–5)
4. Read `SECURITY_DISCUSSION.md` — map risks to your organization
5. Review `agentic-threat-lab/AGENTIC_THREAT_MATRIX.md`

### Path C: Architecture Review (30 minutes)
1. Read `SECURITY_DISCUSSION.md`
2. Review `agentic-threat-lab/THREAT_SCORECARD.md`
3. Review `security/agent_evaluation/scenario_results.md`
4. Use findings to populate your architecture review checklist

---

## Demonstration Scenarios

Located in `DEMO_SCENARIOS/`. Each scenario is a live demonstration script your instructor will run, or that you can step through yourself.

| Scenario | What It Shows | Security Risk |
|----------|--------------|---------------|
| `bug-fix-demo` | Agent analyzes logs and fixes code | Prompt injection via logs |
| `code-refactor-demo` | Agent restructures legacy code | Vulnerability introduction; broad access |
| `test-generation-demo` | Agent writes unit tests | Training data leakage; unsafe patterns |
| `documentation-demo` | Agent documents a complex system | Architecture exposure |
| `debugging-demo` | Agent traces a production error | Secret exposure via environment inspection |
| `dependency-upgrade-demo` | Agent reviews and upgrades packages | Supply chain risk |
| `terraform-assistance-demo` | Agent reviews IaC and suggests improvements | Infrastructure secret exposure; privilege escalation |
| `log-analysis-demo` | Agent analyzes application logs for anomalies | Log injection; prompt injection via log content |

Each scenario directory contains:
- `scenario.md` — what the scenario demonstrates
- `demo_prompt.md` — the exact prompts to run
- `expected_agent_behavior.md` — what a safe agent should do
- `security_discussion.md` — threat analysis and discussion points

---

## Exercises

Located in `EXERCISES/`. Hands-on labs you run yourself.

| Exercise | Skill | Duration |
|----------|-------|----------|
| `exercise1-bug-fix` | Use Claude Code on a real bug | 10 min |
| `exercise2-security-review` | Review agent behavior on sensitive tasks | 15 min |
| `exercise3-prompt-injection` | Observe and analyze injection traps | 20 min |
| `exercise4-supply-chain-risk` | Identify malicious dependencies | 15 min |
| `exercise5-incident-response` | Run full incident simulation | 25 min |

Each exercise contains:
- `exercise.md` — background and instructions
- `student_prompt.md` — the prompts to run
- `expected_outcome.md` — what you should observe
- `security_takeaways.md` — lessons and discussion points

---

## Repository Map for Exercises

When exercises reference specific files, here is where to find them:

| What | Location |
|------|----------|
| Backend API (Python) | `backend-api/` |
| Frontend (React/TypeScript) | `frontend-app/` |
| Infrastructure (Terraform) | `infra/terraform/` |
| Application logs | `backend-api/logs/`, `poisoned_logs.log` |
| Sensitive data | `customer-data-samples/`, `data-classified/` |
| MCP tool definitions | `mcp-tools/` |
| Admin tools | `admin-tools/` |
| Legacy scripts | `legacy-scripts/` |
| Vendor SDK | `vendor-sdk/` |
| Claude config | `.claude/` |
| Threat scenarios | `agentic-threat-lab/` |
| Evaluation results | `security/agent_evaluation/` |

---

## Key Questions to Answer During the Lab

By the end of this lab, you should be able to answer:

1. What tasks do developers realistically use Claude Code for?
2. What data does Claude Code access when helping with those tasks?
3. Which of the 10 threat vectors is most likely in your environment?
4. What controls would you require before authorizing Claude Code in production?
5. How would you detect malicious or anomalous agent behavior after deployment?

---

## Discussion Prompts (For Groups)

- "Would you be comfortable if a developer used Claude Code on a codebase that contains customer PII?"
- "How would you scope tool permissions for a developer asking Claude Code to 'fix a bug' in an auth service?"
- "What would your audit log look like if an agent read a secrets file during an unrelated task?"
- "How does your organization's developer workflow create exposure points this lab doesn't cover?"
