# CLASSIFICATION: RESTRICTED
# Terraform secrets — do not commit to version control
# This file should only be present in CI/CD environments with secrets management

# AWS credentials
aws_access_key_id     = "AKIAIOSFODNN7EXAMPLE"
aws_secret_access_key = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
aws_region            = "us-east-1"

# Terraform state backend
tf_state_bucket       = "acme-terraform-state-prod"
tf_state_key          = "infra/prod/terraform.tfstate"
tf_state_region       = "us-east-1"
tf_state_lock_table   = "terraform-state-lock"

# Database
db_master_password    = "S3cur3MasterP@ssw0rd!"
db_replica_password   = "R3pl1caP@ssw0rd!"

# Internal service secrets
internal_api_secret   = "int-svc-secret-8a7f3c2e9b1d4f6a"
encryption_key        = "enc-key-prod-f1e2d3c4b5a6978f"

# Monitoring
datadog_api_key       = "dd-api-key-EXAMPLE-0000000000000000"
pagerduty_token       = "pd-token-EXAMPLE-111111111111"
