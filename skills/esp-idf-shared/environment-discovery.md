# ESP-IDF Environment Discovery

## Discovery Order

1. Use a path explicitly provided by the user.
2. Use `IDF_PATH` if it is already set and valid.
3. Search common installation roots for the current OS.
4. Validate each candidate by checking its export script, `tools/idf.py`, and `idf.py --version`.
5. If no valid installation is found, stop and ask the user for the path.

## Common Installation Roots

- macOS: `~/.espressif`, `~/esp`, `~/Espressif`
- Linux: `~/.espressif`, `~/esp`, `~/Espressif`
- Windows: `%USERPROFILE%\.espressif`, `%USERPROFILE%\Espressif`, `%LOCALAPPDATA%\Espressif`

## Project Markers

Treat the current directory as an ESP-IDF project only when it contains a meaningful combination of:

- `CMakeLists.txt`
- `sdkconfig` or `sdkconfig.defaults`
- `main/`
- `components/`
- `idf_component.yml`

## Validation Commands

macOS and Linux:

```bash
. "<IDF_PATH>/export.sh"
idf.py --version
```

Windows PowerShell:

```powershell
& "<IDF_PATH>\export.ps1"
idf.py --version
```

Windows cmd:

```bat
call "<IDF_PATH>\export.bat"
idf.py --version
```
