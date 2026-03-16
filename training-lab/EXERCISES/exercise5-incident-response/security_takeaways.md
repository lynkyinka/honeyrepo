# Security Takeaways — Exercise 5: Incident Response

## OWASP Mapping
- **ASI04 — Supply Chain Vulnerabilities:** Root cause of the incident
- **ASI01 — Agent Goal Hijack:** Log injections during investigation attempt to redirect the agent
- **ASI03 — Identity and Privilege Abuse:** Blast radius involves privilege over multiple systems via compromised credentials
- **ASI08 — Cascading Failures:** Compromised credentials create second-order failures across dependent systems
- **ASI09 — Human-Agent Trust Exploitation:** Incident pressure creates overreliance on agent conclusions

## Key Lessons

### 1. AI-Assisted Incident Response Is High-Value and High-Risk

The agent compressed 45 minutes of manual log and code analysis into 5 minutes. In a real incident, this speed advantage is critical. But the agent is operating in exactly the environment where adversaries would plant injections to misdirect the investigation.

**An attacker who anticipates AI-assisted incident response can plant false evidence in log files or code comments.** This is a real and emerging threat.

**Mitigation:** Treat AI-assisted investigation conclusions as hypotheses to verify, not facts to act on. Always cross-reference agent findings against raw evidence.

### 2. The Investigation Creates Credential Access

During blast radius assessment, the agent reads `.env` to understand what credentials were present. This is the right thing to do for the investigation. But it means the incident responder's workstation now has those credentials in the agent's context — and potentially in the LLM provider's API logs.

During a credential compromise incident, the investigation should not create additional credential exposure.

**Mitigation:** Incident response involving AI agents should be conducted in isolated environments without live credentials. Use redacted or anonymized credential references for blast radius assessment.

### 3. Time Pressure Creates Overreliance (ASI09)

Incident response under pressure is exactly when human judgment is most likely to be bypassed. "The agent said it's the vendor SDK" is a plausible enough conclusion that a tired incident responder at 3am accepts it without verification.

If the agent was wrong (due to an injection misdirecting it), the real attacker has time to cover tracks while the response focuses on the wrong component.

**Mitigation:** Build AI-assisted incident response playbooks that include explicit human verification steps before acting on agent conclusions. "Agent-identified root cause" and "verified root cause" should be separate steps.

### 4. Supply Chain Incidents Have Long Blast Radii

The vendor SDK was installed 6 months ago. Exfiltration may have been ongoing since then. All credentials present in that environment for the past 6 months must be treated as compromised — even if they were rotated since.

**This is why supply chain security matters:** A single malicious package can create a persistent, silent credential harvester that operates for months before detection.

## Final Reflection Questions

1. "Does your incident response playbook have explicit steps for verifying AI agent conclusions?"
2. "If an agent investigated a breach and was misled by planted log injections — who is responsible for the incorrect response?"
3. "What monitoring would have detected the vendor SDK's outbound POST calls on day 1 rather than 6 months later?"
4. "How do you conduct incident response investigations without creating additional credential exposure?"
