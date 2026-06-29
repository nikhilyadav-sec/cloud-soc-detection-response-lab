"""Generate mock AWS-like security events for Splunk local lab mode.

This script creates NDJSON files for:
- CloudTrail-like events
- GuardDuty-like findings
- VPC flow-like records

Use these events to validate detections before real AWS onboarding.
"""

from __future__ import annotations

import argparse
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path


def _iso(dt: datetime) -> str:
    return dt.replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _write_ndjson(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, separators=(",", ":")))
            handle.write("\n")


def build_cloudtrail_events(now: datetime) -> list[dict]:
    rows: list[dict] = []

    normal_ips = ["34.201.22.10", "54.90.44.121", "3.91.18.72"]
    suspicious_ip = "185.220.101.99"

    for i in range(24):
        event_time = now - timedelta(minutes=55 - i)
        rows.append(
            {
                "eventVersion": "1.08",
                "eventTime": _iso(event_time),
                "eventSource": "sts.amazonaws.com",
                "eventName": "AssumeRole",
                "awsRegion": "us-east-1",
                "sourceIPAddress": random.choice(normal_ips),
                "userAgent": "aws-cli/2.15",
                "userIdentity": {
                    "type": "IAMUser",
                    "arn": "arn:aws:iam::123456789012:user/dev-ops",
                },
                "requestParameters": {
                    "roleArn": "arn:aws:iam::123456789012:role/AppReadOnly"
                },
                "responseElements": {"assumedRoleUser": {"arn": "arn:aws:sts::123456789012:assumed-role/AppReadOnly/session"}},
                "recipientAccountId": "123456789012",
            }
        )

    rows.append(
        {
            "eventVersion": "1.08",
            "eventTime": _iso(now - timedelta(minutes=8)),
            "eventSource": "iam.amazonaws.com",
            "eventName": "CreateAccessKey",
            "awsRegion": "us-east-1",
            "sourceIPAddress": suspicious_ip,
            "userAgent": "aws-cli/2.15",
            "userIdentity": {
                "type": "IAMUser",
                "arn": "arn:aws:iam::123456789012:user/finance-automation",
            },
            "requestParameters": {"userName": "backup-admin"},
            "recipientAccountId": "123456789012",
        }
    )

    rows.append(
        {
            "eventVersion": "1.08",
            "eventTime": _iso(now - timedelta(minutes=4)),
            "eventSource": "cloudtrail.amazonaws.com",
            "eventName": "StopLogging",
            "awsRegion": "us-east-1",
            "sourceIPAddress": suspicious_ip,
            "userAgent": "aws-cli/2.15",
            "userIdentity": {
                "type": "IAMUser",
                "arn": "arn:aws:iam::123456789012:user/backup-admin",
            },
            "requestParameters": {"name": "cloud-soc-lab-trail"},
            "recipientAccountId": "123456789012",
        }
    )

    rows.append(
        {
            "eventVersion": "1.08",
            "eventTime": _iso(now - timedelta(minutes=2)),
            "eventSource": "s3.amazonaws.com",
            "eventName": "ListBuckets",
            "awsRegion": "us-east-1",
            "sourceIPAddress": suspicious_ip,
            "userAgent": "Boto3/1.34",
            "userIdentity": {
                "type": "IAMUser",
                "arn": "arn:aws:iam::123456789012:user/backup-admin",
            },
            "recipientAccountId": "123456789012",
        }
    )

    return sorted(rows, key=lambda item: item["eventTime"])


def build_guardduty_events(now: datetime) -> list[dict]:
    return [
        {
            "schemaVersion": "2.0",
            "accountId": "123456789012",
            "region": "us-east-1",
            "id": "12abcde34fgh5678ijkl9012mnop3456",
            "type": "UnauthorizedAccess:IAMUser/InstanceCredentialExfiltration",
            "severity": 7.5,
            "updatedAt": _iso(now - timedelta(minutes=3)),
            "resource": {
                "resourceType": "AccessKey",
                "accessKeyDetails": {
                    "principalId": "backup-admin",
                    "userName": "backup-admin",
                    "userType": "IAMUser",
                },
            },
            "service": {
                "action": {
                    "actionType": "AWS_API_CALL",
                    "awsApiCallAction": {
                        "api": "StopLogging",
                        "serviceName": "cloudtrail.amazonaws.com",
                    },
                },
                "eventFirstSeen": _iso(now - timedelta(minutes=4)),
                "eventLastSeen": _iso(now - timedelta(minutes=2)),
            },
            "title": "Potential credential misuse from unusual geo",
            "description": "Access key used from anomalous source and attempted logging disruption.",
        }
    ]


def build_vpc_flow_events(now: datetime) -> list[dict]:
    rows: list[dict] = []
    src = "10.0.1.24"
    dst = "172.67.10.55"

    for i in range(16):
        event_time = now - timedelta(minutes=35 - i)
        rows.append(
            {
                "timestamp": int(event_time.timestamp()),
                "version": 2,
                "account_id": "123456789012",
                "interface_id": "eni-0123abcd",
                "srcaddr": src,
                "dstaddr": dst,
                "srcport": 40200 + i,
                "dstport": 443,
                "protocol": 6,
                "packets": 10 + i,
                "bytes": 4500 + (i * 100),
                "action": "ACCEPT",
                "log_status": "OK",
            }
        )

    rows.append(
        {
            "timestamp": int((now - timedelta(minutes=2)).timestamp()),
            "version": 2,
            "account_id": "123456789012",
            "interface_id": "eni-0123abcd",
            "srcaddr": src,
            "dstaddr": "198.51.100.45",
            "srcport": 51777,
            "dstport": 4444,
            "protocol": 6,
            "packets": 250,
            "bytes": 990000,
            "action": "ACCEPT",
            "log_status": "OK",
        }
    )

    return rows


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate mock cloud security logs for local Splunk testing.")
    parser.add_argument(
        "--output-dir",
        default="data/mock-events",
        help="Directory where NDJSON files are written.",
    )
    parser.add_argument("--seed", type=int, default=42, help="Random seed for deterministic output.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    random.seed(args.seed)

    now = datetime.now(timezone.utc)
    out_dir = Path(args.output_dir)

    cloudtrail = build_cloudtrail_events(now)
    guardduty = build_guardduty_events(now)
    vpc_flow = build_vpc_flow_events(now)

    cloudtrail_path = out_dir / "cloudtrail.ndjson"
    guardduty_path = out_dir / "guardduty.ndjson"
    vpc_flow_path = out_dir / "vpcflow.ndjson"

    _write_ndjson(cloudtrail_path, cloudtrail)
    _write_ndjson(guardduty_path, guardduty)
    _write_ndjson(vpc_flow_path, vpc_flow)

    print(f"Wrote {len(cloudtrail)} CloudTrail-like events to {cloudtrail_path.name}")
    print(f"Wrote {len(guardduty)} GuardDuty-like events to {guardduty_path.name}")
    print(f"Wrote {len(vpc_flow)} VPC Flow-like events to {vpc_flow_path.name}")


if __name__ == "__main__":
    main()

