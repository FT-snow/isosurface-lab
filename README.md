# Isosurface Lab

A CT scan is a block of numbers. To show a bone in 3D, software has to find the surface hidden in that block and turn it into triangles. This project compares ways of doing that on shapes whose volume, area and position are known exactly.

**Results:** [isosurface-lab.vercel.app](https://isosurface-lab.vercel.app)

## Methods

| Method | Status |
| --- | --- |
| VTK contour filter, which [InVesalius](https://github.com/invesalius/invesalius3) uses | Baseline, working |
| Marching tetrahedra | Not started ([#1](https://github.com/FT-snow/isosurface-lab/issues/1)) |
| Surface nets | Not started ([#2](https://github.com/FT-snow/isosurface-lab/issues/2)) |
| Dual contouring | Not started ([#3](https://github.com/FT-snow/isosurface-lab/issues/3)) |

## What is measured

- **Volume and area error** against the exact value.
- **Largest distance** from any mesh vertex to the true surface.
- **Holes:** edges that belong to only one triangle.
- **Topology:** a sphere must stay a sphere, and a torus must keep its hole.
- **Time** for one run.

The shapes are a sphere, a torus and a box. The box has sharp edges, which show how much each method rounds off. Each shape is also sampled with 0.5 × 0.5 × 1.5 spacing, because CT slices are often further apart than the pixels within them.

## Run it

You need [uv](https://docs.astral.sh/uv/).

```sh
uv sync
uv run pytest
uv run python -m isosurface_lab.bench
```

Tests for unfinished methods are skipped. They start running as soon as the method returns a mesh.

## Add a method

Write a function that takes `(data, level, spacing)` and returns a `Mesh`, then add it to `methods.py`.

- `data` is indexed `[z, y, x]`, and `spacing` is `(x, y, z)`.
- Values above `level` are inside.
- Vertices are `(x, y, z)` in world units, with the first sample at the origin.
- Triangles wind anticlockwise when seen from outside.

## Use of AI

The test shapes, measurements, baseline, tests and results page were set up with Claude. I am writing the three extraction methods myself.

## Licence

[MIT](LICENSE)
