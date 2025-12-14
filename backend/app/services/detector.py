from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Detector:
    """Template for a detector.

    TODO: Add a real detector that outputs bounding boxes per subassembly.
    """

    def detect(self, image_bytes: bytes) -> list[dict]:
        """Return placeholder detections.

        Expected dict shape:
          {
            "subassembly_id": str,
            "score": float,
            "bbox": {"x1": int, "y1": int, "x2": int, "y2": int}
          }
        """

        # TODO: implement real object detection
        return []


