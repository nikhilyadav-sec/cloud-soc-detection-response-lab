"""Run local Phase 0 pipeline.

1. Generate mock cloud events.
2. Optionally send them to Splunk HEC.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Local Phase 0 pipeline runner.")
    parser.add_argument("--output-dir", default="data/mock-events")
    parser.add_argument("--hec-url", help="Splunk HEC endpoint.")
    parser.add_argument("--hec-token", help="Splunk HEC token.")
    parser.add_argument("--index", default="main")
    parser.add_argument("--no-tls-verify", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    repo_root = Path(__file__).resolve().parents[1]

    gen_cmd = [
        sys.executable,
        str(repo_root / "scripts" / "generate_mock_cloud_events.py"),
        "--output-dir",
        str(repo_root / args.output_dir),
    ]
    subprocess.run(gen_cmd, check=True)

    if not args.hec_url or not args.hec_token:
        print("Mock events generated. Skipping HEC send because --hec-url or --hec-token was not provided.")
        return 0

    send_cmd = [
        sys.executable,
        str(repo_root / "scripts" / "send_events_hec.py"),
        "--hec-url",
        args.hec_url,
        "--hec-token",
        args.hec_token,
        "--index",
        args.index,
        "--cloudtrail-file",
        str(repo_root / args.output_dir / "cloudtrail.ndjson"),
        "--guardduty-file",
        str(repo_root / args.output_dir / "guardduty.ndjson"),
        "--vpcflow-file",
        str(repo_root / args.output_dir / "vpcflow.ndjson"),
    ]

    if args.no_tls_verify:
        send_cmd.append("--no-tls-verify")

    subprocess.run(send_cmd, check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
