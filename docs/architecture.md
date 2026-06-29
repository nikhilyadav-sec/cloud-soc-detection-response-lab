# Architecture

## Components
1. `AWS account`
   CloudTrail, GuardDuty, IAM, S3, and SQS provide the cloud telemetry path.
2. `Splunk Cloud`
   Stores, searches, alerts on, and visualizes telemetry.
3. `Splunk Add-on for AWS`
   Pulls native CloudTrail data from AWS into Splunk Cloud.
4. `HEC ingestion path`
   Accepts mock AWS-style telemetry for local-first detection validation.
5. `Kali + Windows target`
   Supports controlled recon and authentication testing.

## Two Telemetry Paths

### Path A: Local-first validation
`generate_mock_cloud_events.py` -> `run_phase0_pipeline.py` -> Splunk Cloud HEC -> `index=cloud_soc_lab`

Used for:
- rapid validation of searches
- GuardDuty-like and VPC flow-like scenarios
- early detection engineering before native AWS ingestion was ready

### Path B: Native AWS CloudTrail validation
AWS CloudTrail -> S3 bucket -> S3 event notification -> SQS queue -> Splunk Add-on for AWS -> `index=cloud_soc_labs_aws`

Used for:
- real AWS management event collection
- IAM change validation such as `CreateUser` and `DeleteUser`
- native AWS alert proof in Splunk Cloud

## Detection Layer
- `DET-001`: suspicious `AssumeRole`
- `DET-002`: new access key creation
- `DET-003`: CloudTrail tampering
- `DET-004`: high-severity GuardDuty finding
- `DET-005`: native AWS IAM change activity

## Analyst Outputs
- Triggered alerts in Splunk
- Cloud SOC overview dashboard
- Investigation timelines
- Response playbook for IAM compromise

## Evidence
- `evidence/run-001/`: mock telemetry and Kali validation
- `evidence/run-002/`: Splunk Cloud and native AWS CloudTrail validation
