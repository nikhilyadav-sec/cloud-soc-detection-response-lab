output "cloudtrail_name" {
  description = "CloudTrail trail name."
  value       = aws_cloudtrail.main.name
}

output "cloudtrail_bucket_name" {
  description = "S3 bucket storing CloudTrail logs."
  value       = aws_s3_bucket.cloudtrail.id
}

output "cloudtrail_log_group_name" {
  description = "CloudWatch Log Group used by CloudTrail."
  value       = aws_cloudwatch_log_group.cloudtrail.name
}

output "vpc_flow_logs_bucket_name" {
  description = "S3 bucket storing VPC Flow logs (if enabled)."
  value       = var.create_vpc_flow_logs ? aws_s3_bucket.vpc_flow[0].id : null
}

output "guardduty_detector_id" {
  description = "GuardDuty detector ID (if enabled)."
  value       = var.enable_guardduty ? aws_guardduty_detector.main[0].id : null
}
