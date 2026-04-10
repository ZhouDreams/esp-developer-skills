#!/usr/bin/env python3
"""Non-interactive ESP-IDF serial monitor for agent workflows."""

from __future__ import annotations

import argparse
import sys
import time

try:
    import serial
    from serial.tools import list_ports

    SERIAL_AVAILABLE = True
except ImportError:
    serial = None
    list_ports = None
    SERIAL_AVAILABLE = False


class AutoDetectError(RuntimeError):
    """Raised when no usable serial port can be detected."""


def ensure_serial_available() -> None:
    if not SERIAL_AVAILABLE or serial is None or list_ports is None:
        raise RuntimeError(
            "pyserial not found. Source the ESP-IDF export script before running this tool."
        )


def port_sort_key(port: str) -> tuple[int, str]:
    if sys.platform == "darwin":
        if port.startswith("/dev/cu."):
            return (0, port)
        if port.startswith("/dev/tty."):
            return (1, port)
    if sys.platform.startswith("linux"):
        if port.startswith("/dev/ttyUSB"):
            return (0, port)
        if port.startswith("/dev/ttyACM"):
            return (1, port)
    return (2, port)


def is_likely_serial_port(port: str) -> bool:
    if sys.platform == "darwin":
        return port.startswith(("/dev/cu.", "/dev/tty.")) and any(
            marker in port.lower() for marker in ("usb", "uart", "serial")
        )
    if sys.platform.startswith("linux"):
        return port.startswith(("/dev/ttyUSB", "/dev/ttyACM"))
    return True


def is_serial_error(exc: BaseException) -> bool:
    return serial is not None and isinstance(exc, serial.SerialException)


def classify_open_error(message: str) -> str | None:
    lowered = message.lower()
    if any(marker in lowered for marker in ("busy", "in use", "resource busy", "access is denied")):
        return "port busy or already in use"
    if any(marker in lowered for marker in ("permission denied", "operation not permitted", "access denied")):
        return "permission denied"
    if any(marker in lowered for marker in ("no such file", "not found", "disconnected", "removed", "device is gone")):
        return "device disconnected or not found"
    return None


def list_candidate_ports() -> list[str]:
    ensure_serial_available()
    assert list_ports is not None
    ports = sorted((item.device for item in list_ports.comports() if item.device), key=port_sort_key)
    return [port for port in ports if is_likely_serial_port(port)]


def auto_detect_port() -> str:
    ports = list_candidate_ports()
    if not ports:
        raise AutoDetectError("No serial ports found. Provide --port explicitly.")
    return ports[0]


def hardware_reset(ser) -> None:
    ser.dtr = False
    ser.rts = False
    time.sleep(0.05)
    ser.rts = True
    time.sleep(0.1)
    ser.rts = False
    time.sleep(0.05)


def open_serial(port: str, baud: int):
    ensure_serial_available()
    assert serial is not None
    try:
        return serial.Serial(port=port, baudrate=baud, timeout=1)
    except Exception as exc:
        if not is_serial_error(exc):
            raise
        detail = classify_open_error(str(exc))
        if detail is not None:
            raise RuntimeError(f"Cannot open {port} ({detail}): {exc}") from exc
        raise RuntimeError(f"Cannot open {port}: {exc}") from exc


def print_ports() -> int:
    ports = list_candidate_ports()
    if not ports:
        print("No serial ports found.")
        return 1
    for port in ports:
        print(port)
    return 0


def stream_output(ser, timeout: float) -> bool:
    print(f"[serial_monitor] Reading {ser.port} for {timeout}s ...", file=sys.stderr)
    start = time.time()
    saw_output = False
    while time.time() - start < timeout:
        data = ser.readline()
        if not data:
            continue
        line = data.decode("utf-8", errors="replace").rstrip("\r\n")
        print(line)
        sys.stdout.flush()
        saw_output = True
    return saw_output


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="ESP-IDF serial monitor for non-interactive agent workflows"
    )
    parser.add_argument("--timeout", type=float, default=15.0, help="Read duration in seconds")
    parser.add_argument("--port", help="Serial port path; auto-detect when omitted")
    parser.add_argument("--baud", type=int, default=115200, help="Baud rate")
    parser.add_argument("--no-reset", action="store_true", help="Read without resetting the board")
    parser.add_argument("--list-ports", action="store_true", help="Print detected ports and exit")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.list_ports:
            return print_ports()
        port = args.port or auto_detect_port()
        ser = open_serial(port, args.baud)
    except (AutoDetectError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    try:
        if not args.no_reset:
            hardware_reset(ser)
        saw_output = stream_output(ser, args.timeout)
        if not saw_output:
            print("[serial_monitor] No logs captured during the timeout window.", file=sys.stderr)
    except Exception as exc:
        if not is_serial_error(exc):
            raise
        print(f"ERROR: Serial communication failed on {ser.port}: {exc}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\n[serial_monitor] Interrupted.", file=sys.stderr)
    finally:
        ser.close()
        print("[serial_monitor] Done.", file=sys.stderr)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
