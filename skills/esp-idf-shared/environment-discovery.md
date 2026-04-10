# ESP-IDF Environment Discovery

## Discovery Order

1. Use a user-provided ESP-IDF source tree path (`IDF_PATH`) when the user explicitly provides one.
2. Use `IDF_PATH` if it is already set and valid.
3. Search official `IDF_PATH` candidates for the current OS.
4. Validate each candidate by checking its export script, `tools/idf.py`, and `idf.py --version`.
5. If no valid installation is found, stop and ask the user for the path.

## Official IDF_PATH Discovery Candidates

`EIM` refers to Espressif's ESP-IDF Manager layout. `v*` means the versioned installation directory name, such as `v5.4.1`.

- EIM:
  - macOS and Linux: `~/.espressif/v*/esp-idf`
  - Windows: `%USERPROFILE%\.espressif\v*\esp-idf`; some EIM setups use `C:\esp` as the installation root, so validate the actual ESP-IDF source tree under `C:\esp` before using it as `IDF_PATH`
- Legacy:
  - macOS and Linux: `~/esp/esp-idf`
  - Windows: `%USERPROFILE%\esp\esp-idf`

## Official IDF_TOOLS_PATH Defaults

- macOS and Linux: `~/.espressif`
- Windows: `%USERPROFILE%\.espressif`

`IDF_TOOLS_PATH` may be overridden by the environment variable of the same name. That override does not change the official `IDF_PATH` candidates documented here. Do not treat the tools directory or the `IDF_TOOLS_PATH` value as an `IDF_PATH` candidate.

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
