from __future__ import annotations

from pathlib import Path

import pandas as pd

from app.services.metadata_store import MetadataStore


def test_metadata_store_validates_required_columns(tmp_path: Path) -> None:
    # Missing required columns
    bad_df = pd.DataFrame([{"subassembly_id": "A", "component_id": "P1"}])
    bad_xlsx = tmp_path / "bad.xlsx"
    bad_df.to_excel(bad_xlsx, index=False)

    store = MetadataStore(excel_path=bad_xlsx)
    assert store.list_subassemblies() == []
    assert store.get_components("A") == []


def test_metadata_store_filters_by_subassembly_id(tmp_path: Path) -> None:
    df = pd.DataFrame(
        [
            {
                "subassembly_id": "station_1",
                "component_id": "PN-001",
                "component_name": "Bracket",
                "qty": 2,
                "description": "Mounting bracket",
                "category": "Hardware",
            },
            {
                "subassembly_id": "station_2",
                "component_id": "PN-002",
                "component_name": "Cover",
                "qty": 1,
            },
        ]
    )
    xlsx = tmp_path / "metadata.xlsx"
    df.to_excel(xlsx, index=False)

    store = MetadataStore(excel_path=xlsx)
    assert store.list_subassemblies() == ["station_1", "station_2"]

    comps = store.get_components("station_1")
    assert len(comps) == 1
    assert comps[0]["component_id"] == "PN-001"


