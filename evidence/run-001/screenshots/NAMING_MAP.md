# Screenshot Naming Map (Run 001)

Use this map for final portfolio evidence.

| Final Name | Purpose |
| --- | --- |
| `01_pipeline_ingestion_terminal.png` | Terminal proof of mock event generation + HEC ingestion run |
| `02_data_source_check.png` | Splunk data source check (`stats count by sourcetype`) |
| `03_det001_assumerole.png` | DET-001 query result (`AssumeRole`) |
| `04_det002_createaccesskey.png` | DET-002 query result (`CreateAccessKey`) |
| `05_det003_cloudtrail_tampering.png` | DET-003 query result (`StopLogging/DeleteTrail/UpdateTrail`) |
| `06_vpcflow_exfil_spike.png` | VPC flow bytes spike query result |
| `07_kali_recon_nmap.png` | Kali reconnaissance (`nmap -sV -Pn`) against Windows target |
| `08_kali_auth_test.png` | Successful Kali SSH authentication test proof |
| `09_triggered_alerts_overview.png` | Splunk Triggered Alerts page showing DET-001/002/003 |
| `10_det003_alert_detail.png` | DET-003 alert detail or triggered search result view |
| `11_ttp002_api_abuse_chain_query.png` | CloudTrail chain query (`CreateAccessKey` + `StopLogging` + `AssumeRole`) |
| `12_ttp002_guardduty_correlation.png` | GuardDuty high-severity correlation query result |
| `13_ttp002_triggered_alerts_refresh.png` | Triggered Alerts after TTP-002 pipeline refresh |

## Extra Folder
- `extra/` contains useful but duplicate or non-primary screenshots.
- Keep these for backup/troubleshooting history, but use the 01-13 set for final README/demo.
