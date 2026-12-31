"""VTK's contour filter, which InVesalius uses to create surfaces."""

import numpy as np
from vtkmodules.util.numpy_support import numpy_to_vtk, vtk_to_numpy
from vtkmodules.vtkCommonDataModel import vtkImageData
from vtkmodules.vtkFiltersCore import vtkContourFilter

from .mesh import Mesh
from .phantoms import Spacing


def vtk_contour(data: np.ndarray, level: float, spacing: Spacing) -> Mesh:
    image = vtkImageData()
    image.SetDimensions(*data.shape[::-1])
    image.SetSpacing(*spacing)
    image.GetPointData().SetScalars(numpy_to_vtk(data.ravel(), deep=True))

    contour = vtkContourFilter()
    contour.SetInputData(image)
    contour.SetValue(0, level)
    contour.ComputeNormalsOff()
    contour.Update()

    output = contour.GetOutput()
    vertices = vtk_to_numpy(output.GetPoints().GetData()).astype(np.float64)
    faces = vtk_to_numpy(output.GetPolys().GetConnectivityArray()).reshape(-1, 3)
    return Mesh(vertices, faces.astype(np.int64))
