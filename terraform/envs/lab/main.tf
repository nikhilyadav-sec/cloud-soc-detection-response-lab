terraform {
  required_version = ">= 1.5.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

module "aws_logging_baseline" {
  source = "../../modules/aws-logging-baseline"

  project_name                   = var.project_name
  environment                    = var.environment
  tags                           = var.tags
  cloudwatch_retention_days      = var.cloudwatch_retention_days
  cloudtrail_bucket_force_destroy = var.cloudtrail_bucket_force_destroy
  create_vpc_flow_logs           = var.create_vpc_flow_logs
  vpc_id                         = var.vpc_id
  flow_logs_bucket_force_destroy = var.flow_logs_bucket_force_destroy
  enable_guardduty               = var.enable_guardduty
}
