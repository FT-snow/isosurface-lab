"""Test volumes with exact answers.

Arrays are indexed [z, y, x] and spacing is (x, y, z), as in InVesalius.
Values are positive inside the shape and negative outside, so the surface is at level 0.
"""

from collections.abc import Callable
from dataclasses import dataclass

import numpy as np

Spacing = tuple[float, float, float]


@dataclass(frozen=True)
class Phantom:
    name: str
    data: np.ndarray
    spacing: Spacing
    depth: Callable[[np.ndarray], np.ndarray]
    volume: float
    area: float
    euler: int

    def distance_error(self, points: np.ndarray) -> np.ndarray:
        """Distance from each point to the true surface."""
        return np.abs(self.depth(points))


def _sample(depth, half_size: float, spacing: Spacing) -> np.ndarray:
    # The offset keeps samples off the shape's planes of symmetry.
    x, y, z = (np.arange(-half_size, half_size + s, s) + 0.137 * s for s in spacing)
    zz, yy, xx = np.meshgrid(z, y, x, indexing="ij")
    return depth(np.stack([xx, yy, zz], axis=-1))


def _build(name, depth, half_size, spacing, volume, area, euler) -> Phantom:
    origin = np.array([-half_size + 0.137 * s for s in spacing])
    return Phantom(
        name=name,
        data=_sample(depth, half_size, spacing),
        spacing=spacing,
        depth=lambda points: depth(points + origin),
        volume=volume,
        area=area,
        euler=euler,
    )


def sphere(radius: float = 10, spacing: Spacing = (1, 1, 1)) -> Phantom:
    def depth(p):
        return radius - np.linalg.norm(p, axis=-1)

    volume = 4 / 3 * np.pi * radius**3
    return _build("sphere", depth, radius * 1.4, spacing, volume, 4 * np.pi * radius**2, 2)


def torus(major: float = 10, minor: float = 4, spacing: Spacing = (1, 1, 1)) -> Phantom:
    def depth(p):
        ring = np.linalg.norm(p[..., :2], axis=-1) - major
        return minor - np.hypot(ring, p[..., 2])

    volume = 2 * np.pi**2 * major * minor**2
    area = 4 * np.pi**2 * major * minor
    return _build("torus", depth, (major + minor) * 1.3, spacing, volume, area, 0)


def box(half: float = 8, spacing: Spacing = (1, 1, 1)) -> Phantom:
    """A cube, whose sharp edges show what each method rounds off."""

    def depth(p):
        q = np.abs(p) - half
        outside = np.linalg.norm(np.maximum(q, 0), axis=-1)
        return -(outside + np.minimum(q.max(axis=-1), 0))

    return _build("box", depth, half * 1.5, spacing, (2 * half) ** 3, 6 * (2 * half) ** 2, 2)
