variable "aws_region" {
  description = "AWS region for lab deployment."
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Project identifier used in naming."
  type        = string
  default     = "cloud-soc"
}

variable "environment" {
  description = "Environment label."
  type        = string
  default     = "lab"
}

variable "tags" {
  description = "Tags applied to all managed resources."
  type        = map(string)
  default = {
    Owner = "Nikhil"
    Repo  = "cloud-soc-detection-response-lab"
  }
}

variable "cloudwatch_retention_days" {
  description = "Retention for CloudTrail logs in CloudWatch."
  type        = number
  default     = 30
}

variable "cloudtrail_bucket_force_destroy" {
  description = "Use true only in disposable lab accounts."
  type        = bool
  default     = false
}

variable "create_vpc_flow_logs" {
  description = "Set true to create VPC Flow Logs for vpc_id."
  type        = bool
  default     = false
}

variable "vpc_id" {
  description = "VPC ID used when create_vpc_flow_logs is true."
  type        = string
  default     = ""
}

variable "flow_logs_bucket_force_destroy" {
  description = "Use true only in disposable lab accounts."
  type        = bool
  default     = false
}

variable "enable_guardduty" {
  description = "Enable GuardDuty detector."
  type        = bool
  default     = true
}
