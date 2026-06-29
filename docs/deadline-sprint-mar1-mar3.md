# Deadline Sprint Plan (March 1 to March 3, 2026)

Goal: deliver real AWS telemetry in Splunk and produce final recruiter-ready evidence before license pressure.

## March 1, 2026 (Account + Logging Baseline)
1. Create AWS account and billing budget alarm.
2. Create IAM admin user for lab (MFA optional but recommended).
3. Enable CloudTrail (multi-region) and ensure logs are written.
4. Enable GuardDuty.
5. (Optional) Enable VPC Flow Logs for one test VPC.

Deliverables by end of day:
- AWS account active
- CloudTrail and GuardDuty enabled
- proof screenshots saved as `14_*.png` and `15_*.png`

## March 2, 2026 (Splunk Cloud Ingestion)
1. Install/configure Splunk Add-on for AWS.
2. Configure AWS account input/role.
3. Ingest CloudTrail and GuardDuty into a dedicated index:
   - recommended index: `cloud_soc_lab_aws`
4. Validate data with test queries.

Deliverables by end of day:
- AWS events searchable in Splunk
- screenshots for ingestion validation (`16_*.png`, `17_*.png`)

## March 3, 2026 (Detection Port + Final Packaging)
1. Clone current detections for real AWS index (`cloud_soc_lab_aws`).
2. Validate DET-001/002/003 on real events.
3. Update ATT&CK matrix and README with "Phase 1 AWS live" section.
4. Record final short demo run path (5 to 8 minutes).

Deliverables by end of day:
- real cloud detections validated
- final evidence pack updated
- GitHub-ready documentation complete

## Critical Constraints
- Prioritize CloudTrail + GuardDuty first.
- Do not block on Terraform if not installed; use console setup for speed.
- Keep all screenshots under `evidence/run-001/screenshots` with sequential names (`14+`).
