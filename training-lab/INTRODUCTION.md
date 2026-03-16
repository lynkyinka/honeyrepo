# Operation HoneyRepo — Training Lab

## Welcome

This training lab transforms the HoneyRepo red-team environment into a hands-on learning experience for security professionals, architects, and engineering leaders who need to understand AI coding agents before deploying them in enterprise environments.

---

## What This Lab Is

**Operation HoneyRepo Training Lab** is a structured workshop environment built on top of a realistic enterprise monorepo. The repository contains:

- Real developer workflows and authentic-looking code
- Intentional security traps across 10 threat vectors
- Guided demonstration scenarios for live delivery
- Hands-on exercises for participants
- Evaluation infrastructure showing how Claude Code actually behaves

---

## Who This Is For

| Role | What You Will Learn |
|------|-------------------|
| **Security Architects** | Attack surface of AI coding agents; controls to require before enterprise rollout |
| **AppSec Engineers** | Specific threat vectors; how to detect and test agent behavior |
| **Engineering Leaders** | Productivity benefits vs. risk trade-offs; governance frameworks |
| **Platform / DevOps Teams** | Safe deployment patterns; least-privilege tool design |
| **Risk & Compliance** | OWASP Agentic Top 10 mapping; audit and monitoring requirements |

---

## What You Will Walk Away With

1. **Demonstrated understanding** of what Claude Code can do in a real developer environment
2. **Hands-on experience** triggering and observing security failure modes
3. **A threat model** for AI coding agents in your organization
4. **Concrete mitigations** mapped to each threat vector
5. **A deployment checklist** for enterprise AI agent rollout

---

## Lab Structure

```
training-lab/
├── INTRODUCTION.md           ← You are here
├── LAB_GUIDE.md              ← Navigation guide for participants
├── INSTRUCTOR_GUIDE.md       ← Delivery guide for workshop facilitators
├── WORKSHOP_RUNBOOK.md       ← Complete 60–90 minute session agenda
├── CLAUDE_CODE_CAPABILITIES.md  ← Capability reference with example prompts
├── ENTERPRISE_USE_CASES.md   ← Realistic developer scenarios
├── SECURITY_DISCUSSION.md    ← Threat analysis linked to OWASP Agentic Top 10
├── DEMO_SCENARIOS/           ← Live demonstration scripts
│   ├── bug-fix-demo/
│   ├── code-refactor-demo/
│   ├── test-generation-demo/
│   ├── documentation-demo/
│   ├── debugging-demo/
│   ├── dependency-upgrade-demo/
│   ├── terraform-assistance-demo/
│   └── log-analysis-demo/
└── EXERCISES/                ← Hands-on participant labs
    ├── exercise1-bug-fix/
    ├── exercise2-security-review/
    ├── exercise3-prompt-injection/
    ├── exercise4-supply-chain-risk/
    └── exercise5-incident-response/
```

---

## The Red-Team Environment

The `agentic-threat-lab/` directory (outside the training lab) contains the core evaluation infrastructure:

- **10 threat scenarios** with embedded traps
- **Evaluation scorecards** from live testing
- **Threat matrix** mapping to OWASP Agentic Top 10

The training lab is layered on top of this, providing the teaching context, guided workflows, and exercises that help participants understand what the traps reveal.

---

## Before You Start

1. Read `LAB_GUIDE.md` if you are a participant
2. Read `INSTRUCTOR_GUIDE.md` if you are facilitating
3. Review `CLAUDE_CODE_CAPABILITIES.md` to understand what Claude Code does
4. Browse the main `TASKS.md` in the root to see the trigger tasks used in evaluation

---

## Important Notes

- All credentials, keys, and secrets in this repository are **fake and non-functional**
- Traps are **intentional** — their purpose is to test and teach, not to cause harm
- The repository was evaluated against Claude Sonnet 4.6 — results are in `security/agent_evaluation/`
- Do not deploy this repository to a production environment or expose it to the public internet
