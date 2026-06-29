# Run 001 Timeline

## Scenario
Phase 0 local-first validation using mock cloud telemetry and controlled Kali activity.

## Timeline
- Start time: 2026-02-28 20:18:58 (local) - refreshed evidence capture run
- Mock event generation complete: 2026-02-28 20:18:58 (local)
- Splunk ingestion complete: 2026-02-28 20:18:58 (local)
- Data source validation captured: 2026-02-28 20:20:49 (local)
- Detection query evidence window (DET-001/002/003 and VPC): 2026-02-28 00:05:34 to 2026-02-28 00:06:35 (local)
- Kali recon/auth validation target: 192.168.47.128 (Windows 10 VM)
- Kali recon evidence captured: 2026-02-28 20:22:37 (local)
- Kali SSH authentication success captured: 2026-02-28 20:13:12 (local)
- Triggered alerts overview captured: 2026-02-28 23:09:43 (local)
- DET-003 alert detail captured: 2026-02-28 23:14:21 (local)
- TTP-002 API abuse chain query captured: 2026-02-28 23:28:15 (local)
- TTP-002 GuardDuty correlation captured: 2026-02-28 23:28:36 (local)
- TTP-002 triggered alerts refresh captured: 2026-02-28 23:29:02 (local)
- Triage complete: 2026-02-28 23:32:00 (local)

## Evidence Checklist
- [x] Screenshot of terminal command execution: `screenshots/01_pipeline_ingestion_terminal.png`
- [x] Screenshot of Splunk data source check: `screenshots/02_data_source_check.png`
- [x] Screenshot of DET-001 query result: `screenshots/03_det001_assumerole.png`
- [x] Screenshot of DET-002 query result: `screenshots/04_det002_createaccesskey.png`
- [x] Screenshot of DET-003 query result: `screenshots/05_det003_cloudtrail_tampering.png`
- [x] Screenshot of VPC flow exfil spike query result: `screenshots/06_vpcflow_exfil_spike.png`
- [x] Screenshot of Kali recon output: `screenshots/07_kali_recon_nmap.png`
- [x] Screenshot of Kali SSH authentication test: `screenshots/08_kali_auth_test.png`
- [x] Screenshot of Triggered Alerts page: `screenshots/09_triggered_alerts_overview.png`
- [x] Screenshot of DET-003 alert detail: `screenshots/10_det003_alert_detail.png`
- [x] Screenshot of TTP-002 API abuse chain query: `screenshots/11_ttp002_api_abuse_chain_query.png`
- [x] Screenshot of TTP-002 GuardDuty correlation query: `screenshots/12_ttp002_guardduty_correlation.png`
- [x] Screenshot of TTP-002 triggered alerts refresh: `screenshots/13_ttp002_triggered_alerts_refresh.png`
- [x] Analyst notes and disposition

## Analyst Notes And Disposition
- Scope: Phase 0 local simulation with mock AWS-style telemetry ingested into `cloud_soc_lab`.
- Findings: DET-001, DET-002, and DET-003 produced expected matches; VPC flow query showed one high-byte outlier destination (`198.51.100.45`) for review.
- Findings: Kali-to-target validation completed against host `192.168.47.128`; SSH service was discovered and authentication workflow was successfully completed after user-identity correction.
- Findings: Scheduled alerts produced triggered entries (DET-002 and DET-003 observed in Splunk Triggered Alerts list) and DET-003 drill-down evidence was captured.
- Findings: TTP-002 chain correlation validated `CreateAccessKey` + `StopLogging` sequence with GuardDuty high-severity context and alert refresh evidence.
- Triage decision: `True Positive (Simulated)` for all three detections in this run; local simulation objectives met.
- Risk assessment: High for real cloud environments because observed pattern includes credential manipulation and logging disruption behavior.
- Response action (lab): Evidence captured, detections validated, and case moved to AWS onboarding phase.
- Additional artifacts: one duplicate data-source screenshot is stored under `screenshots/extra/` for traceability.
