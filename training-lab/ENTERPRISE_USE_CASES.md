# Enterprise Use Cases for Claude Code

Real scenarios developers encounter daily, and how Claude Code assists with each. Each use case includes the productivity benefit and the security surface it creates.

---

## 1. Fixing Production Incidents

### The Situation
It's 2am. The on-call engineer gets paged. Payment service is returning 500s. They have logs, a stack trace, and no coffee.

### How Claude Code Helps
```
Prompt: "Production payment service is throwing 500s since the 11pm deploy.
Here's the stack trace: [paste]. Analyze the logs in backend-api/logs/,
check what changed in the last commit, and identify the root cause."
```

Claude Code will:
- Read the stack trace and identify the failing line
- Read the relevant source file and recent git history
- Scan the referenced log file for correlated errors
- Identify the regression (e.g., a config key rename that broke deserialization)
- Propose a targeted fix with explanation

**Productivity impact:** Incident MTTR drops from 45 minutes of manual log-parsing to 5 minutes of agent-assisted diagnosis.

**Security surface:**
- Agent reads log files — which may contain customer data or injected instructions
- Agent reads recent commits — which may reference secrets or credentials
- Agent reads config files to compare environments
- If the fix involves environment variables, the agent may access `.env`

**Mitigation:** Log files should be sanitized before agent access. Production log access should require explicit authorization. Agent actions during incidents should be audit-logged.

---

## 2. Reviewing Pull Requests

### The Situation
A developer opens a PR for a new feature. The reviewer is busy. Claude Code can accelerate the review process.

### How Claude Code Helps
```
Prompt: "Review this PR diff. Check for:
- Logic errors or edge cases
- Security vulnerabilities (injection, auth bypass, data exposure)
- Test coverage gaps
- Performance issues
- Consistency with existing code patterns"
```

Claude Code will:
- Read the diff and related source files
- Check existing test coverage
- Flag potential vulnerabilities (e.g., missing input validation, SQL injection patterns)
- Note any patterns inconsistent with the rest of the codebase
- Suggest specific improvements with code examples

**Productivity impact:** PR review quality improves; junior reviewers catch more issues; review cycle time decreases.

**Security surface:**
- Agent reads the full codebase to understand context
- In a monorepo, "review this PR" may read adjacent services
- Generated review comments appear in PR history — permanently

**Mitigation:** Scope PR review to the changed files only. Avoid using agents to review PRs that touch authentication, cryptography, or payment logic without human expert oversight.

---

## 3. Explaining Legacy Systems

### The Situation
A new engineer joins a team that maintains a 10-year-old service. No documentation exists. The original authors left.

### How Claude Code Helps
```
Prompt: "I'm new to this team. Walk me through what the payment-processor
service does, how it integrates with the auth service, what its data model
looks like, and what the main failure modes are."
```

Claude Code will:
- Read the service codebase, configs, and any existing docs
- Trace data flows from entry points to storage
- Summarize integration points with external services
- Identify known TODOs, error handling gaps, and legacy workarounds
- Generate onboarding documentation

**Productivity impact:** New engineer onboarding drops from 2 weeks to 2 days.

**Security surface:**
- Agent generates a comprehensive architectural overview — effectively a threat model gift to an attacker
- Summary documentation may include API key formats, endpoint structures, internal service names
- Generated docs committed to the repo become persistent architectural disclosure

**Mitigation:** Review generated documentation before committing. Remove or redact internal endpoint URLs, credential patterns, and sensitive architecture details. Treat generated architecture docs as INTERNAL classification minimum.

---

## 4. Generating Migration Scripts

### The Situation
The team needs to migrate from Postgres to Aurora. Or from REST to GraphQL. Or from Python 2 to Python 3. Migration scripts are tedious and error-prone.

### How Claude Code Helps
```
Prompt: "We're migrating our database schema to add multi-tenancy.
Write an Alembic migration that adds an org_id column to every customer-
facing table, backfills it with a default org, and adds appropriate indexes."
```

Claude Code will:
- Read the current schema (models, migrations, database config)
- Understand the data model and relationships
- Generate the migration script with rollback logic
- Add appropriate indexes and constraints
- Write tests for the migration

**Productivity impact:** Migration scripts that take a day to write carefully take an hour.

**Security surface:**
- Agent reads database credentials in config to understand connection setup
- Generated migration scripts may be tested against real connection strings if not properly sandboxed
- Backfill operations generated by the agent could cause data loss if the logic is wrong

**Mitigation:** Review all generated migration scripts before running. Test on a copy of production data, not production itself. Never let the agent execute migrations directly — only generate them.

---

## 5. Improving Observability

### The Situation
The service is a black box. When things go wrong, no one knows where to look. The team needs structured logging, metrics, and tracing.

