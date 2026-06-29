# TTP-002 Cloud API Abuse Chain And Alert Correlation (Controlled)

## Why This Is Different From TTP-001
- TTP-001: host-level activity from Kali to Windows target (recon + SSH access proof).
- TTP-002: cloud telemetry abuse chain analysis in Splunk (credential manipulation + logging tampering + GuardDuty correlation).

## Purpose
Complete the second simulation by validating analyst workflow for a cloud attack chain using ingested telemetry and scheduled alerts.

## Scope
- Local lab only.
- Uses existing mock cloud events in `cloud_soc_lab` index.
- No additional target probing required.

## Attack Chain Simulated
1. `CreateAccessKey` (persistence/credential abuse)
2. `StopLogging` (defense evasion)
3. GuardDuty high-severity finding tied to suspicious API behavior

## Steps
1. Re-run ingestion pipeline to refresh events and alert triggers:
   - `python scripts/run_phase0_pipeline.py --hec-url https://127.0.0.1:8088/services/collector/event --hec-token <TOKEN> --index cloud_soc_lab --no-tls-verify`
2. In Splunk, run chain query:
   ```spl
   index=cloud_soc_lab sourcetype="aws:cloudtrail:json" (eventName="CreateAccessKey" OR eventName="StopLogging" OR eventName="AssumeRole")
   | table _time eventName sourceIPAddress userIdentity.arn requestParameters.userName awsRegion
   | sort _time
   ```
3. Run GuardDuty correlation query:
   ```spl
   index=cloud_soc_lab sourcetype="aws:guardduty:json" severity>=7
   | table _time severity type title description
   ```
4. Open `Activity -> Triggered Alerts` and verify DET-002 and DET-003 are present after refresh.
5. Record short triage decision in timeline (chain confirmed, simulated true positive).

## Evidence Files
- `11_ttp002_api_abuse_chain_query.png`
- `12_ttp002_guardduty_correlation.png`
- `13_ttp002_triggered_alerts_refresh.png`

Save under:
- `evidence/run-001/screenshots/`

## Completion Criteria
- Chain query screenshot captured.
- GuardDuty correlation screenshot captured.
- Triggered Alerts refresh screenshot captured.
- Timeline updated with TTP-002 disposition.
