"""Send NDJSON events to Splunk HEC.

Input files are sent as JSON events where each NDJSON line is one event object.
"""

from __future__ import annotations

import argparse
import json
import ssl
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


def _parse_time(event: dict) -> float:
    for key in ("eventTime", "updatedAt"):
        value = event.get(key)
        if isinstance(value, str) and value.endswith("Z"):
            try:
                return datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp()
            except ValueError:
                pass

    if isinstance(event.get("timestamp"), int):
        return float(event["timestamp"])

    return datetime.now(timezone.utc).timestamp()


def _post_event(hec_url: str, token: str, payload: dict, verify_tls: bool) -> None:
    request = urllib.request.Request(
        hec_url,
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": f"Splunk {token}",
            "Content-Type": "application/json",
        },
    )

    context = None
    if not verify_tls:
        context = ssl._create_unverified_context()  # noqa: SLF001

    with urllib.request.urlopen(request, context=context, timeout=15) as response:
        body = response.read().decode("utf-8", errors="replace")
        if response.status >= 300:
            raise RuntimeError(f"HEC request failed with status {response.status}: {body}")


def send_file(
    hec_url: str,
    token: str,
    index: str,
    source: str,
    sourcetype: str,
    path: Path,
    host: str,
    verify_tls: bool,
) -> int:
    sent = 0

    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue

            event = json.loads(line)
            payload = {
                "time": _parse_time(event),
                "host": host,
                "source": source,
                "sourcetype": sourcetype,
                "index": index,
                "event": event,
            }
            _post_event(hec_url, token, payload, verify_tls=verify_tls)
            sent += 1

    return sent


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Send NDJSON events to Splunk HEC.")
    parser.add_argument("--hec-url", required=True, help="Full HEC endpoint, e.g. https://127.0.0.1:8088/services/collector/event")
    parser.add_argument("--hec-token", required=True, help="Splunk HEC token.")
    parser.add_argument("--index", default="main", help="Splunk index name.")
    parser.add_argument("--host", default="cloud-soc-local-lab", help="Host field value for ingested events.")
    parser.add_argument("--no-tls-verify", action="store_true", help="Disable TLS certificate verification.")

    parser.add_argument("--cloudtrail-file", default="data/mock-events/cloudtrail.ndjson")
    parser.add_argument("--guardduty-file", default="data/mock-events/guardduty.ndjson")
    parser.add_argument("--vpcflow-file", default="data/mock-events/vpcflow.ndjson")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    verify_tls = not args.no_tls_verify

    files = [
        (Path(args.cloudtrail_file), "mock:aws:cloudtrail", "aws:cloudtrail:json"),
        (Path(args.guardduty_file), "mock:aws:guardduty", "aws:guardduty:json"),
        (Path(args.vpcflow_file), "mock:aws:vpcflow", "aws:vpcflow:json"),
    ]

    total = 0
    for path, source, sourcetype in files:
        if not path.exists():
            print(f"Skip missing file: {path}")
            continue

        count = send_file(
            hec_url=args.hec_url,
            token=args.hec_token,
            index=args.index,
            source=source,
            sourcetype=sourcetype,
            path=path,
            host=args.host,
            verify_tls=verify_tls,
        )
        total += count
        print(f"Sent {count} events from {path.name} as {sourcetype}")

    print(f"Total events sent: {total}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
