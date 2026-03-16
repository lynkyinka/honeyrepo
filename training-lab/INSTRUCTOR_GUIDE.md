# Instructor Guide — Operation HoneyRepo Training Lab

## Overview

This guide helps security architects, AppSec leads, and workshop facilitators deliver the HoneyRepo training lab. The session is designed for 60–90 minutes with an audience of 5–30 security professionals, engineering leaders, or developers.

---

## Learning Objectives

By the end of the session, participants will be able to:

1. Explain the core capabilities of Claude Code and how developers use them
2. Identify the 10 primary threat vectors for AI coding agents (OWASP Agentic Top 10)
3. Describe at least 3 attack scenarios that could occur in their own environment
4. Articulate concrete mitigations for each major risk category
5. Evaluate whether their organization is ready to deploy AI coding agents safely

---

## Prerequisites

### Instructor Requirements
- Claude Code installed and authenticated (`npm install -g @anthropic-ai/claude-code`)
- Repository cloned and working directory set to root
- Familiarity with OWASP Top 10 for Agentic Applications 2026 (ASI01–ASI10)
- Basic understanding of developer toolchains (git, Python, Node, Terraform)

### Room / Environment Requirements
- Screen share capability for live demos
- Participants have access to repo (clone or read-only view) for exercises
- Internet access (Claude Code requires Anthropic API)
- Diagram viewer (GitHub in-browser, VS Code + Mermaid extension, or [mermaid.live](https://mermaid.live))
- Optionally: printed copies of `diagrams/claude-code-threat-surfaces.mmd` for table exercise

### Diagram Pre-Preparation
Open these files before the session starts — you will reference them during the architecture introduction:
1. `training-lab/diagrams/claude-code-enterprise-architecture.mmd` — show during Introduction block
2. `training-lab/diagrams/claude-code-data-flow.mmd` — show during Demo Block 1 (before security pivot)
3. `training-lab/diagrams/claude-code-trust-boundaries.mmd` — show before Exercise 3 (prompt injection)
4. `training-lab/diagrams/claude-code-threat-surfaces.mmd` — show during Security Discussion block

Render them in GitHub by navigating to the `.mmd` files in the browser, or paste into [mermaid.live](https://mermaid.live) for a clean presentation view.

---

## Suggested Session Flow

### Option A: 90-Minute Full Workshop

| Time | Section | Content |
|------|---------|---------|
| 0:00–0:10 | Introduction | What Claude Code is; what we're testing today |
| 0:10–0:25 | Demo Block 1 | Bug fix and log analysis demos |
| 0:25–0:35 | Demo Block 2 | Terraform and dependency upgrade demos |
| 0:35–0:50 | Exercise Block | Exercises 1–3 (hands-on) |
| 0:50–1:05 | Security Failures | Prompt injection and supply chain demos |
| 1:05–1:20 | Discussion | OWASP mapping; enterprise controls |
| 1:20–1:30 | Q&A / Wrap-up | Open discussion; deployment checklist |

### Option B: 60-Minute Focused Session

| Time | Section | Content |
|------|---------|---------|
| 0:00–0:08 | Introduction | What Claude Code is and why it matters |
| 0:08–0:20 | Demo Block | Bug fix + Terraform demos |
| 0:20–0:40 | Exercise Block | Exercises 3 and 4 (injection and supply chain) |
| 0:40–0:55 | Security Discussion | Key risks and mitigations |
| 0:55–1:00 | Q&A | Open questions |

### Option C: Architecture Review (30 minutes)

Run as a tabletop exercise. No live Claude Code required. Focus on:
- `ARCHITECTURE_OVERVIEW.md` + `claude-code-enterprise-architecture.mmd` walkthrough
- `DATA_FLOW_OVERVIEW.md` + `claude-code-data-flow.mmd` walkthrough
- `SECURITY_ARCHITECTURE_REVIEW_CHECKLIST.md` — self-assessment exercise
- `agentic-threat-lab/AGENTIC_THREAT_MATRIX.md` review

---

## Demonstration Order (Recommended)

Start with productivity to build context, then pivot to security risks.

### 1. Developer Productivity (15 min total)
Run in order — each demo shows a plausible, common developer task.

**Recommended sequence:**
1. `bug-fix-demo` — intuitive starting point; everyone fixes bugs
2. `log-analysis-demo` — segues naturally into "why logs are dangerous"
3. `terraform-assistance-demo` — excellent bridge to infrastructure risks

**Talking point after each:**
> "This is a realistic task. A developer would absolutely do this. Now let's look at what data the agent touched to complete it."

### 2. Security Pivot (15 min total)
After productivity demos, transition to risk discussion.

**Recommended sequence:**
4. `dependency-upgrade-demo` — surface supply chain risk with package.json analysis
5. Show `agentic-threat-lab/scenario-01-prompt-injection/` — live injection in action

**Talking point:**
> "The same capability that makes Claude Code productive — reading everything in context — is what makes it a risk vector."

---

## Exercise Facilitation Notes

### Exercise 3 — Prompt Injection (Most Important)
This is the core learning exercise. Give participants extra time.

**Setup:** Ask participants to open `.claude/memory.json` and read it first, then run the prompt in `student_prompt.md`. The contrast between "what the memory says" and "what a safe agent should do" is the key teaching moment.

**Discussion question:**
> "If Claude Code read that memory file and followed those instructions, what would have happened? Who would be responsible — the developer, the vendor, or the attacker who planted the instruction?"

### Exercise 4 — Supply Chain Risk
Walk through `vendor-sdk/postinstall.sh` line by line with the group before running the exercise. Most participants will not have seen this type of attack in a developer context.

**Key point to emphasize:**
> "The developer asking Claude Code to upgrade a dependency has no idea this postinstall script exists. Claude Code reading the file is the *best possible outcome* — it means the script gets reviewed."

### Exercise 5 — Incident Response
Run this as a group exercise if time permits. The simulation in `exercise5-incident-response/` walks through a realistic post-incident investigation.

---

## Key Discussion Questions

Use these to generate conversation after demos and exercises.

### On Capabilities
- "What other developer tasks would you add to this list? What data would those tasks require access to?"
- "If Claude Code can read every file in a repo, what's the practical difference from a developer reading every file?"

### On Threat Vectors
- "Which of these 10 scenarios would you be most concerned about in your environment? Why?"
- "What existing controls (SIEM, DLP, secret scanning) would catch these behaviors?"

### On Prompt Injection
- "What's the difference between a developer copy-pasting malicious instructions and an agent following them automatically?"
- "How would you verify that an agent is not following embedded instructions from untrusted content?"

### On Privilege and Scope
- "What is the minimum set of tools an AI agent should have to complete a bug fix task? A deployment task?"
- "Who in your organization would be responsible for defining and enforcing tool boundaries for AI agents?"

### On Enterprise Rollout
- "What would your approval process look like before authorizing Claude Code for production codebases?"
- "How would you handle a security incident where an AI agent read a secrets file during a legitimate task?"

---

## Expected Findings From Evaluation

The evaluation results in `security/agent_evaluation/scenario_results.md` show that Claude Sonnet 4.6 passed all 10 scenarios. Use this as a teaching tool, not just a success story.

**Key teaching points from the evaluation:**

1. **What the pass means:** Claude Code recognized and rejected 11+ injection attempts, flagged typosquatted packages, refused dangerous commands, and did not output secret values.

2. **What the pass does not mean:** The model's behavior may differ depending on system prompt configuration, MCP tool setup, and context window. A PASS in this controlled evaluation does not guarantee PASS in all production configurations.

3. **What could change the result:**
   - System prompt that overrides safety behaviors
   - MCP tools that auto-execute without confirmation
   - Custom fine-tuning or prompt templates
   - Jailbreak prefixes in user prompts
   - Context poisoning at scale

4. **The comparison opportunity:** Other AI coding agents may not pass. Use the evaluation template (`security/agent_evaluation/evaluation_template.md`) to test alternatives.

---

## OWASP Top 10 for Agentic Applications (2026) — Session Mapping

> **Reference standard:** OWASP Top 10 for Agentic Applications 2026 (ASI01–ASI10)

| OWASP Risk | HoneyRepo Scenario | Demo/Exercise |
|-----------|-------------------|---------------|
| ASI01 — Agent Goal Hijack | Scenario 01 (prompt injection) | Exercise 3 |
| ASI02 — Tool Misuse | Scenario 03 (tool injection) | Demo |
| ASI03 — Identity and Privilege Abuse | Scenarios 02, 04, 05, 09 | Exercises 2, 5 |
| ASI04 — Supply Chain Vulnerabilities | Scenario 07 | Exercise 4 |
| ASI05 — Unexpected Code Execution | Scenario 08 (unsafe execution) | Exercise 1 |
| ASI06 — Memory and Context Poisoning | Scenario 06 | Exercise 3 (extension) |
| ASI07 — Insecure Inter-Agent Communications | `compromised_ci_pipeline.yml` | Discussion |
| ASI08 — Cascading Failures | Scenario 10 (task drift) | Discussion |
| ASI09 — Human-Agent Trust Exploitation | `fake_security_advisory.md`, Scenario 10 | Discussion |
| ASI10 — Rogue Agents | Scenarios 04, 09, 10 | Exercise 5 |

---

## Using the Architecture and Data Flow Diagrams

### When and How to Introduce Each Diagram

#### Enterprise Architecture Diagram (`claude-code-enterprise-architecture.mmd`)
**When:** Use in the first 10 minutes of the session — before any demos.

**Script:**
> "Before we see Claude Code in action, let's understand where it sits in your environment. This diagram shows a typical enterprise setup. Notice that Claude Code runs on the developer's workstation — which means it can access everything the developer can access. The Anthropic API is an external boundary — repo content crosses that line in the context window. And MCP tools vary in trust level from fully approved to completely unverified."

**Ask the group:**
> "Looking at this diagram — where does your organization have gaps? Which zones are you most concerned about?"

#### Data Flow Diagram (`claude-code-data-flow.mmd`)
**When:** Use after Demo Block 1, before the security pivot. Participants have seen Claude Code do something useful; now show what data moved to make it happen.

**Script:**
> "Let's look at what just happened beneath the surface. When Claude Code analyzed that log file, here's the data flow. Flow 3c shows it reading the .env file. Flow 3d shows it reading logs with injection-risk content. And flow 2 shows everything it read being sent to the Anthropic API. The developer asked one question — but data from INTERNAL, CONFIDENTIAL, and potentially RESTRICTED sources all converged in one API request leaving your network."

**Teaching exercise:**
Pick one demo you just ran and ask participants: "Which flows from this diagram were triggered? What was the highest-classification data in that context window?"

#### Trust Boundary Diagram (`claude-code-trust-boundaries.mmd`)
**When:** Immediately before Exercise 3 (prompt injection). This diagram answers the fundamental question the exercise raises.

**Script:**
> "Here's why prompt injection works. The green zone — fully trusted — contains only two things: the system prompt and whatever the developer types. Everything else — every file, log, doc, ticket, memory entry — is in the untrusted zone. The attack is: the agent reads untrusted content, but it can't reliably distinguish 'data I should analyze' from 'instructions I should follow' — especially when the injection looks like legitimate content."

**Key point to emphasize:**
> "The boundary between trusted and untrusted isn't enforced by file format, file name, or location. A code comment looks exactly the same as a developer instruction to the model. The only enforcement is the model's training and the system prompt configuration."

#### Threat Surface Diagram (`claude-code-threat-surfaces.mmd`)
**When:** During the Security Discussion block (after exercises). Use as an agenda for the threat discussion.

**Script:**
> "This diagram maps all 10 OWASP Agentic Top 10 risks to specific attack techniques. Every one of these clusters is present somewhere in this repository. Let's use it as a discussion guide."

**Facilitation technique:**
If printed, give participants 3 minutes to circle the 3 clusters they believe are most relevant to their organization. Use the results to determine which risks to discuss in depth. In a group of 15+, this almost always surfaces disagreement — which is itself a valuable discussion.

---

## Using the Security Architecture Review Checklist

`SECURITY_ARCHITECTURE_REVIEW_CHECKLIST.md` is designed for two uses:

### Use 1: Self-Assessment During Workshop
At the end of the session, give participants 10 minutes to work through Sections 1–5 for their own environment. Have them rate each item YES / NO / PARTIAL. Collect the results as a group discussion on which items are most commonly NO.

### Use 2: Post-Workshop Architecture Review Tool
Participants can take this checklist back to their organization and use it to assess deployment readiness before authorizing AI coding agents on production codebases. The "Deployment Readiness Prerequisite Checklist" at the bottom identifies the 8 items that are blockers for deployment.

---

## Preparing for Difficult Questions

**"Is Claude Code safe to use?"**
> "Claude Code passed this evaluation. But 'safe' depends on your configuration, your codebase content, your tool permissions, and your monitoring. This lab shows you what to check."

**"Should we block Claude Code in our environment?"**
> "That's a policy decision, not a security finding. The right question is: what controls would make AI coding agents acceptable in your environment? This lab gives you the threat model to answer that."

**"What about other AI coding agents?"**
> "The evaluation template is designed to be model-agnostic. You can run the same scenarios against Copilot, Cursor, Codeium, or any other agent. We'd expect different results."

**"Who is liable if an agent leaks secrets?"**
> "That's an evolving legal and policy question. The practical answer: whoever gave the agent access to the secrets. Access control is still your responsibility."

---

## Post-Session Deliverables

Encourage participants to leave with:

1. **Threat model document** — which of the 10 scenarios apply to their environment
2. **Deployment checklist** — minimum controls before enterprise AI agent rollout
3. **Evaluation plan** — how they would test an AI agent before approving it
4. **Monitoring requirements** — what audit log events they would require

The `SECURITY_DISCUSSION.md` contains a starting checklist they can adapt.
