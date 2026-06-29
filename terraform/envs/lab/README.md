# Lab Environment (Terraform)

## Files
- `main.tf`: calls the shared logging baseline module
- `variables.tf`: lab-level inputs
- `outputs.tf`: resulting resource names and IDs
- `terraform.tfvars.example`: starter values for local use

## Quick Start
1. Copy `terraform.tfvars.example` to `terraform.tfvars`.
2. Set AWS credentials in your shell (or profile).
3. From this folder run:
   - `terraform init`
   - `terraform plan`
   - `terraform apply`

## Notes
- Keep `create_vpc_flow_logs = false` until you choose a VPC.
- Keep `*_force_destroy = false` for safer teardown behavior.
