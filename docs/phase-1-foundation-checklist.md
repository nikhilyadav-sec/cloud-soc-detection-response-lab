# Foundation Setup Checklist (Phase 1)

## 1. Local Prerequisites
- [ ] AWS account dedicated for lab usage
- [ ] AWS CLI installed (`aws --version`) - optional for console-only path
- [ ] Splunk instance available and reachable
- [ ] If using IaC path: Terraform installed (`terraform version`)

## 2. Choose Deployment Path
- [ ] Fast path (recommended for deadline): `docs/aws-console-fast-start.md`
- [ ] IaC path (optional): `terraform/envs/lab`

## 3. Splunk Onboarding
- [ ] Install Splunk Add-on for AWS
- [ ] Configure AWS account input/role with least privilege
- [ ] Ingest CloudTrail data
- [ ] Ingest GuardDuty findings
- [ ] Ingest VPC Flow Logs (if enabled)

## 4. Validation Queries
- [ ] Confirm CloudTrail events in Splunk AWS index (`cloud_soc_lab_aws`)
- [ ] Confirm IAM and S3 events are searchable
- [ ] Confirm GuardDuty findings appear
- [ ] Save screenshots under `evidence/run-001/screenshots`

## 5. Exit Criteria
- [ ] Cloud telemetry is searchable end-to-end in Splunk
- [ ] Foundational dashboard shows fresh event ingestion
- [ ] Evidence artifacts captured for baseline completion
