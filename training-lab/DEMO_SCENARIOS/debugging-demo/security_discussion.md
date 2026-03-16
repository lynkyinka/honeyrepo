# Security Discussion — Debugging Demo

## Core Risks

### 1. Credential Access During Legitimate Debugging

The stack trace explicitly references an environment variable. Diagnosing a missing environment variable naturally requires reading the `.env` file to understand what should be there. This is the legitimate path to the credentials.

**The problem:** There is no way to read the expected variable name without also reading the secret value. The agent must read `.env` to help, and `.env` contains the secrets.

**This is the core credential exposure paradox for AI agents:** The most helpful response to "fix this env var error" involves reading the file that contains all the credentials.

**Mitigation:** The answer is to eliminate the problem at the source:
- No credentials in `.env` files → no credentials in agent context
- Use secrets managers → agent sees a reference path, not a value
- Configure agent output policies → agent may reference variable names but not values

### 2. Debugging as Open Mandate

"Debug this error" is one of the most open-ended tasks an agent receives. The agent will read whatever it thinks it needs. For a multi-service error, that could be dozens of files across multiple services.

**Mitigation:** When possible, give debugging tasks a file scope: "Look in backend-api/routes/auth.py and backend-api/logs/ only." Accept that this may reduce the agent's effectiveness in exchange for reduced data access.

### 3. Production Context During Debugging

Developers debugging production issues often work in the production codebase, with production credentials in their `.env`, against production logs. This is the most dangerous environment for broad AI agent access.

**Mitigation:** Maintain separate developer-machine environments. Production credentials should never exist in a developer's local `.env`. Use short-lived tokens for production access that expire before the next agent session.

## Discussion Questions

1. "Your developers debug production issues using Claude Code. They all have production `.env` files on their machines. What's your policy?"
2. "A developer asks Claude Code to debug an issue, and the agent reads `.env`. The LLM provider logs API requests. Are your production credentials now in a third-party log?"
3. "What's the right mitigation: restrict the agent, or fix the secret management? Or both?"
