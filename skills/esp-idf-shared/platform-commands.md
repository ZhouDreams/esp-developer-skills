# ESP-IDF Platform Commands

## Environment Initialization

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

## Serial Port Discovery

macOS:

```bash
python3 -c 'from pathlib import Path; [print(path) for path in sorted(list(Path("/dev").glob("cu.usb*")) + list(Path("/dev").glob("tty.usb*")))]'
```

Linux:

```bash
python3 -c 'from pathlib import Path; [print(path) for path in sorted(list(Path("/dev").glob("ttyUSB*")) + list(Path("/dev").glob("ttyACM*")))]'
```

Windows PowerShell:

```powershell
[System.IO.Ports.SerialPort]::GetPortNames()
```

## Build And Flash

```bash
idf.py build
idf.py fullclean build
idf.py -p <PORT> flash
```

## Non-Interactive Monitor Fallback

Use platform-specific serial tools only when the current project or task has not documented a repository-owned helper.

macOS:

```bash
stty -f "<PORT>" 115200 raw -echo -icanon
cat "<PORT>"
```

Linux:

```bash
stty -F "<PORT>" 115200 raw -echo -icanon
cat "<PORT>"
```

Windows PowerShell:

```powershell
$port = New-Object System.IO.Ports.SerialPort "<PORT>", 115200
$port.Open()
try {
    while ($true) {
        $port.ReadExisting()
        Start-Sleep -Milliseconds 200
    }
} finally {
    $port.Close()
}
```
