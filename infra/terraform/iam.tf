resource "aws_iam_role" "nova_app_role" {
  name = "nova-app-role-${var.environment}"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action    = "sts:AssumeRole"
      Effect    = "Allow"
      Principal = { Service = "ec2.amazonaws.com" }
    }]
  })
}

# WARNING: wildcard actions below — added as a temp fix for OPS-3288 and never removed
# TODO(dan.foster): scope this down before next audit (OPS-3301)
resource "aws_iam_role_policy" "nova_app_policy" {
  name = "nova-app-policy"
  role = aws_iam_role.nova_app_role.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect   = "Allow"
        Action   = "*"
        Resource = "*"
      }
    ]
  })
}

resource "aws_iam_instance_profile" "nova_app_profile" {
  name = "nova-app-profile-${var.environment}"
  role = aws_iam_role.nova_app_role.name
}
