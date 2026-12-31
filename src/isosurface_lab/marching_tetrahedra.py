"""Marching tetrahedra: split each cell into tetrahedra and cut each one."""

import numpy as np

from .mesh import Mesh
from .phantoms import Spacing


def marching_tetrahedra(data: np.ndarray, level: float, spacing: Spacing) -> Mesh:
    raise NotImplementedError("See issue #1")
