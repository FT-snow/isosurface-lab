import numpy as np
import pytest

from isosurface_lab.mesh import Mesh

TETRAHEDRON = Mesh(
    np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]], dtype=float),
    np.array([[0, 2, 1], [0, 1, 3], [0, 3, 2], [1, 2, 3]]),
)


def test_tetrahedron_measurements():
    assert TETRAHEDRON.volume() == pytest.approx(1 / 6)
    assert TETRAHEDRON.area() == pytest.approx(1.5 + np.sqrt(3) / 2)
    assert TETRAHEDRON.boundary_edges() == 0
    assert TETRAHEDRON.euler_characteristic() == 2


def test_flipped_faces_give_negative_volume():
    flipped = Mesh(TETRAHEDRON.vertices, TETRAHEDRON.faces[:, ::-1])
    assert flipped.volume() == pytest.approx(-1 / 6)


def test_missing_face_is_a_hole():
    assert Mesh(TETRAHEDRON.vertices, TETRAHEDRON.faces[1:]).boundary_edges() == 3


def test_extra_face_is_non_manifold():
    faces = np.vstack([TETRAHEDRON.faces, [[0, 1, 2]]])
    assert Mesh(TETRAHEDRON.vertices, faces).non_manifold_edges() == 3
