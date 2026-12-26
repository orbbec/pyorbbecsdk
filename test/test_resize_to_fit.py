"""Check the example display helper with synthetic color and depth frames."""

import cv2
import numpy as np
import pytest

from examples.utils import resize_to_fit


@pytest.mark.parametrize("shape", [(2, 4), (2, 4, 1), (2, 4, 3)])
def test_resize_to_fit_keeps_channels_and_padding(shape):
    source = np.arange(np.prod(shape), dtype=np.uint16).reshape(shape)
    actual = resize_to_fit(source, 8, 8)
    expected = np.zeros((8, 8) + shape[2:], dtype=source.dtype)
    expected[2:6] = cv2.resize(source, (8, 4)).reshape((4, 8) + shape[2:])
    np.testing.assert_array_equal(actual, expected)
    assert actual.dtype == source.dtype


@pytest.mark.parametrize("shape", [(1, 32), (32, 1)])
def test_resize_to_fit_keeps_a_thin_frame_visible(shape):
    source = np.full(shape, 255, dtype=np.uint8)
    actual = resize_to_fit(source, 5, 5)
    expected = np.zeros((5, 5), dtype=np.uint8)
    if shape[0] == 1:
        expected[2, :] = 255
    else:
        expected[:, 2] = 255
    np.testing.assert_array_equal(actual, expected)
