# Core 7 150U reviewer setup

The project is designed for Windows x64, 16 GB RAM, and CPU-only inference. The Core 7 150U device has not been measured. The i7-11390H clean baseline took 6 min 41 s through the first cited answer with Git and uv preinstalled. That measurement is not a second-device result.

## Install and check

1. Obtain the approved project archive or a private copy of the working checkout; a public GitHub repository is not required for this check. Extract to any writable local folder, including one with spaces. Do not copy the existing virtual environment.
2. Install Git and uv if missing. Keep the laptop plugged in and close memory-heavy applications. From the checkout, run `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/setup.ps1`. Append `-Hybrid` only if you need the comparison arm. Setup downloads the pinned Windows CPU runtime, assets and dependencies, validates asset digests, and keeps project files in the checkout.
3. Run `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/start.ps1`. Open <http://127.0.0.1:8080>. First launch builds the index and can take longer than a restart. Ask **Which institution confers the undergraduate B.Tech degree?** Verify JNTUH and physical PDF page 6. In the navigator, check 65% attendance with condonation unknown; the result should be undetermined, with page 7 linked.
4. Record device CPU and RAM, setup start/end time, UI readiness and first cited response time. Save any error and do not substitute the i7 measurement. Check whether setup plus first usable result is under ten minutes.

## Network-disabled evidence

After setup, stop the app. Disconnect Ethernet and disable Wi-Fi/mobile tethering (do not do this from a remote session that requires them). With networking still off, start the app again using the same command. In a second PowerShell window at the checkout root, run `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/verify-offline.ps1`. Its timestamped evidence file is written under `evaluation/results/`; retain it before reconnecting. The script refuses to label a run offline if a physical adapter is up or an active default route remains. It does not alter network settings.

The current i7 demo used a browser with a rejecting external proxy and direct loopback; that blocks browser Internet access but is not an operating-system network-off test of the server processes.
