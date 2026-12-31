"""Dual contouring: like surface nets, but vertices are placed using surface normals."""

import numpy as np

from .mesh import Mesh
from .phantoms import Spacing


def dual_contouring(data: np.ndarray, level: float, spacing: Spacing) -> Mesh:
    raise NotImplementedError("See issue #3")
