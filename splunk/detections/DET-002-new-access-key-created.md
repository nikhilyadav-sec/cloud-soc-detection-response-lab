# Detection Template

## ID
DET-002

## Title
New Access Key Created

## Objective
Detect new IAM access key creation events and high-risk follow-on use.

## Data Sources
- AWS CloudTrail

## SPL (Draft)
```spl
index=cloud_soc_lab sourcetype="aws:cloudtrail:json" eventName=CreateAccessKey
| table _time userIdentity.arn requestParameters.userName sourceIPAddress awsRegion
```

## ATT&CK Mapping
- Tactic: Persistence
- Technique: T1098 (Account Manipulation)

## Test Procedure
Create a temporary lab user access key and validate alert generation.

## Tuning Notes
Exclude approved break-glass administrative process windows.

For AWS live mode later, replace `index=cloud_soc_lab` with your production cloud index.
