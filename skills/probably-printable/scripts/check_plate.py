"""Compare Bambu-style 3MF projects after an object settings edit. Read only."""
import argparse
import hashlib
import zipfile
import xml.etree.ElementTree as ET

CFG = "Metadata/model_settings.config"

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def inspect(path, plate_id):
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        require(len(names) == len(set(names)) and z.testzip() is None, "Invalid archive")
        members = {}
        for name in names:
            if name == CFG:
                continue
            digest = hashlib.sha256()
            with z.open(name) as part:
                for block in iter(lambda: part.read(1024 * 1024), b""):
                    digest.update(block)
            members[name] = digest.digest()
        root = ET.fromstring(z.read(CFG))
    def field(node, key):
        matches = node.findall("metadata[@key='%s']" % key)
        require(len(matches) == 1, "Missing or duplicate identifier")
        return matches[0].attrib["value"]
    targets, others, plates = set(), set(), set()
    for plate in root.findall("plate"):
        pid = field(plate, "plater_id")
        require(pid not in plates, "Duplicate plate")
        plates.add(pid)
        for instance in plate.findall("model_instance"):
            (targets if pid == plate_id else others).add(field(instance, "object_id"))
    require(targets and targets.isdisjoint(others), "Empty, missing or shared plate objects")
    ids = [obj.attrib["id"] for obj in root.findall("object")]
    require(len(ids) == len(set(ids)) and targets.union(others).issubset(ids),
            "Duplicate or missing object")
    settings = {}
    for obj in root.findall("object"):
        oid = obj.attrib["id"]
        if oid in targets:
            for node in list(obj.findall("metadata")):
                key = node.attrib["key"]
                if key in {"sparse_infill_density", "wall_loops", "enable_support", "sparse_infill_pattern"}:
                    require((oid,key) not in settings, "Duplicate setting")
                    settings[oid,key] = node.attrib["value"]
                    obj.remove(node)
    return (members, ET.canonicalize(ET.tostring(root), strip_text=True)), settings

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original")
    parser.add_argument("candidate")
    parser.add_argument("plate_id")
    args = parser.parse_args()
    base, a = inspect(args.original, args.plate_id)
    current, b = inspect(args.candidate, args.plate_id)
    require(base == current, "Other data changed. Inspect before saving.")
    require(a != b, "No supported change detected")
    for k in sorted(a.keys() | b.keys()):
        if a.get(k) != b.get(k):
            print(k, a.get(k), "->", b.get(k))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, ET.ParseError, OSError, zipfile.BadZipFile) as exc:
        raise SystemExit(str(exc)) from None
