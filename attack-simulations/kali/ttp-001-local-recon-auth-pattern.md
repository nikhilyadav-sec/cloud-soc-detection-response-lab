# TTP-001 Local Recon and Suspicious Auth Pattern (Controlled)

## Purpose
Create terminal activity evidence from Kali and correlate with mock cloud detections in Splunk timeline.

## Safe Scope
Run only against your own lab hosts or localhost services.

## Do You Need AWS First?
No. This Phase 0 task is local-only. You can run it now with Kali in VMware.

## Target Options (Pick One)
1. Option A (recommended): another VM you own in VMware (Ubuntu or Windows test VM).
2. Option B: your own host-only lab service (for example, local web server or SSH test box).
3. Option C: Kali localhost (`127.0.0.1`) for recon-only evidence if no second VM exists.

Do not scan public internet targets or systems you do not own.

## Steps
1. Record terminal session start time.
2. Identify target IP from your lab network.
3. Run lightweight recon:
   - `nmap -sV -Pn <TARGET_IP>`
4. If SSH is open and this is your own test account/lab host, run a controlled auth attempt:
   - `ssh testuser@<TARGET_IP>`
   - Use wrong password once, then correct password once (if allowed in your lab).
5. Capture one screenshot of nmap output and one screenshot of auth attempt output.
6. Save screenshots to `evidence/run-001/screenshots` with names:
   - `07_kali_recon_nmap.png`
   - `08_kali_auth_test.png`
7. Update `evidence/run-001/timeline.md` by adding:
   - Kali recon start/end times
   - target IP or hostname used
   - short analyst note on observed behavior

## Expected SOC Value
- Demonstrates analyst workflow: activity context + cloud telemetry correlation.
- Supports interview narrative even before AWS deployment is live.
