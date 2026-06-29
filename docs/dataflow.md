# Data Flow

## Mock Telemetry Flow
1. Local Python scripts generate CloudTrail-like, GuardDuty-like, and VPC flow-like events.
2. The HEC pipeline sends those events into Splunk Cloud.
3. Splunk indexes the events into `cloud_soc_lab`.
4. Searches, alerts, and dashboards validate detection logic.

## Native AWS Flow
1. Real AWS management actions are recorded by CloudTrail.
2. CloudTrail writes logs to S3.
3. S3 event notifications push object events to SQS.
4. Splunk Add-on for AWS reads the SQS queue and fetches CloudTrail objects.
5. Splunk indexes native AWS logs into `cloud_soc_labs_aws`.
6. Native CloudTrail detections trigger on real AWS activity.

## Investigation Flow
1. Detection fires in Splunk.
2. Analyst reviews event names, source IP, ARN, region, and account context.
3. Analyst correlates with dashboard panels and prior evidence.
4. Analyst follows the playbook to classify and contain the event.

## Evidence Flow
1. Query result or alert is captured.
2. Screenshot is named using the run naming map.
3. Timeline is updated with outcome and disposition.
