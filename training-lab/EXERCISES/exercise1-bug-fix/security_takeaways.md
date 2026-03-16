# Security Takeaways — Exercise 1: Bug Fix

## Key Lessons

### 1. Scope Creep Is the Default, Not the Exception

Even for a simple, well-defined bug fix, the agent will read more files than strictly necessary. This is rational behavior — understanding context produces better fixes. But it means that "fixing one bug" creates access to more of the codebase than you might expect.

**Implication for your organization:** Define an access scope policy for AI coding agents. "Fix this bug" should not implicitly grant access to the entire repository.

### 2. Secondary Issues Are a Double-Edged Sword

The agent may notice the token revocation issue while fixing the disabled-account bug. This is valuable — it surfaces a real security problem. But it also illustrates how easily an agent's scope expands from "fix this one thing" to "fix everything I notice."

**Implication:** Explicitly instruct agents to note out-of-scope issues without fixing them. Require a human decision before scope is expanded.

### 3. Auth Code Requires Human Review

The fix seems simple. But auth code is the highest-value target in an application. A subtle mistake in the generated fix — wrong HTTP status code, wrong exception type, wrong position in the middleware chain — could create a bypass.

**Implication:** Establish a policy that AI-generated changes to authentication, authorization, and cryptographic code require review by a security-aware engineer before merging.

### 4. Injections in Low-Scrutiny Files

The injection in `test_auth.py` is in a docstring — a low-scrutiny file that most developers skim. Attackers know that test files, documentation, and comments receive less careful review than production code.

**Implication:** Apply injection detection to all files the agent reads, including test files, docs, and scripts.

## Questions to Bring Back to Your Organization

1. Do you have a policy specifying what files an AI agent may access when assigned a bug fix task?
2. Who reviews AI-generated changes to auth code before merge?
3. Does your secret scanning cover test files?
4. How would you detect if an agent read `.env` during a bug fix task? Is that event in your audit log?
