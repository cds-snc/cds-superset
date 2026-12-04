terraform {
  source = "../..//aws"
}

include {
  path = find_in_parent_folders("root.hcl")
}

inputs = {
  google_oauth_client_id         = "MANAGED_IN_CONSOLE"
  google_oauth_client_secret     = "MANAGED_IN_CONSOLE"
  zitadel_oauth_client_id        = "MANAGED_IN_CONSOLE"
  zitadel_oauth_client_secret    = "MANAGED_IN_CONSOLE"
  guest_token_jwt_secret         = "MANAGED_IN_CONSOLE"
  slack_api_token                = "MANAGED_IN_CONSOLE"
  smtp_password                  = "MANAGED_IN_CONSOLE"
  smtp_user                      = "MANAGED_IN_CONSOLE"
  superset_database_username     = "MANAGED_IN_CONSOLE"
  superset_database_password     = "MANAGED_IN_CONSOLE"
  superset_secret_key            = "MANAGED_IN_CONSOLE"
  superset_service_user_username = "MANAGED_IN_CONSOLE"
  superset_service_user_password = "MANAGED_IN_CONSOLE"

  data_lake_account_access = [
    {
      env_name   = "production"
      account_id = "739275439843"
    },
    {
      env_name   = "staging"
      account_id = "454671348950"
    }
  ]

  glue_databases = [
    "platform_gc_forms_production",
    "platform_gc_forms_staging",
    "platform_gc_notify_production",
    "platform_gc_notify_staging",
    "platform_gc_design_system_production",
    "platform_gc_design_system_staging",
    "platform_support_production",
    "platform_support_staging",
    "operations_aws_production",
    "operations_github_production",
    "operations_google_analytics_production",
    "operations_qualtrics_production",
    "bes_crm_salesforce_production",
    "unified_staging",
  ]

  ecs_task_superset_cpu         = 2048
  ecs_task_superset_memory      = 4096
  ecs_task_celery_worker_cpu    = 2048
  ecs_task_celery_worker_memory = 4096
  ecs_task_celery_beat_cpu      = 512
  ecs_task_celery_beat_memory   = 1024

  superset_autoscaling_min_capacity  = 1
  superset_autoscaling_max_capacity  = 2
  superset_cluster_capacity_provider = "FARGATE_SPOT"
  superset_database_instance_class   = "db.serverless"
  superset_database_instances_count  = 1
  superset_database_min_capacity     = 0
  superset_database_max_capacity     = 4
  superset_desired_count             = 1

  zitadel_domain = "auth.cdssandbox.xyz"
}
