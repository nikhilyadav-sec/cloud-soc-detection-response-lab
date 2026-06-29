# Phase 0: Local-First Mode (No AWS Yet)

This phase lets you prove SOC skills immediately using Splunk + Kali while keeping the project cloud-ready.

## Objective
Validate detection engineering and incident workflow using mock cloud telemetry.

## Workflow
1. Generate mock AWS-like events (CloudTrail, GuardDuty, VPC flow style)
2. Send events into Splunk via HEC
3. Run detection SPL queries
4. Capture evidence and analyst timeline

## Commands
Run from repository root.

1. Generate sample events:
`python scripts/run_phase0_pipeline.py`

2. Send to Splunk:
`python scripts/run_phase0_pipeline.py --hec-url https://127.0.0.1:8088/services/collector/event --hec-token <TOKEN> --index cloud_soc_lab --no-tls-verify`

## Expected sourcetypes
- `aws:cloudtrail:json`
- `aws:guardduty:json`
- `aws:vpcflow:json`

## Exit Criteria
- Splunk shows all three sourcetypes with recent events
- Detections DET-001/002/003 return events
- Evidence captured in `evidence/run-001/`
