resource "aws_lambda_function" "lambda" {
  function_name    = "EsgiAlM2${local.user_name}Tp3Exo1"
  role             = aws_iam_role.lambda.arn
  handler          = "app.handler"
  runtime          = "python3.14"
  filename         = "app.zip"
  source_code_hash = filebase64sha256("app.zip")
}