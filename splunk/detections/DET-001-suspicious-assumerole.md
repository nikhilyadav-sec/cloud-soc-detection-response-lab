# Detection Template

## ID
DET-001

## Title
Suspicious AssumeRole Activity

## Objective
Detect unusual role assumption behavior from unknown source IPs/users.

## Data Sources
- AWS CloudTrail

## SPL (Draft)
```spl
index=cloud_soc_lab sourcetype="aws:cloudtrail:json" eventName=AssumeRole
| stats count values(sourceIPAddress) as src_ip values(userIdentity.arn) as principal by awsRegion recipientAccountId
```

## ATT&CK Mapping
- Tactic: Privilege Escalation
- Technique: T1078 (Valid Accounts)

## Test Procedure
Run controlled role assumption from approved lab account and compare baseline vs anomaly.

## Tuning Notes
Add allowlist for known automation roles.

For AWS live mode later, replace `index=cloud_soc_lab` with your production cloud index.
