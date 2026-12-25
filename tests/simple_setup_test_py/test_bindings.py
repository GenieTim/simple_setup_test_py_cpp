import unittest

import numpy as np

import simple_setup_test_py_cpp as cpp


class BindingsTestCase(unittest.TestCase):
    """Exercise the pybind11 conversions between numpy/Python and Eigen/C++."""

    TRIANGLE = [
        np.array([0.0, 0.0, 0.0]),
        np.array([1.0, 0.0, 0.0]),
        np.array([0.0, 1.0, 0.0]),
    ]

    def test_eigen_vector_is_returned_as_numpy_array(self):
        vector = cpp.pointsToVector3d(1.5, -2, z=3)
        self.assertIsInstance(vector, np.ndarray)
        self.assertEqual(vector.dtype, np.float64)
        np.testing.assert_array_equal(vector, [1.5, -2.0, 3.0])

    def test_segment_intersects_triangle(self):
        above = np.array([0.25, 0.25, 1.0])
        below = np.array([0.25, 0.25, -1.0])
        self.assertIs(
            cpp.segmentIntersectsTriangle(above, below, *self.TRIANGLE), True
        )
        # the segment ends before it reaches the triangle
        self.assertIs(
            cpp.segmentIntersectsTriangle(
                above, np.array([0.25, 0.25, 0.5]), *self.TRIANGLE
            ),
            False,
        )
        # passes next to the triangle
        self.assertFalse(
            cpp.segmentIntersectsTriangle(
                above + 2.0, below + 2.0, *self.TRIANGLE)
        )

    def test_default_argument_can_be_overridden_by_keyword(self):
        above = np.array([0.25, 0.25, 1.0])
        below = np.array([0.25, 0.25, -1.0])
        # a huge tolerance classifies every segment as parallel to the triangle
        self.assertFalse(
            cpp.segmentIntersectsTriangle(
                above, below, *self.TRIANGLE, EPS=10.0)
        )

    def test_wrong_shapes_and_types_are_rejected(self):
        with self.assertRaises(TypeError):
            cpp.segmentIntersectsTriangle(
                np.zeros(4), np.zeros(3), *self.TRIANGLE)
        with self.assertRaises(TypeError):
            cpp.pointsToVector3d("a", 0.0, 0.0)
        with self.assertRaises(TypeError):
            cpp.SampleClass().set_value("not a number")
