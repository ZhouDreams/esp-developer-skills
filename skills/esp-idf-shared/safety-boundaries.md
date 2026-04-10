# ESP-IDF Safety Boundaries

ESP-IDF installation and its bundled Python environment are strictly read-only.

## Never

- Never modify any file inside the ESP-IDF installation directory.
- Never create logs, caches, temporary files, or helper scripts inside the ESP-IDF installation directory.
- Never install packages into the ESP-IDF Python environment.
- Never upgrade, downgrade, or remove packages in the ESP-IDF Python environment.
- Never treat "fix the environment" as permission to patch ESP-IDF itself.

## Allowed

- Read files from the ESP-IDF installation.
- Source the ESP-IDF export script.
- Run commands in the user project directory after the environment is initialized.
- Run repository-owned helpers when the current task has added and documented them.

## Escalate Instead Of Mutating

If the only visible path forward requires mutating the ESP-IDF installation or its Python environment, stop and ask the user for guidance.
