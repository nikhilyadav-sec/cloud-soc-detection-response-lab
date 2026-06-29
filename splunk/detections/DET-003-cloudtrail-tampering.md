# Detection Template

## ID
DET-003

## Title
CloudTrail Logging Tampering Attempt

## Objective
Detect attempts to stop or alter cloud audit logging.

## Data Sources
- AWS CloudTrail

## SPL (Draft)
```spl
index=cloud_soc_lab sourcetype="aws:cloudtrail:json" (eventName=StopLogging OR eventName=DeleteTrail OR eventName=UpdateTrail)
| table _time eventName userIdentity.arn sourceIPAddress awsRegion
```

## ATT&CK Mapping
- Tactic: Defense Evasion
- Technique: T1562 (Impair Defenses)

## Test Procedure
In a controlled test account, attempt to change trail configuration and verify detection.

## Tuning Notes
Alert on all stop/delete actions at high severity.

For AWS live mode later, replace `index=cloud_soc_lab` with your production cloud index.
