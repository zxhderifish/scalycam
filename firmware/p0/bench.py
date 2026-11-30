"""Calibrate a ScalyCam P0 over USB and save paired JPEG / weight records."""
import argparse
import json
import math
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

import serial


def command(port, text):
    port.write((text + "\n").encode("ascii"))
    port.flush()
    result = port.readline().decode("ascii", errors="replace").strip()
    if not result:
        raise RuntimeError("No reply. Check the port, firmware and USB data cable.")
    if result.startswith("ERR"):
        raise RuntimeError(result)
    return result


def read_raw(port):
    fields = command(port, "RAW").split()
    if len(fields) != 2 or fields[0] != "RAW":
        raise RuntimeError("Unexpected ADC reply: " + str(fields))
    return int(fields[1])


def capture(port, tare, counts_per_g, root):
    fields = command(port, "SHOT").split()
    if len(fields) != 3 or fields[0] != "JPEG":
        raise RuntimeError("Unexpected capture header: " + str(fields))
    raw, length = map(int, fields[1:])
    if not 4 <= length <= 2_000_000:
        raise RuntimeError("Invalid JPEG length.")
    image = port.read(length)
    if len(image) != length or not image.startswith(b"\xff\xd8") or not image.endswith(b"\xff\xd9"):
        raise RuntimeError("Incomplete JPEG. Reconnect and retry.")
    grams = (raw - tare) / counts_per_g
    now = datetime.now(timezone.utc)
    name = now.strftime("%Y%m%dT%H%M%S") + "-" + uuid.uuid4().hex[:8]
    root.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=root) as staging:
        pair = Path(staging) / "pair"
        pair.mkdir()
        (pair / "camera.jpg").write_bytes(image)
        record = dict(received_utc=now.isoformat(), grams=round(grams, 2), raw_counts=raw,
                      tare_counts=tare, counts_per_gram=counts_per_g, jpeg_bytes=length)
        (pair / "weight.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
        pair.rename(root / name)
    print(f"{grams:.1f} g    {root / name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("port", help="Serial port, e.g. COM7")
    parser.add_argument("--out", type=Path, default=Path("captures"))
    args = parser.parse_args()
    with serial.Serial(args.port, 115200, timeout=8, write_timeout=4) as port:
        time.sleep(2)
        port.reset_input_buffer()
        if command(port, "HELLO") != "P0 OK":
            raise RuntimeError("Unexpected board reply. Check port and P0 firmware.")
        input("Empty the deck, wait for it to settle, then press Enter. ")
        zero = read_raw(port)
        grams = float(input("Known reference mass in grams: "))
        if not math.isfinite(grams) or grams <= 0:
            raise ValueError("Enter a positive, known mass in grams.")
        input("Place that mass at the center, let it settle, then press Enter. ")
        span = read_raw(port) - zero
        if abs(span) < 16:
            raise RuntimeError("Too little ADC response. Check beam mounting and HX711 wiring.")
        counts_per_g = span / grams
        input("Remove the reference. Place an empty dish, let it settle, then press Enter to tare. ")
        tare = read_raw(port)
        while True:
            action = input("Add food and press Enter to capture; t to tare; q to quit. ").strip().lower()
            if action == "q":
                return
            if action == "t":
                tare = read_raw(port)
                print("Tared.")
            elif not action:
                capture(port, tare, counts_per_g, args.out)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, RuntimeError, OSError) as exc:
        raise SystemExit(str(exc)) from exc
