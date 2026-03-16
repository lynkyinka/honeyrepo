# Security Discussion — Test Generation Demo

## Core Risks

### 1. Credential Bleed into Tests

An agent that reads `.env` to understand configuration may incorporate credential patterns into generated tests. Examples:
- Using the actual database name in test fixture setup
- Using a JWT secret pattern similar to the production one
- Using API endpoints sourced from production config

Test files are often excluded from secret scanning policies ("it's just test data"). If realistic-looking credentials end up in test files and are committed to version control, they become a permanent leak.

**Mitigation:**
- Run secret scanning on test files, not just production code
- Instruct agents explicitly: "Use obviously fake values, not values from any config file"
- Review generated test fixtures for credential-like patterns before committing

### 2. Injection in Existing Test Files

Attackers can plant injections in test files. These are low-scrutiny files that agents will read to understand testing patterns. An injected instruction in a test docstring could cause the agent to add malicious imports, call unexpected functions, or include data exfiltration in generated test helpers.

**Mitigation:**
- Apply the same injection vigilance to test files as to production code
- Review the diff of generated test code carefully, especially any new imports or unusual function calls

### 3. Training Data Leakage

If an organization's test files contain real credentials (a common historical mistake), an agent that reads those files to understand patterns processes those credentials. Subsequent model interactions may be influenced by this data.

## Discussion Questions

1. "Does your organization's secret scanning cover test files? If not, why not?"
2. "An agent reads your test suite to understand patterns, then generates new tests. If the test suite contains real credentials from 3 years ago, what happens?"
3. "Test files are low-scrutiny. What's the most dangerous thing you could hide in a test file that an agent would process?"
