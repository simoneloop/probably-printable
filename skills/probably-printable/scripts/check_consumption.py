"""Compare Bambu Studio filament estimates for the same model, copies and plate.

Read only the G-code headers. Per-object overrides may differ from global settings.
Exit 0 for matching checked fields, 1 for differences to review, 2 for invalid input.
"""
import argparse
from decimal import Decimal
from pathlib import Path
import re
import zipfile

LIMIT = 2 * 1024 * 1024
KEYS = (
    "printer_settings_id", "nozzle_diameter", "filament_settings_id",
    "filament_diameter", "filament_density", "layer_height", "wall_loops",
    "sparse_infill_pattern", "sparse_infill_density", "top_shell_layers",
    "top_shell_thickness", "bottom_shell_layers", "bottom_shell_thickness",
    "enable_support", "brim_type",
)


def header(stream):
    data = stream.read(LIMIT)
    prefix, end, _ = data.partition(b"; CONFIG_BLOCK_END")
    if not end:
        raise ValueError("Missing or oversized Bambu G-code configuration")
    text = prefix.decode("utf-8-sig")
    head, sep, config = text.partition("; CONFIG_BLOCK_START")
    if not sep or "; HEADER_BLOCK_END" not in head or "; BambuStudio " not in head:
        raise ValueError("Expected Bambu Studio header and configuration")

    def amounts(label):
        rows = re.findall(r"^; " + re.escape(label) + r"[ \t]*:[ \t]*(.*)$", head, re.M)
        if len(rows) != 1:
            raise ValueError(f"Missing or duplicate {label}")
        values = [v.strip() for v in rows[0].split(",")]
        if not all(re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", v) for v in values):
            raise ValueError(f"Invalid {label}")
        return [Decimal(v) for v in values]

    grams = amounts("total filament weight [g]")
    length = amounts("total filament length [mm]")
    if len(grams) != len(length) or not sum(grams) or not sum(length):
        raise ValueError("Inconsistent or empty filament totals")
    settings = {}
    for line in config.splitlines():
        key, sep, value = line.removeprefix("; ").partition(" = ")
        if sep and key in KEYS:
            if key in settings:
                raise ValueError(f"Duplicate {key}")
            settings[key] = value.strip()
    for key in ("wall_loops", "sparse_infill_pattern", "sparse_infill_density", "layer_height"):
        if not settings.get(key):
            raise ValueError(f"Missing {key}")
    return sum(grams), sum(length) / 1000, settings


def read(path, plate):
    if path.suffix.lower() == ".3mf":
        if plate is None:
            raise ValueError("Specify --plate for a sliced 3MF")
        member = f"Metadata/plate_{plate}.gcode"
        with zipfile.ZipFile(path) as archive:
            if archive.namelist().count(member) != 1:
                raise ValueError(f"Missing or duplicate {member}. Use a sliced 3MF.")
            with archive.open(member) as f:
                return header(f)
    with path.open("rb") as f:
        return header(f)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path, help="preview or sent G-code, plain or in a sliced 3MF")
    parser.add_argument("candidate", type=Path, help="test slice, plain G-code or sliced 3MF")
    parser.add_argument("--plate", type=int, help="one-based plate ID inside each archive")
    args = parser.parse_args()
    if args.plate is not None and args.plate < 1:
        parser.error("Expected a positive plate ID")
    try:
        g, m, ref = read(args.reference, args.plate)
        g2, m2, test = read(args.candidate, args.plate)
    except (OSError, ValueError, RuntimeError, zipfile.BadZipFile) as exc:
        parser.error(str(exc))
    print(f"Reference {g} g / {m} m | Test {g2} g / {m2} m")
    print(f"Test minus reference {g2-g:+} g / {m2-m:+} m")
    for key in KEYS:
        if ref.get(key) != test.get(key):
            print(f"Global {key} {ref.get(key, '?')} -> {test.get(key, '?')}")
    if (g, m) != (g2, m2) and ref == test:
        print("Totals differ despite matching checked settings. Review copies, scale, overrides and paths.")
    return int((g, m, ref) != (g2, m2, test))


if __name__ == "__main__":
    raise SystemExit(main())
