"""Checks every method must pass. Unfinished methods are skipped."""

import numpy as np
import pytest

from isosurface_lab.methods import METHODS
from isosurface_lab.phantoms import box, sphere, torus

SPACINGS = [(1, 1, 1), (0.5, 0.5, 1.5)]


@pytest.fixture(params=METHODS.values(), ids=METHODS.keys())
def extract(request):
    def run(phantom):
        try:
            return request.param(phantom.data, 0, phantom.spacing)
        except NotImplementedError as todo:
            pytest.skip(str(todo))

    return run


@pytest.mark.parametrize("spacing", SPACINGS, ids=["even", "uneven"])
@pytest.mark.parametrize("make", [sphere, torus, box])
class TestEveryMethod:
    def test_surface_is_closed(self, extract, make, spacing):
        mesh = extract(make(spacing=spacing))
        assert mesh.boundary_edges() == 0
        assert mesh.non_manifold_edges() == 0

    def test_topology(self, extract, make, spacing):
        phantom = make(spacing=spacing)
        assert extract(phantom).euler_characteristic() == phantom.euler

    def test_volume_and_direction(self, extract, make, spacing):
        phantom = make(spacing=spacing)
        assert extract(phantom).volume() == pytest.approx(phantom.volume, rel=0.05)

    def test_vertices_are_near_the_surface(self, extract, make, spacing):
        phantom = make(spacing=spacing)
        error = phantom.distance_error(extract(phantom).vertices)
        assert error.max() < np.linalg.norm(spacing) / 2


def test_finer_grid_is_more_accurate(extract):
    coarse, fine = sphere(spacing=(2, 2, 2)), sphere(spacing=(0.5, 0.5, 0.5))
    coarse_error = abs(extract(coarse).volume() - coarse.volume)
    assert abs(extract(fine).volume() - fine.volume) < coarse_error / 4
