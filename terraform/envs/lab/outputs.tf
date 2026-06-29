output "cloudtrail_name" {
  value       = module.aws_logging_baseline.cloudtrail_name
  description = "CloudTrail trail name."
}

output "cloudtrail_bucket_name" {
  value       = module.aws_logging_baseline.cloudtrail_bucket_name
  description = "CloudTrail bucket name."
}

output "cloudtrail_log_group_name" {
  value       = module.aws_logging_baseline.cloudtrail_log_group_name
  description = "CloudTrail log group name."
}

output "vpc_flow_logs_bucket_name" {
  value       = module.aws_logging_baseline.vpc_flow_logs_bucket_name
  description = "VPC Flow Logs bucket name, if created."
}

output "guardduty_detector_id" {
  value       = module.aws_logging_baseline.guardduty_detector_id
  description = "GuardDuty detector ID, if enabled."
}
