# Splunk Saved Alerts Setup (Cloud_SOC_Lab)

Use this guide to create the first three scheduled alerts in Splunk.

## Option A: Create from Splunk UI (recommended)
1. Open Splunk app: `Cloud_SOC_Lab`.
2. Open Search and run one detection query.
3. Click `Save As` -> `Alert`.
4. Set:
   - Title: detection name (for example `DET-001 - Suspicious AssumeRole Activity`)
   - Alert type: `Scheduled`
   - Schedule: per the detection requirement
   - Trigger condition: `Number of Results > 0`
   - Time range: per detection requirement
5. Save alert.
6. Repeat for DET-002 and DET-003.

## Option B: File-based app content
1. Copy `splunk/searches/savedsearches.conf` into your Splunk app local path:
   - `$SPLUNK_HOME/etc/apps/Cloud_SOC_Lab/local/savedsearches.conf`
2. Restart Splunk.
3. Open `Cloud_SOC_Lab` -> `Settings` -> `Searches, reports, and alerts`.
4. Confirm all three DET alerts are enabled.

## Detection Queries And Schedules
- DET-001: every 15 minutes, lookback 15 minutes
- DET-002: every 15 minutes, lookback 60 minutes
- DET-003: every 5 minutes, lookback 15 minutes

## Validation
1. Re-run ingestion:
   - `python scripts/run_phase0_pipeline.py --hec-url https://127.0.0.1:8088/services/collector/event --hec-token <TOKEN> --index cloud_soc_lab --no-tls-verify`
2. Check triggered alerts in `Activity` -> `Triggered Alerts`.

## Optional: Dashboard Import
1. Copy:
   - `splunk/dashboards/cloud_soc_overview.xml`
2. To:
   - `$SPLUNK_HOME/etc/apps/Cloud_SOC_Lab/local/data/ui/views/cloud_soc_overview.xml`
3. Restart Splunk (or refresh app context).
4. Open `Cloud_SOC_Lab` -> `Dashboards` -> `Cloud SOC Overview`.
