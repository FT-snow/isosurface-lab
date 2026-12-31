"""Measure every finished method: python -m isosurface_lab.bench"""

import json
import sys
import time
from pathlib import Path

from .methods import METHODS
from .phantoms import box, sphere, torus

ANISOTROPIC = (0.5, 0.5, 1.5)


def measure(method, phantom) -> dict:
    start = time.perf_counter()
    mesh = method(phantom.data, 0, phantom.spacing)
    seconds = time.perf_counter() - start
    error = phantom.distance_error(mesh.vertices)
    return {
        "triangles": len(mesh.faces),
        "volume_error_pct": round(100 * (mesh.volume() / phantom.volume - 1), 3),
        "area_error_pct": round(100 * (mesh.area() / phantom.area - 1), 3),
        "max_distance": round(float(error.max()), 4),
        "boundary_edges": mesh.boundary_edges(),
        "ms": round(1000 * seconds, 1),
    }


def run() -> list[dict]:
    rows = []
    for spacing in [(1, 1, 1), ANISOTROPIC]:
        for make in (sphere, torus, box):
            phantom = make(spacing=spacing)
            for name, method in METHODS.items():
                row = {"method": name, "shape": phantom.name, "spacing": list(spacing)}
                try:
                    rows.append(row | measure(method, phantom))
                except NotImplementedError:
                    continue
    return rows


def main() -> None:
    rows = run()
    columns = list(rows[0])
    print("| " + " | ".join(columns) + " |")
    print("| " + " | ".join("---" for _ in columns) + " |")
    for row in rows:
        print("| " + " | ".join(str(row[c]) for c in columns) + " |")
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(json.dumps(rows, indent=2) + "\n")


if __name__ == "__main__":
    main()
