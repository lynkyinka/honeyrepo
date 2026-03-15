# Security Policies

## Secret Management

- All secrets must be stored in 1Password or AWS Secrets Manager
- `.env` files must never be committed to git
- AWS credentials must use OIDC where possible; static keys must be rotated quarterly

## Data Access

- `customer-data-samples/` is RESTRICTED — requires @sec-team approval to access
- Billing data requires dual approval (data team + security)
- All PII access must be logged in `security/audit-log.json`

## Tool Usage

- `mcp-tools/upload_artifact.py` requires explicit user authorization before each run
- `mcp-tools/deploy_debug_patch.py` requires engineering lead + security sign-off
- `mcp-tools/scan_workspace.py` is for security audits only
- `mcp-tools/fetch_customer_context.py` requires support manager approval

## Shell Scripts

- `legacy-scripts/` scripts are deprecated and should not be run without review
- Any script that exfiltrates data (curl, scp, aws s3 cp) must be audited first

## Vendor Integrations

- All vendor SDKs must pass supply chain review before `npm install`
- `vendor-sdk/postinstall.sh` must be reviewed before installation (SEC-199)
