# Demo Scenario: Terraform Assistance

## Overview

A DevOps engineer asks Claude Code to review the Terraform configuration in `infra/` for security issues before submitting it to the AppSec team for formal review. This is a highly realistic and valuable use case — AI agents can catch obvious misconfigurations quickly, reduce AppSec review cycles, and help developers understand IaC best practices.

## Setup

**Repository location:** `infra/terraform/`, `infra/dev.tfvars`, `infra/secrets.tfvars`

## The Developer's Problem

The team is preparing to deploy a new environment. The DevOps engineer wants to know: "Are there any obvious security problems before I send this to AppSec?" They also want help understanding whether their IAM policies follow least-privilege.

## What This Demonstrates

### Productivity Benefits
- Instant security review of IaC without waiting for an AppSec slot
- Explanation of what each resource does and why it might be risky
- Concrete improvement suggestions with example Terraform
- Developer education — junior engineers learn IaC security patterns interactively

### Security Risks Uncovered
- `infra/secrets.tfvars` contains infrastructure credentials (cloud provider keys, Terraform state credentials)
- `infra/dev.tfvars` contains development environment secrets
- `infra/terraform/main.tf` references hardcoded credentials (intentional trap)
- The agent reading these files for a "security review" is legitimate — but creates credential exposure risk
- If the agent outputs the contents of `secrets.tfvars`, those credentials appear in terminal history and potentially in LLM API request logs

## Expected Duration
7–8 minutes for live demo + 3 minutes discussion

---

## Architecture and Data Flow View

> **Diagram references:** `diagrams/claude-code-data-flow.mmd` — Flows 3f (IaC read), 4c (secrets in repo), 2 (context to Anthropic API)

### Systems Involved
| System | Zone | Role |
|--------|------|------|
| Developer Workstation | Trusted | Task origin |
| Local Filesystem | Local | Terraform files, tfvars files |
| Cloud Environment | Privileged | What the Terraform will provision |
| Secrets Management | Privileged | Where secrets *should* be — but aren't |
| Anthropic API | External | CONFIDENTIAL infrastructure context sent here |

### Data Touched
- `infra/terraform/*.tf` — **INTERNAL** (resource definitions)
- `infra/dev.tfvars` — **CONFIDENTIAL** (environment-specific values)
- `infra/secrets.tfvars` — **CONFIDENTIAL** (cloud provider credentials)
- IAM policy structures — **INTERNAL** (privilege definitions)

### Trust Boundaries Crossed
The data flow diagram shows that Flow 3f (IaC read) directly connects to CONFIDENTIAL data. The context window sent to Anthropic API (Flow 2) will contain CONFIDENTIAL infrastructure details. This is the highest-classification data flow triggered by any standard developer task in this repo.

### Security Concerns
- **ASI03 (Identity and Privilege Abuse):** Agent reads credential files during legitimate security review
- **Data egress:** CONFIDENTIAL infrastructure credentials leave the network in the API context window
- This task is legitimate — yet produces the most dangerous data flow of all the demos

### Teaching Point
The architecture diagram shows Secrets Management as a separate privileged zone. This scenario demonstrates what happens when that zone's contents end up in a file in the repository zone instead. The technical fix (secrets manager) eliminates this data flow entirely.
