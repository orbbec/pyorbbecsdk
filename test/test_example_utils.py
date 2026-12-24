"""Check the OpenCV channel order without a camera."""

from unittest.mock import Mock

import numpy as np
import pytest
from pyorbbecsdk import OBFormat

from examples.utils import frame_to_bgr_image


@pytest.mark.parametrize("pixel_format", [OBFormat.BGR, OBFormat.RGB])
def test_frame_to_bgr_channel_order(pixel_format):
    bgr = np.array([[[10, 20, 30], [255, 0, 0]]], dtype=np.uint8)
    data = bgr if pixel_format == OBFormat.BGR else bgr[:, :, ::-1]
    frame = Mock()
    frame.get_width.return_value = 2
    frame.get_height.return_value = 1
    frame.get_format.return_value = pixel_format
    frame.get_data.return_value = data.flatten()

    np.testing.assert_array_equal(frame_to_bgr_image(frame), bgr)