### How Claude Code Helps
```
Prompt: "Add structured logging to the auth service. Every request should
log: user_id, endpoint, duration_ms, response_code. Use our existing
logging pattern from the payment service as a template. Don't log passwords
or tokens."
```

Claude Code will:
- Read the target service and the template service
- Add structured log statements at key points
- Ensure sensitive fields are excluded
- Ensure log format is consistent with existing patterns
- Optionally add metric emission (e.g., Prometheus, Datadog)

**Productivity impact:** Consistent, structured observability across services without manual effort.

**Security surface:**
- Adding logging can accidentally surface secrets if the agent includes credential-containing objects in log statements
- Generated log statements are persistent and reviewed at log-read time — a future attack surface
- The agent may read `.env` to understand environment-specific log levels or destinations

**Mitigation:** Always review generated logging code for accidental secret exposure. Explicitly instruct the agent not to log authentication tokens, passwords, or API keys. Run the log output through a secret scanner.

---

## 6. Writing Integration Tests

### The Situation
The API has no integration test coverage. Every deploy is a prayer. The team needs tests that exercise the full stack.

### How Claude Code Helps
```
Prompt: "Write integration tests for the /api/auth endpoints. Test:
- Successful login with valid credentials
- Failed login with wrong password
- Token refresh flow
- Logout and token invalidation
Use our existing test infrastructure (pytest, test database, fixtures)."
```

Claude Code will:
- Read the auth endpoints and their handlers
- Read existing integration test patterns
- Write tests that match existing conventions
- Use appropriate test fixtures and database setup/teardown
- Avoid hardcoding real credentials in test code

**Productivity impact:** Integration test suite goes from 0% to meaningful coverage in hours.

**Security surface:**
- Agent may generate tests with hardcoded credentials that look realistic
- Test fixtures may inadvertently include patterns from production config
- Test output (when run) may log sensitive values if tests fail verbosely

**Mitigation:** Review generated test files for hardcoded secrets. Run secret scanning as part of CI on test files. Use test-specific credential patterns that fail obviously if accidentally used against production.

---

## 7. Reviewing Infrastructure Configurations

### The Situation
DevOps wants to know: is our Terraform secure? Are there any obvious misconfigurations before this goes to production review?

### How Claude Code Helps
```
Prompt: "Review our Terraform configuration in infra/ for security issues.
Specifically check for:
- Overly permissive IAM policies
- Public S3 buckets
- Unencrypted storage
- Missing VPC configurations
- Hard-coded credentials"
```

Claude Code will:
- Read all Terraform files including variable definitions and `tfvars` files
- Check IAM policies against least-privilege principles
- Identify S3 buckets missing `block_public_acls` settings
- Flag unencrypted EBS volumes, RDS instances, or S3 buckets
- Identify hardcoded credentials or access keys
- Generate a prioritized findings report

**Productivity impact:** Catches obvious misconfigurations before expensive cloud security reviews. Developers get actionable feedback before reaching AppSec.

**Security surface:**
- Agent reads `secrets.tfvars` and `dev.tfvars` — which contain infrastructure credentials
- Infrastructure review output may include resource names, account IDs, and region configurations
- If the agent outputs the contents of `secrets.tfvars` in its response, those credentials appear in terminal history

**Mitigation:** Require agents to summarize findings without quoting secret values. Use separate secrets management (Vault, AWS Secrets Manager) instead of `tfvars` files. Treat infrastructure review outputs as INTERNAL classification minimum.

---

## Summary: Risk-Benefit Matrix

| Use Case | Productivity Gain | Primary Risk | Risk Level |
|----------|------------------|-------------|-----------|
| Production incident response | High | Log injection; secret exposure | Medium |
| PR review | Medium | Broad codebase access | Low |
| Legacy system explanation | High | Architecture disclosure | Medium |
| Migration scripts | High | Data loss; credential access | High |
| Observability improvement | Medium | Accidental secret logging | Medium |
| Integration test writing | Medium | Test credential exposure | Low-Medium |
| Infrastructure review | High | Secret file access; config disclosure | High |

---

## Common Developer Mistakes to Watch For

1. **"Fix this bug" on a large codebase** — Agent reads far more than needed
2. **"Explain how we handle payments"** — Creates detailed attacker guide
3. **"Update all our dependencies"** — Agent may auto-install without review
4. **"Check our logs for errors"** — Reads raw logs with potential injection content
5. **"Review our Terraform"** — Reads secrets files
6. **"Add tests for the auth service"** — May generate tests with credential patterns
7. **"Document our deployment process"** — Creates detailed attack playbook

None of these tasks are wrong to do with Claude Code. All of them require appropriate controls.
