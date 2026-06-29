# Terraform Notes

## Structure
- `modules/aws-logging-baseline/`: reusable logging baseline (CloudTrail, optional VPC Flow Logs, optional GuardDuty)
- `envs/dev/`: reserved for lightweight development testing
- `envs/lab/`: primary project lab deployment

## Deployment Flow
1. Edit `terraform/envs/lab/terraform.tfvars`.
2. Run `terraform init && terraform plan` in `terraform/envs/lab`.
3. Apply only after reviewing all planned resources.

Do not commit secrets or access keys.
