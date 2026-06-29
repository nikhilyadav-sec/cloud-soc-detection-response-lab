# Cloud SOC Detection & Response Lab

Cloud-focused blue team lab that demonstrates how AWS telemetry can be collected, analyzed, and turned into detections, alerts, dashboards, and evidence in Splunk Cloud.

This project combines two validation tracks:
- `Run 001`: local-first validation using mock AWS-style telemetry, Splunk searches, detections, and Kali-driven host activity
- `Run 002`: native AWS CloudTrail ingestion into Splunk Cloud with real IAM activity detection

## What This Project Shows
- Splunk Cloud ingestion using HEC for controlled AWS-style telemetry
- Native AWS CloudTrail ingestion into Splunk Cloud through the Splunk Add-on for AWS
- Detection engineering for IAM abuse, CloudTrail tampering, and suspicious API activity
- Dashboarding and alerting for SOC-style triage
- Evidence-driven delivery with screenshots, timelines, and run-specific artifacts

## Core Stack
- `AWS`: CloudTrail, GuardDuty, IAM, S3, SQS
- `SIEM`: Splunk Cloud, Splunk Add-on for AWS, HTTP Event Collector
- `Adversary simulation`: Kali Linux, Windows 10 target VM
- `Automation`: Python
- `Infrastructure as Code`: Terraform

## Architecture
1. Mock AWS-style telemetry is generated locally and pushed to Splunk Cloud HEC into `cloud_soc_lab`.
2. Native AWS CloudTrail logs flow from AWS to S3, S3 notifications to SQS, and Splunk Add-on for AWS pulls them into `cloud_soc_labs_aws`.
3. Splunk searches, alerts, and dashboards surface suspicious activity.
4. Evidence and timelines are stored under `evidence/` for each run.

See [architecture.md](C:\Users\NIKHIL YADAV\OneDrive\文档\cloud-soc-detection-response-lab\docs\architecture.md) and [dataflow.md](C:\Users\NIKHIL YADAV\OneDrive\文档\cloud-soc-detection-response-lab\docs\dataflow.md).

## Validated Outcomes
- `Mock telemetry ingestion`: validated in Splunk Cloud with CloudTrail-like, GuardDuty-like, and VPC flow-like events
- `Native AWS ingestion`: validated for CloudTrail into `cloud_soc_labs_aws`
- `Kali validation`: recon and SSH authentication workflow completed against a Windows lab target
- `Detections`: scheduled alerts created and triggered in Splunk
- `Dashboard`: Cloud SOC overview dashboard built in Splunk Cloud

## Detections
- `DET-001`: Suspicious `AssumeRole` activity
- `DET-002`: New access key creation
- `DET-003`: CloudTrail tampering attempt
- `DET-004`: High-severity GuardDuty finding
- `DET-005`: Native AWS IAM change activity

Detection notes live under [splunk/detections](C:\Users\NIKHIL YADAV\OneDrive\文档\cloud-soc-detection-response-lab\splunk\detections).

## Evidence
- [Run 001 Timeline](C:\Users\NIKHIL YADAV\OneDrive\文档\cloud-soc-detection-response-lab\evidence\run-001\timeline.md): local-first validation using mock telemetry and Kali activity
- [Run 002 Timeline](C:\Users\NIKHIL YADAV\OneDrive\文档\cloud-soc-detection-response-lab\evidence\run-002\timeline.md): Splunk Cloud and native AWS CloudTrail validation

Primary screenshot naming maps:
- [Run 001 Naming Map](C:\Users\NIKHIL YADAV\OneDrive\文档\cloud-soc-detection-response-lab\evidence\run-001\screenshots\NAMING_MAP.md)
- [Run 002 Naming Map](C:\Users\NIKHIL YADAV\OneDrive\文档\cloud-soc-detection-response-lab\evidence\run-002\screenshots\NAMING_MAP.md)

## Project Status
- [x] Clean project scaffold built
- [x] Local-first telemetry generation and HEC ingestion validated
- [x] Kali lab activity validated against Windows target
- [x] Splunk detections and triggered alerts validated
- [x] Splunk Cloud dashboard created
- [x] AWS CloudTrail enabled and delivered to Splunk Cloud
- [x] Native AWS IAM change detection triggered
- [ ] Native GuardDuty ingestion into Splunk Cloud
- [ ] Optional Terraform-based rebuild of the full cloud logging baseline

## Repository Layout
- `docs/`: architecture, prerequisites, validation notes, setup guides
- `scripts/`: telemetry generation, HEC delivery, run helpers
- `splunk/`: detections, searches, dashboards
- `attack-simulations/`: controlled lab scenarios
- `playbooks/`: analyst response playbooks
- `evidence/`: timelines and screenshot references
- `terraform/`: optional infrastructure baseline

## Safety
Use this lab only in systems and cloud accounts you control. Keep the environment isolated, avoid reusing production credentials, and rotate any exposed lab tokens before publishing screenshots.
