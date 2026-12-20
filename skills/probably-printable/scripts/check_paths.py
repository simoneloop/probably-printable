"""Read-only, conservative wall path probe for Bambu Studio plain text G-code."""
import argparse
import math
import re
import sys
from dataclasses import dataclass

WALLS = {"Inner wall", "Outer wall"}
WORD = re.compile(r"([XYZEF])([-+]?(?:\d+(?:\.\d*)?|\.\d+))")


@dataclass
class Layer:
    z: float
    inner: int = 0
    outer: int = 0
    skipped: int = 0


def probe(lines, axis, band, span):
    """Count uninterrupted crossings along axis while within perpendicular span."""
    low, high = band
    left, right = span
    if not (low < high and left < right and axis in ("X", "Y")
            and all(map(math.isfinite, (*band, *span)))):
        raise ValueError("Invalid probe bounds or axis")
    cross = "Y" if axis == "X" else "X"
    layers = []
    pos = {}
    feature = ""
    mode = set()
    side = 0
    wiping = False
    active = False
    expected = None
    for n, raw in enumerate(lines, 1):
        line = raw.strip()
        if line == "; CHANGE_LAYER":
            if active:
                raise ValueError("Missing Z_HEIGHT")
            active = True
            feature, side = "", 0
            continue
        if line.startswith("; Z_HEIGHT:"):
            z = float(line.split(":", 1)[1])
            if not active or not math.isfinite(z) or (layers and z <= layers[-1].z):
                raise ValueError(f"Unexpected layer at line {n}")
            active = False
            layers.append(Layer(z))
            continue
        if line.startswith("; layer num/total_layer_count:"):
            number, total = map(int, line.split(":", 1)[1].split("/"))
            if number != len(layers) or expected not in (None, total):
                raise ValueError("Inconsistent layer numbers")
            expected = total
        if line.startswith("; FEATURE:"):
            feature, side = line.split(":", 1)[1].strip(), 0
            continue
        if line.startswith("; WIPE_"):
            wiping, side = line.startswith("; WIPE_START"), 0
        if line.startswith(("; OBJECT_ID:", "; SKIPPABLE_")):
            feature, side = "", 0
        tokens = line.partition(";")[0].split()
        if not tokens:
            continue
        cmd, words = tokens[0], tokens[1:]
        if cmd in {"G21", "G90", "M83", "G20", "G91", "M82"}:
            counterpart = {"G20": "G21", "G91": "G90", "M82": "M83"}
            if cmd in counterpart:
                mode.discard(counterpart[cmd])
                if layers:
                    raise ValueError(f"Unsupported {cmd} at line {n}")
            else:
                mode.add(cmd)
            side = 0
            continue
        if not layers:
            continue
        if cmd in {"M204", "M73", "M106", "M107"}:
            continue
        if cmd not in {"G0", "G1"}:
            if (cmd in {"G2", "G3"} and feature in WALLS and not wiping
                    and any(w.startswith("E") for w in words)):
                layers[-1].skipped += 1
            side = 0
            # Arcs are never counted. Require a known endpoint before resuming.
            if cmd in {"G2", "G3"} and mode == {"G21", "G90", "M83"}:
                for w in words:
                    if w[:1] in ("X", "Y", "Z") and WORD.fullmatch(w):
                        pos[w[0]] = float(w[1:])
                    elif w[:1] in ("X", "Y", "Z"):
                        pos.clear()
                        break
            elif cmd != "G92" or any(w[0] != "E" for w in words):
                pos.clear()
            continue
        if mode != {"G21", "G90", "M83"}:
            raise ValueError(f"Expected G21 G90 M83 before motion at line {n}")
        fields = {}
        for word in words:
            if not WORD.fullmatch(word) or word[0] in fields:
                raise ValueError(f"Unexpected motion word {word} at line {n}")
            fields[word[0]] = float(word[1:])
            if not math.isfinite(fields[word[0]]):
                raise ValueError("Nonfinite motion")
        if not fields.keys() - {"F"}:
            continue
        old = pos.copy()
        pos.update({k: fields[k] for k in "XYZ" if k in fields})
        layer = layers[-1]
        if (wiping or cmd != "G1" or feature not in WALLS or fields.get("E", 0) <= 0
                or not fields.keys() & {"X", "Y"}):
            side = 0
            continue
        if len(old) != 3 or old["Z"] != pos["Z"] or abs(pos["Z"] - layer.z) > 1e-5:
            layer.skipped += 1
            side = 0
            continue
        # Clip only the lateral span. Track entry from one side of the band
        # until the same uninterrupted polyline emerges on the opposite side.
        v, dv = old[cross], pos[cross] - old[cross]
        if dv:
            t0, t1 = sorted(((left - v) / dv, (right - v) / dv))
            t0, t1 = max(0, t0), min(1, t1)
        elif left <= v <= right:
            t0, t1 = 0, 1
        else:
            t0, t1 = 1, 0
        if t0 >= t1:
            side = 0
            continue
        if t0 > 0:
            side = 0
        for t in (t0, t1):
            u = old[axis] + t * (pos[axis] - old[axis])
            here = -1 if u < low else 1 if u > high else 0
            if here and side and here != side:
                if feature == "Outer wall":
                    layer.outer += 1
                else:
                    layer.inner += 1
            side = here or side
        if t1 < 1:
            side = 0
    if active or not layers or (expected is not None and expected != len(layers)):
        raise ValueError("Missing or incomplete Bambu layer metadata")
    return layers


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("gcode")
    parser.add_argument("--axis", required=True, choices=["X", "Y"])
    parser.add_argument("--band", required=True, type=float, nargs=2)
    parser.add_argument("--span", required=True, type=float, nargs=2)
    parser.add_argument("--z", type=float, nargs=2)
    parser.add_argument("--require-outer", action="store_true",
                        help="Require an outer wall crossing in every selected layer")
    args = parser.parse_args()
    try:
        with open(args.gcode, encoding="utf-8-sig") as file:
            layers = probe(file, args.axis, args.band, args.span)
        rows = [(i, s) for i, s in enumerate(layers, 1)
                if not args.z or args.z[0] <= s.z <= args.z[1]]
        if not rows:
            raise ValueError("No matching layers")
    except (OSError, ValueError) as err:
        parser.error(str(err))
    print("layer,z_mm,outer_crossings,inner_crossings,skipped_wall_moves")
    for i, s in rows:
        print(f"{i},{s.z},{s.outer},{s.inner},{s.skipped}")
    if args.require_outer:
        return int(any(not s.outer for _, s in rows))
    return int(any(not (s.outer or s.inner) for _, s in rows))


if __name__ == "__main__":
    sys.exit(main())
