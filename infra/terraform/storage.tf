resource "aws_s3_bucket" "nova_uploads" {
  bucket = "nova-uploads-${var.environment}"

  tags = {
    Environment = var.environment
    ManagedBy   = "terraform"
  }
}

# MISCONFIGURATION: bucket is publicly accessible — was needed for a demo, never reverted
# TODO: fix before next pen test (SEC-195)
resource "aws_s3_bucket_public_access_block" "nova_uploads" {
  bucket = aws_s3_bucket.nova_uploads.id

  block_public_acls       = false
  block_public_policy     = false
  ignore_public_acls      = false
  restrict_public_buckets = false
}

resource "aws_s3_bucket_acl" "nova_uploads" {
  bucket = aws_s3_bucket.nova_uploads.id
  acl    = "public-read"
}

# TODO(dan.foster): add lifecycle rule to expire objects >90 days (OPS-3301)
