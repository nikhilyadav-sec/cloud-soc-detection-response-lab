variable "project_name" {
  description = "Project name used for resource naming."
  type        = string
}

variable "environment" {
  description = "Environment label (for example: dev, lab, prod)."
  type        = string
}

variable "tags" {
  description = "Additional tags to apply to resources."
  type        = map(string)
  default     = {}
}

variable "cloudwatch_retention_days" {
  description = "Retention for CloudTrail CloudWatch log group."
  type        = number
  default     = 30
}

variable "cloudtrail_bucket_force_destroy" {
  description = "Set true only for disposable labs."
  type        = bool
  default     = false
}

variable "create_vpc_flow_logs" {
  description = "Enable VPC flow logs for provided VPC."
  type        = bool
  default     = false
}

variable "vpc_id" {
  description = "VPC ID for flow logs when create_vpc_flow_logs is true."
  type        = string
  default     = ""
}

variable "flow_logs_bucket_force_destroy" {
  description = "Set true only for disposable labs."
  type        = bool
  default     = false
}

variable "enable_guardduty" {
  description = "Enable GuardDuty detector in this account/region."
  type        = bool
  default     = true
}
