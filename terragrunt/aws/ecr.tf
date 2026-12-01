resource "aws_ecr_repository" "superset-image" {
  name                 = "superset"
  image_tag_mutability = "MUTABLE"
  image_scanning_configuration {
    scan_on_push = true
  }
  tags = local.common_tags
}

resource "aws_ecr_lifecycle_policy" "superset-image" {
  repository = aws_ecr_repository.superset-image.name
  policy     = <<-EOT
  {
    "rules": [
        {
            "rulePriority": 10,
            "description": "Keep last 10 git SHA tagged images",
            "selection": {
                "tagStatus": "tagged",
                "tagPrefixList": [
                    "sha-"
                ],
                "countType": "imageCountMoreThan",
                "countNumber": 10
            },
            "action": {
                "type": "expire"
            }
        },
        {
            "rulePriority": 20,
            "description": "Expire untagged images older than 7 days",
            "selection": {
                "tagStatus": "untagged",
                "countType": "sinceImagePushed",
                "countUnit": "days",
                "countNumber": 7
            },
            "action": {
                "type": "expire"
            }
        }
    ]
  }
  EOT
}

resource "aws_ecr_pull_through_cache_rule" "public" {
  ecr_repository_prefix = "ecr-public"
  upstream_registry_url = "public.ecr.aws"
}

resource "aws_ecr_repository" "scheduled_tasks" {
  for_each = local.scheduled_tasks

  name                 = each.key
  image_tag_mutability = "MUTABLE"
  image_scanning_configuration {
    scan_on_push = true
  }
  tags = local.core_tags
}

resource "aws_ecr_lifecycle_policy" "scheduled_tasks" {
  for_each = local.scheduled_tasks

  repository = aws_ecr_repository.scheduled_tasks[each.key].name
  policy     = aws_ecr_lifecycle_policy.superset-image.policy
}