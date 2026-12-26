"""Exercise the save example without opening a camera."""

import importlib
import sys
from unittest.mock import Mock, patch

import cv2
import numpy as np
import pytest


@pytest.fixture
def example(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    with patch.object(sys, "path", sys.path.copy()):
        return importlib.import_module("examples.advanced.03_save_image_to_disk")


@pytest.mark.parametrize("kind", ["color", "depth"])
def test_failed_write_does_not_report_success(example, monkeypatch, capsys, kind):
    frame = Mock()
    frame.get_width.return_value = 4
    frame.get_height.return_value = 3
    frame.get_timestamp.return_value = 10
    frame.get_data.return_value = np.ones((3, 4), dtype=np.uint16)
    frame.get_depth_scale.return_value = 1.0
    frame.get_format.return_value = example.OBFormat.Y16
    image = np.zeros((3, 4, 3), dtype=np.uint8)
    monkeypatch.setattr(example, "frame_to_bgr_image", lambda _: image)
    monkeypatch.setattr(cv2, "imwrite", lambda *args: False)

    with pytest.raises(OSError, match=f"{kind}_4x3_1_10.png"):
        getattr(example, f"save_{kind}_frame")(frame, 1)
    assert "saved" not in capsys.readouterr().out.lower()


def test_interrupt_during_warmup_stops_pipeline(example, monkeypatch):
    context = Mock()
    context.query_devices.return_value.get_count.return_value = 1
    pipeline = Mock()
    pipeline.wait_for_frames.side_effect = KeyboardInterrupt
    monkeypatch.setattr(example, "Context", lambda: context)
    monkeypatch.setattr(example, "Pipeline", lambda: pipeline)
    monkeypatch.setattr(example, "Config", Mock())

    try:
        example.main()
    except KeyboardInterrupt:
        pass
    pipeline.stop.assert_called_once_with()
