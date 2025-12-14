from __future__ import annotations

import io

from PIL import Image

from app.utils.draw_boxes import draw_boxes


def test_draw_boxes_outputs_png_bytes() -> None:
    img = Image.new("RGB", (200, 200), color=(255, 255, 255))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    raw = buf.getvalue()

    out = draw_boxes(
        raw,
        boxes_with_labels=[
            {"bbox": {"x1": 10, "y1": 10, "x2": 120, "y2": 120}, "label": "station_1"}
        ],
    )

    assert isinstance(out, (bytes, bytearray))
    assert len(out) > 0


