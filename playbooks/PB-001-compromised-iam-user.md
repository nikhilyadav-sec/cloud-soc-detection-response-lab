# PB-001: Compromised IAM User (CloudTrail + Splunk)

## Scenario
Detection indicates suspicious IAM user behavior that may represent credential compromise:
- `CreateAccessKey`
- `AssumeRole` anomalies
- Cloud logging disruption attempt (`StopLogging`, `DeleteTrail`, `UpdateTrail`)

## Trigger Conditions
- DET-002 fires (`CreateAccessKey` detected).
- DET-003 fires (CloudTrail tampering attempt).
- Optional correlation: DET-001 activity from unusual source IP.

## Severity
- Default: `High`
- Escalate to `Critical` if logging tampering and credential creation occur in same triage window.

## Triage (0 to 15 min)
1. Validate event authenticity in Splunk:
   - Confirm index, sourcetype, timestamp, source IP, principal.
2. Build quick timeline:
   - `CreateAccessKey` -> `AssumeRole` -> `StopLogging` sequence.
3. Check if principal is approved automation account.
4. Determine disposition:
   - True Positive (compromise likely)
   - Benign but suspicious admin activity
   - False positive

## Containment (15 to 30 min)
1. Disable or rotate suspected IAM access keys.
2. Attach temporary deny policy to impacted IAM user if needed.
3. Re-enable and validate CloudTrail logging if altered.
4. Restrict risky source IPs at network/identity boundaries where applicable.

## Eradication (30 to 90 min)
1. Remove unauthorized keys, policies, or role grants.
2. Audit user activity for additional persistence attempts.
3. Validate no additional anomalous API activity remains.

## Recovery
1. Restore least-privilege IAM state.
2. Confirm CloudTrail and monitoring controls are healthy.
3. Continue heightened monitoring for at least 24 hours in production contexts.

## Post-Incident Lessons
1. Add allowlist/baseline tuning for known admin workflows.
2. Add correlation rule for key creation + logging tampering chain.
3. Improve response automation backlog:
   - auto-disable fresh high-risk keys
   - immediate high-severity notification

## Splunk Queries (Quick Access)
```spl
index=cloud_soc_lab sourcetype="aws:cloudtrail:json" eventName=CreateAccessKey
| table _time userIdentity.arn requestParameters.userName sourceIPAddress awsRegion
```

```spl
index=cloud_soc_lab sourcetype="aws:cloudtrail:json" (eventName=StopLogging OR eventName=DeleteTrail OR eventName=UpdateTrail)
| table _time eventName userIdentity.arn sourceIPAddress awsRegion
```

```spl
index=cloud_soc_lab sourcetype="aws:cloudtrail:json" eventName=AssumeRole
| stats count values(sourceIPAddress) as src_ip values(userIdentity.arn) as principal by awsRegion recipientAccountId
```

## Evidence Artifacts
- Triggered alert screenshot (`09_triggered_alerts_overview.png`)
- Alert detail screenshot (`10_det003_alert_detail.png`)
- Updated run timeline and disposition notes
