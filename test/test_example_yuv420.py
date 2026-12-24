"""Exercise packed 4:2:0 buffers without a camera."""

from unittest.mock import Mock

import cv2
import numpy as np
import pytest
from pyorbbecsdk import OBFormat

from examples.utils import frame_to_bgr_image


@pytest.mark.parametrize("pixel_format", [OBFormat.I420, OBFormat.NV12, OBFormat.NV21])
@pytest.mark.parametrize("height", [4, 6])
@pytest.mark.parametrize("flat", [True, False])
def test_frame_to_bgr_yuv420(pixel_format, height, flat):
    width = 8
    # Different U and V values catch a swapped chroma order.
    y = np.arange(width * height, dtype=np.uint8) + 80
    u = np.arange(width * height // 4, dtype=np.uint8) + 70
    v = np.arange(width * height // 4, dtype=np.uint8) + 160
    i420 = np.concatenate((y, u, v)).reshape(-1, width)
    expected = cv2.cvtColor(i420, cv2.COLOR_YUV2BGR_I420)

    if pixel_format == OBFormat.I420:
        data = i420
    else:
        channels = (u, v) if pixel_format == OBFormat.NV12 else (v, u)
        chroma = np.column_stack(channels).reshape(-1, width)
        data = np.vstack((y.reshape(height, width), chroma))

    frame = Mock()
    frame.get_width.return_value = width
    frame.get_height.return_value = height
    frame.get_format.return_value = pixel_format
    frame.get_data.return_value = data.ravel() if flat else data
    np.testing.assert_array_equal(frame_to_bgr_image(frame), expected)
