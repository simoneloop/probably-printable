"""Read paired Bambu Studio CLI reports without extracting files or running G-code."""
import argparse
import json
from pathlib import Path
import xml.etree.ElementTree as ET
import zipfile

INFO = "Metadata/slice_info.config"
LIMIT = 16 * 1024 * 1024


def add_id(ids, value):
    if not str(value).isascii() or not str(value).isdecimal() or int(value) <= 0:
        raise ValueError(f"Invalid plate ID {value!r}")
    if int(value) in ids:
        raise ValueError(f"Duplicate plate ID {value}")
    ids.add(int(value))


def report(result, archive, expected):
    errors, warnings = [], []
    js_ids, xml_ids = set(), set()
    if result.stat().st_size > LIMIT:
        raise ValueError("Oversized result.json")
    data = json.loads(result.read_text(encoding="utf-8-sig"))
    if type(data.get("return_code")) is not int or data["return_code"] != 0:
        errors.append(f"CLI return_code={data.get('return_code')} {data.get('error_string')}")
    if errors and not data.get("sliced_plates"):
        raise ValueError(errors[0])
    for plate in [data, *data["sliced_plates"]]:
        if plate is not data:
            add_id(js_ids, plate["id"])
        for key in ("warning_message", "warnings", "warning"):
            if plate.get(key):
                warnings.append(f"JSON plate {plate.get('id', 'global')}: {plate[key]}")
    for message in warnings:
        print("WARNING", message)
    for message in errors:
        print("ERROR", message)
    json_error = bool(errors)
    json_warning = bool(warnings)
    warnings.clear()
    errors.clear()
    with zipfile.ZipFile(archive) as z:
        if z.namelist().count(INFO) != 1 or z.getinfo(INFO).file_size > LIMIT:
            raise ValueError("Missing, duplicate or oversized " + INFO)
        content = z.read(INFO)
    if b"<!DOCTYPE" in content.upper():
        raise ValueError("Unexpected XML doctype")
    root = ET.fromstring(content.decode("utf-8-sig"))
    for element in root.iter():
        element.tag = element.tag.rsplit("}", 1)[-1]
    owners = {}
    for p in root.iter("plate"):
        meta = {}
        for node in p.findall("metadata"):
            key = node.attrib["key"]
            if key in meta and key in {"index", "outside", "weight", "support_used", "prediction"}:
                raise ValueError(f"Duplicate metadata: {key}")
            meta[key] = node.attrib["value"]
        pid = meta["index"]
        add_id(xml_ids, pid)
        owners.update((node, pid) for node in p.iter())
        print(f"Plate {pid}: support_used={meta.get('support_used', '?')} "
              f"weight_g={meta.get('weight', '?')} time_s={meta.get('prediction', '?')}")
        if meta.get("outside", "").lower() in ("true", "1"):
            errors.append(f"Plate {pid}: outside")
        for obj in p.findall("object"):
            if obj.get("skipped", "").lower() in ("true", "1"):
                errors.append(f"Plate {pid}: skipped object {obj.get('name')}")
    for node in root.iter():
        if node.tag in ("warning", "error"):
            message = node.get("msg") or node.get("message") or node.text or str(node.attrib)
            target = warnings if node.tag == "warning" else errors
            target.append(f"XML plate {owners.get(node, 'global')}: {message} "
                          f"level={node.get('level')} code={node.get('error_code')}")
    if not js_ids or js_ids != xml_ids or (expected and set(expected) != js_ids):
        errors.append(f"Plate mismatch: JSON={sorted(js_ids)} XML={sorted(xml_ids)} expected={expected}")
    for message in warnings:
        print("WARNING", message)
    for message in errors:
        print("ERROR", message)
    if errors or json_error:
        return 2
    if warnings or json_warning:
        return 1
    print("No reported warnings in checked fields. Inspect toolpaths separately.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("result", type=Path)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--plates", type=int, nargs="+", help="expected plate IDs, e.g. 1 2 3")
    args = parser.parse_args()
    try:
        return report(args.result, args.archive, args.plates)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RuntimeError,
            ET.ParseError, zipfile.BadZipFile) as exc:
        print("ERROR: incomplete or unsupported reports:", exc)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
