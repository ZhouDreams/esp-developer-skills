# ESP-IDF Execution Conventions

## Result Format

Each skill response should report:

- Completed steps
- Failed steps
- Key evidence
- Current conclusion
- Best next action

## Failure Buckets

- Discovery failure
- Initialization failure
- Execution failure
- Insufficient evidence
- Safety boundary violation

## Environment Safety

Treat the ESP-IDF installation and its bundled Python environment as read-only.

## Flash Gate

Only use flash when the user explicitly asks to flash, burn, upload, or program the board.

## Monitor Override Order

1. Project-provided script documented for agent use
2. Repository-owned helper documented for the current task
3. Platform-specific read-only fallback commands
