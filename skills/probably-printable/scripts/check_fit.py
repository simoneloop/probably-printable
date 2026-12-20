"""Worst-case dimensional fit along one axis. All inputs in mm except scale."""
import argparse
import json
from math import isfinite, radians, sin, cos


def fit(socket, insert, socket_error=0, insert_error=0, scale=1, shift=0,
        minimum=None, maximum=None, square_angle=0):
    """Errors are absolute post-print size bounds. Shift is worst center offset."""
    for x in (socket, insert, scale):
        if not isfinite(x) or x <= 0:
            raise ValueError("Sizes and scale must be positive and finite")
    for x in (socket_error, insert_error, shift):
        if not isfinite(x) or x < 0:
            raise ValueError("Errors and shift must be nonnegative and finite")
    for x in (minimum, maximum):
        if x is not None and not isfinite(x):
            raise ValueError("Invalid limit")
    if minimum is not None and maximum is not None and maximum < minimum:
        raise ValueError("Inverted limits")
    if socket * scale <= socket_error or insert * scale <= insert_error:
        raise ValueError("Size interval reaches zero")
    if not isfinite(square_angle):
        raise ValueError("Invalid angle")
    angle = radians(square_angle % 90)
    factor = abs(cos(angle)) + abs(sin(angle))
    nominal = (socket - insert * factor) * scale
    spread = socket_error + insert_error * factor
    low, high = (nominal - spread)/2 - shift, (nominal + spread)/2 + shift
    if not all(map(isfinite, (low, high, socket*scale, insert*scale))):
        raise ValueError("Out of range")
    fail = ((minimum is not None and low < minimum - 1e-10) or
            (maximum is not None and high > maximum + 1e-10))
    return dict(total_mm=nominal, centered_side_mm=nominal/2,
                min_side_mm=low, max_side_mm=high, interference_possible=low < -1e-10,
                within_given_limits=None if minimum is None and maximum is None else not fail)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for key in ("socket", "insert"):
        p.add_argument(key, type=float)
    for key, default in [("socket-error", 0), ("insert-error", 0), ("shift", 0),
                         ("scale", 1), ("square-angle", 0), ("minimum", None), ("maximum", None)]:
        p.add_argument("--"+key, type=float, default=default)
    try:
        result = fit(**vars(p.parse_args()))
    except ValueError as exc:
        p.error(str(exc))
    print(json.dumps(result, indent=2))
    if result["within_given_limits"] is False:
        raise SystemExit(1)
