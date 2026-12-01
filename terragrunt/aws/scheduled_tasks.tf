locals {
  scheduled_tasks = {
    superset-manage-cache-warmup-tags = var.env == "staging" ? "cron(0 12 ? * MON-FRI *)" : "cron(0 2 * * ? *)"
    superset-test-access-denied       = var.env == "staging" ? "cron(0 13 ? * MON-FRI *)" : "cron(0 3 * * ? *)"
  }
}

module "scheduled_tasks" {
  source   = "github.com/cds-snc/terraform-modules//lambda_schedule?ref=v14.0.1"
  for_each = local.scheduled_tasks

  lambda_name                = each.key
  lambda_schedule_expression = each.value
  lambda_architectures       = ["arm64"]
  lambda_memory              = 512
  lambda_timeout             = 900
  lambda_policies            = [data.aws_iam_policy_document.scheduled_tasks.json]

  create_ecr_repository = false
  lambda_ecr_arn        = aws_ecr_repository.scheduled_tasks[each.key].arn
  lambda_image_uri      = aws_ecr_repository.scheduled_tasks[each.key].repository_url

  lambda_environment_variables = {
    SUPERSET_URL                = "https://${var.domain}"
    SUPERSET_USERNAME_PARAMETER = aws_ssm_parameter.superset_service_user_username.name
    SUPERSET_PASSWORD_PARAMETER = aws_ssm_parameter.superset_service_user_password.name
  }

  billing_tag_value   = var.billing_code
  ssc_cbrid_tag_value = local.core_tags.ssc_cbrid
}

data "aws_iam_policy_document" "scheduled_tasks" {
  statement {
    effect  = "Allow"
    actions = ["ssm:GetParameter"]
    resources = [
      aws_ssm_parameter.superset_service_user_username.arn,
      aws_ssm_parameter.superset_service_user_password.arn,
    ]
  }
}

resource "aws_ssm_parameter" "superset_service_user_username" {
  name             = "superset_service_user_username"
  type             = "SecureString"
  value_wo         = var.superset_service_user_username
  value_wo_version = 1
  tags             = local.core_tags

  lifecycle {
    prevent_destroy = true
  }
}

resource "aws_ssm_parameter" "superset_service_user_password" {
  name             = "superset_service_user_password"
  type             = "SecureString"
  value_wo         = var.superset_service_user_password
  value_wo_version = 1
  tags             = local.core_tags

  lifecycle {
    prevent_destroy = true
  }
}

resource "aws_cloudwatch_metric_alarm" "scheduled_task_errors" {
  for_each = local.scheduled_tasks

  alarm_name          = "${each.key}-errors"
  alarm_description   = "Scheduled Superset task ${each.key} failed."
  comparison_operator = "GreaterThanOrEqualToThreshold"
  evaluation_periods  = 1
  metric_name         = "Errors"
  namespace           = "AWS/Lambda"
  period              = 60
  statistic           = "Sum"
  threshold           = 1
  treat_missing_data  = "notBreaching"

  alarm_actions = [aws_sns_topic.cloudwatch_alert_warning.arn]
  ok_actions    = [aws_sns_topic.cloudwatch_alert_ok.arn]

  dimensions = {
    FunctionName = module.scheduled_tasks[each.key].lambda_function_name
  }

  tags = local.core_tags
}
