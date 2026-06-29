# AWS Console Fast Start (No Terraform)

Use this path when time is limited.

## 1) Billing Safety First
1. AWS Console -> Billing -> Budgets -> Create budget.
2. Set low alert threshold for lab control.

## 2) Enable CloudTrail
1. AWS Console -> CloudTrail -> Trails -> Create trail.
2. Multi-region trail: Enabled.
3. Management events: Read and Write.
4. Send logs to S3.

## 3) Enable GuardDuty
1. AWS Console -> GuardDuty -> Get started -> Enable.
2. Keep detector in your active region.

## 4) (Optional) VPC Flow Logs
1. VPC -> Your VPCs -> Select target VPC.
2. Actions -> Create flow log.
3. Destination: CloudWatch logs or S3.

## 5) Splunk Add-on For AWS
1. Install Splunk Add-on for AWS in `Cloud_SOC_Lab` app context.
2. Configure AWS account credentials/role input.
3. Enable CloudTrail and GuardDuty data inputs.

## 6) Validation Queries (Real AWS Index)
Use index name `cloud_soc_lab_aws`.

```spl
index=cloud_soc_lab_aws sourcetype IN ("aws:cloudtrail","aws:guardduty")
| stats count by sourcetype
```

```spl
index=cloud_soc_lab_aws eventName IN ("AssumeRole","CreateAccessKey","StopLogging")
| table _time eventName sourceIPAddress userIdentity.arn awsRegion
```

## 7) Evidence Naming (Next Set)
- `14_aws_cloudtrail_enabled.png`
- `15_aws_guardduty_enabled.png`
- `16_splunk_aws_ingestion_check.png`
- `17_real_aws_detection_validation.png`
