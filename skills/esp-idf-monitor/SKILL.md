---
name: esp-idf-monitor
description: Use when capturing ESP-IDF serial logs, checking boot output, or diagnosing runtime failures in a non-interactive environment.
---

# ESP-IDF Monitor

## Overview

Use this skill to collect serial logs from an ESP-IDF board without depending on an interactive TTY.

## Read First

- `../esp-idf-shared/safety-boundaries.md`
- `../esp-idf-shared/environment-discovery.md`
- `../esp-idf-shared/execution-conventions.md`
- `../esp-idf-shared/platform-commands.md`

## Script Selection Order

Prefer a project-provided monitor script when one is documented for agent use.

If no project script is documented, use `skills/esp-idf-monitor/serial_monitor.py`.

If script execution is not possible, fall back to the platform-specific read-only fallback commands in `../esp-idf-shared/platform-commands.md`.

## Workflow

1. Confirm the environment is initialized.
2. Discover the serial port or use the user-provided port.
3. Choose a project-provided monitor script when available; otherwise use the bundled helper.
4. If script execution is not possible, use the platform-specific read-only fallback commands.
5. Capture logs for a fixed duration.
6. Classify the output as startup, regular error, assert, abort, watchdog, or panic/backtrace.
7. Report what phase failed, which module looks involved, and what to inspect next.

## Default Commands

macOS and Linux:

```bash
. "<IDF_PATH>/export.sh"
python3 skills/esp-idf-monitor/serial_monitor.py --timeout 20
python3 skills/esp-idf-monitor/serial_monitor.py --port <PORT> --timeout 20
python3 skills/esp-idf-monitor/serial_monitor.py --timeout 10 --no-reset
```

Windows PowerShell:

```powershell
& "<IDF_PATH>\export.ps1"
python skills\esp-idf-monitor\serial_monitor.py --timeout 20
python skills\esp-idf-monitor\serial_monitor.py --port <PORT> --timeout 20
python skills\esp-idf-monitor\serial_monitor.py --timeout 10 --no-reset
```

Windows cmd:

```bat
call "<IDF_PATH>\export.bat"
python skills\esp-idf-monitor\serial_monitor.py --timeout 20
python skills\esp-idf-monitor\serial_monitor.py --port <PORT> --timeout 20
python skills\esp-idf-monitor\serial_monitor.py --timeout 10 --no-reset
```

## Never

- `idf.py monitor` is not the default non-interactive path.
- Never treat captured logs as proof that the feature is fully verified.
- Never modify the ESP-IDF installation or its Python environment.
