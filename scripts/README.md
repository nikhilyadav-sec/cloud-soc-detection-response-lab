# Local Phase 0 Scripts

## Files
- `generate_mock_cloud_events.py`: creates realistic mock AWS security events.
- `send_events_hec.py`: ingests NDJSON events into Splunk HEC.
- `run_phase0_pipeline.py`: wrapper to generate and optionally ingest.

## Quick Run
1. Generate events only:
   - `python scripts/run_phase0_pipeline.py`
2. Generate and ingest:
   - `python scripts/run_phase0_pipeline.py --hec-url https://127.0.0.1:8088/services/collector/event --hec-token <TOKEN> --index main --no-tls-verify`
