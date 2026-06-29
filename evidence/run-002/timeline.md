# Run 002 Timeline

## Scenario
Splunk Cloud validation with native AWS CloudTrail ingestion and real IAM activity proof.

## Timeline
- Native Splunk Cloud HEC validation completed for mock AWS-style telemetry
- Splunk Cloud saved alerts and dashboard validated
- AWS GuardDuty enabled in the lab account
- Splunk Add-on for AWS installed and configured in Splunk Cloud
- Native CloudTrail input connected to AWS through SQS-backed ingestion
- Native AWS CloudTrail event counts validated in `cloud_soc_labs_aws`
- Real IAM activity (`CreateUser` and `DeleteUser`) observed in Splunk Cloud
- Native alert `DET-005 - Native AWS IAM Change Activity` triggered successfully

## Evidence Checklist
- [x] `13_aws_guardduty_enabled.png`
- [x] `14_splunk_cloud_aws_addon_cloudtrail_input_active.png`
- [x] `15_splunk_cloud_hec_ingestion_counts.png`
- [x] `16_splunk_cloud_cloudtrail_events.png`
- [x] `17_splunk_cloud_guardduty_events.png`
- [x] `18_splunk_cloud_triggered_alerts.png`
- [x] `19_splunk_cloud_dashboard_overview.png`
- [x] `20_splunk_cloud_native_cloudtrail_create_delete_user.png`
- [x] `21_splunk_cloud_native_cloudtrail_eventname_counts.png`
- [x] `22_splunk_cloud_native_aws_alert_triggered.png`

## Analyst Notes And Disposition
- Scope: Splunk Cloud validation covering both mock AWS-style telemetry and native AWS CloudTrail ingestion.
- Findings: `cloud_soc_lab` successfully received HEC-ingested CloudTrail-like, GuardDuty-like, and VPC flow-like telemetry.
- Findings: `cloud_soc_labs_aws` successfully received native AWS CloudTrail activity through the Splunk Add-on for AWS.
- Findings: Real IAM management events including `CreateUser` and `DeleteUser` were searchable in Splunk Cloud.
- Findings: Native alert `DET-005` triggered on AWS IAM change activity as expected.
- Triage decision: `True Positive (Lab Activity)` for native AWS IAM change detection.
- Response action (lab): evidence captured, native ingestion validated, and project moved to recruiter-ready packaging.
