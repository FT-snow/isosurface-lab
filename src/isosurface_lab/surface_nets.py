"""Surface nets: one vertex per crossed cell, joined across crossed edges."""

import numpy as np

from .mesh import Mesh
from .phantoms import Spacing


def surface_nets(data: np.ndarray, level: float, spacing: Spacing) -> Mesh:
    raise NotImplementedError("See issue #2")
