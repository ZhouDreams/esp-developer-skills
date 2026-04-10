---
name: esp-idf-flash
description: Use when the user explicitly asks to flash, burn, upload, or program an ESP-IDF board.
---

# ESP-IDF Flash

## Overview

Use this skill to flash an ESP-IDF project only after explicit user intent and after the environment and serial port are validated.

## Read First

- `../esp-idf-shared/safety-boundaries.md`
- `../esp-idf-shared/environment-discovery.md`
- `../esp-idf-shared/execution-conventions.md`
- `../esp-idf-shared/platform-commands.md`

## Trigger Gate

Only use this skill when the user explicitly asks to flash, burn, upload, or program the board.

## Workflow

1. Confirm the user explicitly asked for flashing.
2. Confirm the current directory is an ESP-IDF project.
3. Discover and validate `IDF_PATH`.
4. Discover and validate the serial port, or validate the user-provided port.
5. Build first when needed.
6. Run `idf.py -p <PORT> flash`.
7. Report whether the failure, if any, came from build, port discovery, or flash execution.

## Command Reference

Use `../esp-idf-shared/platform-commands.md` for platform-specific environment initialization, serial port discovery, and build commands before running `idf.py -p <PORT> flash`.

## Never

- Never flash unless the user explicitly asks for it.
- Never treat a connected board as permission to flash.
- Never modify the ESP-IDF installation or its Python environment.
