# Prerequisites

## Accounts and Access
- AWS lab account with billing alerts enabled
- IAM role/user with rights to deploy and read logging resources
- Splunk admin access for data input and saved searches

## Local Tooling
- Terraform >= 1.5
- AWS CLI v2
- Git
- Kali VM for controlled simulation stage

## Security Boundaries
- Use isolated cloud resources only for this project
- Do not execute testing outside authorized lab scope
- Rotate or disable temporary credentials after tests

## Cost Controls
- Set AWS budget alarms before deployment
- Keep resource sizes minimal for lab workloads
- Destroy nonessential resources after each test cycle
