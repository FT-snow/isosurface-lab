"""Triangle mesh and the measurements used to compare methods."""

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Mesh:
    """Vertices are (x, y, z) in world units. Faces wind anticlockwise seen from outside."""

    vertices: np.ndarray
    faces: np.ndarray

    def _corners(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        a, b, c = self.vertices[self.faces].transpose(1, 0, 2)
        return a, b, c

    def volume(self) -> float:
        """Signed enclosed volume. Negative means the faces point inwards."""
        a, b, c = self._corners()
        return float(np.einsum("ij,ij->i", a, np.cross(b, c)).sum() / 6)

    def area(self) -> float:
        a, b, c = self._corners()
        return float(np.linalg.norm(np.cross(b - a, c - a), axis=1).sum() / 2)

    def _edge_counts(self) -> np.ndarray:
        edges = np.sort(self.faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1)
        return np.unique(edges, axis=0, return_counts=True)[1]

    def boundary_edges(self) -> int:
        """Edges with one face. Zero for a mesh without holes."""
        return int((self._edge_counts() == 1).sum())

    def non_manifold_edges(self) -> int:
        """Edges shared by more than two faces."""
        return int((self._edge_counts() > 2).sum())

    def euler_characteristic(self) -> int:
        """V - E + F: 2 for a sphere, 0 for a torus."""
        used = np.unique(self.faces).size
        return int(used - self._edge_counts().size + len(self.faces))
