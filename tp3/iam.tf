resource "aws_iam_role" "lambda" {
  name = "EsgiAlM2Lambda${local.user_name}Tp3Exo1"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect    = "Allow"
      Principal = { Service = "lambda.amazonaws.com" }
      Action    = "sts:AssumeRole"
    }]
  })

  tags = {
    school    = "esgi"
    promotion = "al-m2"
    user      = local.user_name
  }
}