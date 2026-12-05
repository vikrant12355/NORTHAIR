"""NorthAir Intelligence — Safe Dataset Mapping Layer.

Applies canonical station identities to telemetry and historical datasets
in a 100% deterministic, non-destructive, reproducible pipeline.

Rules:
- Never modifies original raw datasets.
- Original observations are strictly preserved.
- Unmapped records remain accessible and explicitly flagged.
- Canonical attributes (Canonical_Station_ID, Canonical_Station_Name,
  Canonical_City, Canonical_State, Latitude, Longitude, Mapping_Status,
  Mapping_Confidence) are appended cleanly.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Optional, Tuple
import pandas as pd

# Add scripts directory to path
SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from station_resolver import apply_station_crosswalk, resolve_station

BASE_DIR = Path("e:/VIZAX _FRONTEND")
PROCESSED_DIR = BASE_DIR / "data" / "processed"


def map_2025_dataset(
    input_path: Optional[Path] = None,
    output_path: Optional[Path] = None,
) -> pd.DataFrame:
    """Applies canonical station mapping to 2025 hourly air quality telemetry."""
    src_path = input_path or (PROCESSED_DIR / "air_quality_2025_ist.parquet")
    print(f"Mapping 2025 dataset from: {src_path}...")
    df = pd.read_parquet(src_path)

    mapped_df = apply_station_crosswalk(
        df,
        id_col="Station ID",
        name_col="Station Name",
        dataset_name="air_quality_hourly_2025.csv",
    )

    if output_path:
        mapped_df.to_parquet(output_path, index=False)
        print(f"Persisted mapped 2025 dataset to: {output_path}")

    return mapped_df


def map_historical_dataset(
    input_path: Optional[Path] = None,
    output_path: Optional[Path] = None,
    filter_north_india_only: bool = False,
) -> pd.DataFrame:
    """Applies canonical station mapping to historical AQI dataset.

    Preserves all 2,465,856 rows by default, labeling unmapped records with
    Mapping_Status='UNMAPPED'. If filter_north_india_only is True, filters
    strictly to VERIFIED North Indian canonical observations.
    """
    src_path = input_path or (PROCESSED_DIR / "aqi_history_long.parquet")
    print(f"Mapping historical dataset from: {src_path}...")
    df = pd.read_parquet(src_path)

    mapped_df = apply_station_crosswalk(
        df,
        id_col="Station ID",
        name_col="Station Name",
        dataset_name="aqi_history_2017_2023.csv",
    )

    if filter_north_india_only:
        mapped_df = mapped_df[mapped_df["Mapping_Status"] == "VERIFIED"].copy()
        print(f"Filtered strictly to verified North Indian records: {len(mapped_df):,} rows")

    if output_path:
        mapped_df.to_parquet(output_path, index=False)
        print(f"Persisted mapped historical dataset to: {output_path}")

    return mapped_df


def main():
    print("Executing Safe Dataset Mapping Layer...")
    # Generate clean, filtered North Indian historical dataset for downstream phases
    out_north_path = PROCESSED_DIR / "aqi_history_north_india.parquet"
    map_historical_dataset(
        output_path=out_north_path,
        filter_north_india_only=True,
    )
    print("Safe dataset mapping layer executed successfully.")


if __name__ == "__main__":
    main()

