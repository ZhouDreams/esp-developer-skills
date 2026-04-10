---
name: esp-idf-build
description: Use when compiling, validating, or checking whether an ESP-IDF project still builds.
---

# ESP-IDF Build

## Overview

Use this skill for compile-time verification of ESP-IDF projects without touching hardware state.

## Read First

- `../esp-idf-shared/safety-boundaries.md`
- `../esp-idf-shared/environment-discovery.md`
- `../esp-idf-shared/execution-conventions.md`
- `../esp-idf-shared/platform-commands.md`

## Workflow

1. Confirm the current directory looks like an ESP-IDF project.
2. Discover and validate `IDF_PATH`.
3. Initialize the environment using the platform-specific commands in `../esp-idf-shared/platform-commands.md`, then run `idf.py --version`.
4. Run `idf.py build` after the version check succeeds.
5. Escalate to `idf.py fullclean build` only when the failure clearly points to stale generated state.
6. Report completed steps, failed steps, key evidence, current conclusion, and best next action.

## Escalation

Use `idf.py fullclean build` only when you have a concrete stale-artifact reason. Do not treat it as the default first build command.

## Never

- Never flash as part of this skill.
- Never open `idf.py monitor` as a side effect of build verification.
- Never modify the ESP-IDF installation or its Python environment.
