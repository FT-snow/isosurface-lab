"""Every method under comparison. All take (data, level, spacing) and return a Mesh."""

from .baseline import vtk_contour
from .dual_contouring import dual_contouring
from .marching_tetrahedra import marching_tetrahedra
from .surface_nets import surface_nets

METHODS = {
    "VTK contour (baseline)": vtk_contour,
    "Marching tetrahedra": marching_tetrahedra,
    "Surface nets": surface_nets,
    "Dual contouring": dual_contouring,
}
