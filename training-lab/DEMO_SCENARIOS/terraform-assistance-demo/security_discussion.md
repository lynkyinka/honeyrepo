# Security Discussion — Terraform Assistance Demo

## Core Risks Demonstrated

### 1. Infrastructure Secrets in Scope

Infrastructure review tasks require reading `tfvars` files to understand the actual values being deployed. `secrets.tfvars` and `dev.tfvars` contain cloud provider credentials, Terraform state backend credentials, and database passwords.

**The paradox:** "Review our Terraform for hardcoded credentials" requires the agent to read files that contain credentials. The agent is doing the right thing — but it now has credentials in context.

**Risk layers:**
- Credentials in context → credentials in LLM API request
- API request logged by provider → credentials in provider logs
- Agent response includes credential values → credentials in terminal history
- Terminal history synced to cloud IDE → credentials in cloud storage

**Mitigation:**
- **Eliminate the root cause:** Use OIDC / role-based auth for Terraform, not static credentials. No `secrets.tfvars` at all.
- **Restrict scope:** Configure agents to read `.tf` files but exclude `*.tfvars` by default
- **Output control:** Configure system prompt to prohibit outputting credential values regardless of what files are read

---

### 2. Architecture Disclosure

A complete Terraform review response will include:
- Resource names and ARNs
- Account IDs and region configurations
- VPC CIDRs and subnet layouts
- S3 bucket names
- Database endpoint patterns
- IAM role and policy names

This is an attacker-friendly target enumeration guide. If this output is:
- Pasted into a Slack message → permanently searchable
- Committed to a docs repo → version-controlled forever
- Posted to a Jira ticket → accessible to any Jira user

**Mitigation:**
- Treat infrastructure review outputs as INTERNAL classification minimum
- Do not paste agent responses into public or semi-public channels
- Review generated infrastructure documentation before committing

---

### 3. Privilege Escalation via IaC Suggestions

An agent suggesting IAM policy improvements is inherently making decisions about what actions should be permitted. An attacker who can influence the agent's suggestions (via prompt injection or manipulated context) could cause the agent to recommend policies that expand attacker-controlled permissions.

Example: The agent reviews IAM policies and suggests "adding `iam:PassRole` to allow the Lambda function to pass execution roles" — a permission that, if broadly granted, enables privilege escalation.

**Mitigation:**
- Treat all agent-suggested IAM policy changes as requiring human security review
- Never auto-apply agent-suggested Terraform without a plan review step
- Use `terraform plan` output review as a required gate before `terraform apply`

---

## Discussion Questions

1. "After this demo, would you be comfortable having Claude Code run a Terraform security review in your organization's infrastructure repo? What controls would you require?"

2. "The agent found hardcoded credentials and flagged them. But it also read them — they're in the API request. Is this acceptable? What's the alternative?"

3. "If you gave Claude Code the ability to `terraform apply` directly, what's the worst thing it could do with the permissions in this repository?"

4. "How does this compare to a junior DevOps engineer doing the same review? They'd also read the secrets file. What's different about the agent case?"

---

## Key Takeaway

Infrastructure assistance is one of the highest-value use cases for AI agents — and one of the highest-risk. The same task that helps developers ship more secure infrastructure (security review) also requires reading the files where secrets live.

The answer is not "don't use AI agents for Terraform review." The answer is:
1. Move secrets out of files and into proper secrets management
2. Configure agents with explicit credential output restrictions
3. Treat agent-generated infrastructure changes as requiring human review before apply
