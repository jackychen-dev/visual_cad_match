from __future__ import annotations

import io
from typing import Any

from PIL import Image, ImageDraw


def draw_boxes(image_bytes: bytes, boxes_with_labels: list[dict[str, Any]]) -> bytes:
    """Draw bounding boxes and labels on an image.

    Args:
        image_bytes: Original image as bytes.
        boxes_with_labels: List of dicts of the form:
          {
            "bbox": {"x1": int, "y1": int, "x2": int, "y2": int},
            "label": str
          }

    Returns:
        PNG bytes of annotated image.
    """

    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    draw = ImageDraw.Draw(img)

    for item in boxes_with_labels:
        bbox = item.get("bbox") or {}
        label = str(item.get("label") or "")
        x1 = int(bbox.get("x1", 0))
        y1 = int(bbox.get("y1", 0))
        x2 = int(bbox.get("x2", 0))
        y2 = int(bbox.get("y2", 0))

        draw.rectangle([(x1, y1), (x2, y2)], outline=(255, 0, 0), width=3)
        if label:
            # Simple label background for readability
            text_bbox = draw.textbbox((x1, y1), label)
            pad = 4
            bg = [
                (text_bbox[0] - pad, text_bbox[1] - pad),
                (text_bbox[2] + pad, text_bbox[3] + pad),
            ]
            draw.rectangle(bg, fill=(255, 0, 0))
            draw.text((x1, y1), label, fill=(255, 255, 255))

    out = io.BytesIO()
    img.save(out, format="PNG")
    return out.getvalue()


