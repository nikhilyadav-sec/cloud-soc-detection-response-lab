# Splunk Validation Searches (Phase 0)

## 1) Data source check
```spl
index=cloud_soc_lab sourcetype IN ("aws:cloudtrail:json", "aws:guardduty:json", "aws:vpcflow:json")
| stats count by sourcetype
```

## 2) DET-001 Suspicious AssumeRole by source IP rarity
```spl
index=cloud_soc_lab sourcetype="aws:cloudtrail:json" eventName="AssumeRole"
| stats count by sourceIPAddress userIdentity.arn
| sort - count
```

## 3) DET-002 New access key creation
```spl
index=cloud_soc_lab sourcetype="aws:cloudtrail:json" eventName="CreateAccessKey"
| table _time sourceIPAddress userIdentity.arn requestParameters.userName awsRegion
```

## 4) DET-003 CloudTrail tampering attempt
```spl
index=cloud_soc_lab sourcetype="aws:cloudtrail:json" (eventName="StopLogging" OR eventName="DeleteTrail" OR eventName="UpdateTrail")
| table _time eventName sourceIPAddress userIdentity.arn awsRegion
```

## 5) GuardDuty high severity findings
```spl
index=cloud_soc_lab sourcetype="aws:guardduty:json" severity>=7
| table _time severity type title description
```

## 6) VPC flow potential exfil spike
```spl
index=cloud_soc_lab sourcetype="aws:vpcflow:json"
| stats sum(bytes) as total_bytes values(dstaddr) as destinations by srcaddr
| sort - total_bytes
```
