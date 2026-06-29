# Phase 0 Alert Validation (Splunk Scheduled Alerts)

This step validates that detection queries can run as scheduled alerts and appear in Splunk `Triggered Alerts`.

## Objective
- Enable DET-001/002/003 as scheduled alerts.
- Trigger at least one alert for each detection.
- Capture alert evidence screenshots.

## Prerequisites
- Data already ingested into `index=cloud_soc_lab`.
- Queries verified manually (Run 001 complete).
- Splunk app: `Cloud_SOC_Lab`.

## Setup
1. Open [docs/splunk-saved-alerts-setup.md](C:\Users\NIKHIL YADAV\OneDrive\文档\cloud-soc-detection-response-lab\docs\splunk-saved-alerts-setup.md).
2. Create all three alerts in Splunk UI (recommended path).
3. Confirm alerts are `Enabled` in `Settings -> Searches, reports, and alerts`.

## Trigger Validation
1. Re-ingest mock events:
   - `python scripts/run_phase0_pipeline.py --hec-url https://127.0.0.1:8088/services/collector/event --hec-token <TOKEN> --index cloud_soc_lab --no-tls-verify`
2. Wait 5 to 15 minutes (based on schedule).
3. Open `Activity -> Triggered Alerts`.
4. Confirm DET-001, DET-002, and DET-003 appear.

## Evidence To Capture
- `09_triggered_alerts_overview.png`
  - Splunk Triggered Alerts page showing all three alert names.
- `10_det003_alert_detail.png`
  - Alert detail or search job view for DET-003 with matching event row.

Save both files in:
- `evidence/run-001/screenshots/`

## Completion Criteria
- All three alerts trigger at least once after re-ingestion.
- Both screenshots saved with required names.
- Timeline updated with alert validation time window.
