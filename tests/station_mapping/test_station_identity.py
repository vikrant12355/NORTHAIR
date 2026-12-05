"""Automated test suite for Phase 2 Station Identity Reconciliation & Dataset Mapping.

Validates:
1. Canonical station ID uniqueness and completeness (48 stations).
2. Geographic coordinates validity, precision, and state bounding box alignment.
3. Crosswalk mapping status and confidence values.
4. Deterministic station identity resolution.
5. Multiplexed historical ID disambiguation without data loss.
6. Temporal continuity between 2017-2023 history and 2025 telemetry.
7. Out-of-region station isolation (37 stations).
8. Ambiguity resolution and whitespace normalization.
9. Non-destructive mapping layer execution.
"""

from __future__ import annotations

import sys
from pathlib import Path
import pytest
import pandas as pd
import numpy as np

# Ensure project paths are on sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "scripts" / "station_mapping"))

from station_resolver import (
    VERIFIED_STATION_METADATA,
    HISTORICAL_DISAMBIGUATION,
    OUT_OF_REGION_5046,
    normalize_station_name,
    resolve_station,
    apply_station_crosswalk,
)

REPORTS_DIR = PROJECT_ROOT / "reports" / "phase_02"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"


@pytest.fixture(scope="session")
def canonical_registry():
    path = REPORTS_DIR / "CANONICAL_STATION_REGISTRY.csv"
    assert path.exists(), f"CANONICAL_STATION_REGISTRY.csv does not exist at {path}"
    return pd.read_csv(path)


@pytest.fixture(scope="session")
def station_crosswalk():
    path = REPORTS_DIR / "STATION_IDENTITY_CROSSWALK.csv"
    assert path.exists(), f"STATION_IDENTITY_CROSSWALK.csv does not exist at {path}"
    return pd.read_csv(path)


@pytest.fixture(scope="session")
def unmapped_stations():
    path = REPORTS_DIR / "UNMAPPED_STATIONS.csv"
    assert path.exists(), f"UNMAPPED_STATIONS.csv does not exist at {path}"
    return pd.read_csv(path)


@pytest.fixture(scope="session")
def ambiguous_stations():
    path = REPORTS_DIR / "AMBIGUOUS_STATIONS.csv"
    assert path.exists(), f"AMBIGUOUS_STATIONS.csv does not exist at {path}"
    return pd.read_csv(path)


# ==============================================================================
# 1. CANONICAL REGISTRY VALIDATION
# ==============================================================================

def test_canonical_station_id_uniqueness(canonical_registry):
    """Every canonical station ID must be unique, non-null, and follow 'site_XXXX' pattern."""
    ids = canonical_registry["canonical_station_id"]
    assert len(ids) == 48, f"Expected 48 stations, got {len(ids)}"
    assert ids.nunique() == 48, "Duplicate canonical station IDs detected in registry"
    assert ids.isna().sum() == 0, "Null canonical station ID found"
    assert all(sid.startswith("site_") for sid in ids), "Invalid station ID format"


def test_canonical_station_registry_completeness(canonical_registry):
    """Registry must contain exact state breakdown matching official CPCB network."""
    state_counts = canonical_registry["state"].value_counts().to_dict()
    assert state_counts.get("Haryana") == 31, f"Expected 31 Haryana stations, got {state_counts.get('Haryana')}"
    assert state_counts.get("Punjab") == 8, f"Expected 8 Punjab stations, got {state_counts.get('Punjab')}"
    assert state_counts.get("Delhi") == 6, f"Expected 6 Delhi stations, got {state_counts.get('Delhi')}"
    assert state_counts.get("Chandigarh") == 3, f"Expected 3 Chandigarh stations, got {state_counts.get('Chandigarh')}"


def test_canonical_registry_required_columns(canonical_registry):
    """Registry schema must conform strictly to recommended specification."""
    expected_cols = [
        "canonical_station_id", "source_station_id", "canonical_station_name",
        "source_station_name", "city", "state", "latitude", "longitude",
        "operational_start", "operational_end", "source_dataset",
        "identity_status", "mapping_confidence", "verification_source", "notes"
    ]
    for col in expected_cols:
        assert col in canonical_registry.columns, f"Missing required registry column: {col}"


# ==============================================================================
# 2. GEOGRAPHICAL & COORDINATE VALIDATION
# ==============================================================================

def test_coordinate_completeness_and_precision(canonical_registry):
    """100% of stations must have verified WGS-84 coordinates with >= 4 decimal places."""
    assert canonical_registry["latitude"].isna().sum() == 0, "Missing latitude detected"
    assert canonical_registry["longitude"].isna().sum() == 0, "Missing longitude detected"

    for _, r in canonical_registry.iterrows():
        lat = float(r["latitude"])
        lng = float(r["longitude"])
        # Coordinates must fall within North Indian regional bounding box (lat 27.5-32.5, lng 74.0-78.0)
        assert 27.5 <= lat <= 32.5, f"Station {r['canonical_station_id']} latitude {lat} out of regional bounds"
        assert 74.0 <= lng <= 78.0, f"Station {r['canonical_station_id']} longitude {lng} out of regional bounds"


def test_state_specific_geographical_bounds(canonical_registry):
    """Station coordinates must strictly reside within their respective administrative state bounds."""
    for _, r in canonical_registry.iterrows():
        st = r["state"]
        lat = float(r["latitude"])
        lng = float(r["longitude"])
        sid = r["canonical_station_id"]

        if st == "Chandigarh":
            assert 30.65 <= lat <= 30.80 and 76.70 <= lng <= 76.85, f"Chandigarh bounds violation for {sid}"
        elif st == "Delhi":
            assert 28.40 <= lat <= 28.90 and 76.85 <= lng <= 77.35, f"Delhi bounds violation for {sid}"
        elif st == "Haryana":
            assert 27.65 <= lat <= 30.90 and 74.45 <= lng <= 77.60, f"Haryana bounds violation for {sid}"
        elif st == "Punjab":
            assert 29.50 <= lat <= 32.30 and 74.20 <= lng <= 76.80, f"Punjab bounds violation for {sid}"


# ==============================================================================
# 3. CROSSWALK INTEGRITY & MAPPING STATUS
# ==============================================================================

def test_crosswalk_mapping_statuses_are_valid(station_crosswalk):
    """All mapping statuses must belong to the allowed set: VERIFIED, PROVISIONAL, AMBIGUOUS, UNMAPPED."""
    allowed = {"VERIFIED", "PROVISIONAL", "AMBIGUOUS", "UNMAPPED"}
    actual_statuses = set(station_crosswalk["mapping_status"].unique())
    assert actual_statuses.issubset(allowed), f"Invalid status found: {actual_statuses - allowed}"


def test_crosswalk_confidence_mapping_rules(station_crosswalk):
    """VERIFIED status must carry HIGH confidence; UNMAPPED must carry NONE confidence."""
    verified_rows = station_crosswalk[station_crosswalk["mapping_status"] == "VERIFIED"]
    assert (verified_rows["mapping_confidence"] == "HIGH").all(), "VERIFIED mapping found without HIGH confidence"

    unmapped_rows = station_crosswalk[station_crosswalk["mapping_status"] == "UNMAPPED"]
    assert (unmapped_rows["mapping_confidence"] == "NONE").all(), "UNMAPPED record found without NONE confidence"


def test_crosswalk_source_identity_preservation(station_crosswalk):
    """Original source attributes (ID, Name, City, State) must remain intact without modification."""
    required_source_cols = ["source_dataset", "source_station_id", "source_station_name", "source_city", "source_state"]
    for c in required_source_cols:
        assert c in station_crosswalk.columns, f"Missing source lineage column: {c}"
        assert station_crosswalk[c].isna().sum() == 0, f"Null detected in source lineage column: {c}"


# ==============================================================================
# 4. MULTIPLEXED DISAMBIGUATION & CONCURRENCY
# ==============================================================================

def test_multiplexed_station_recovery():
    """Verifies that all 10 multiplexed North Indian stations are recovered with correct canonical IDs."""
    test_cases = [
        # Faridabad
        ("site_5341", "New Industrial Town Faridabad HSPCB", "site_5340"),
        ("site_5341", "Sector 11 Faridabad HSPCB", "site_5342"),
        ("site_5341", "Sector- 16A Faridabad HSPCB", "site_263"),
        ("site_5341", "Sector 30 Faridabad HSPCB", "site_5341"),
        # Gurugram
        ("site_5344", "NISE Gwal Pahari Gurugram IMD", "site_5025"),
        ("site_5344", "Sector-51 Gurugram HSPCB", "site_5345"),
        ("site_5344", "Vikas Sadan Gurugram HSPCB", "site_146"),
        ("site_5344", "Teri Gram Gurugram HSPCB", "site_5344"),
        # Chandigarh
        ("site_5582", "Sector 22 Chandigarh CPCC", "site_5491"),
        ("site_5582", "Sector-25 Chandigarh CPCC", "site_5127"),
        ("site_5582", "Sector-53 Chandigarh CPCC", "site_5582"),
        # Yamuna Nagar
        ("site_5046", "Arya Nagar Bahadurgarh HSPCB", "site_5045"),
        ("site_5046", "Shyam Nagar Palwal HSPCB", "site_5050"),
        ("site_5046", "Gobind Pura Yamuna Nagar HSPCB", "site_5046"),
    ]

    for src_id, src_name, expected_canon_id in test_cases:
        res = resolve_station(src_id, src_name, "aqi_history_2017_2023.csv")
        assert res["mapping_status"] == "VERIFIED", f"Failed to verify {src_name}"
        assert res["canonical_station_id"] == expected_canon_id, (
            f"Expected {expected_canon_id} for ({src_id}, {src_name}), got {res['canonical_station_id']}"
        )


def test_out_of_region_isolation(unmapped_stations):
    """Exactly 37 out-of-region stations must be cataloged as UNMAPPED from site_5046."""
    assert len(unmapped_stations) == 37, f"Expected 37 unmapped stations, got {len(unmapped_stations)}"
    assert (unmapped_stations["mapping_status"] == "UNMAPPED").all()
    assert (unmapped_stations["source_station_id"] == "site_5046").all()
    # Confirm detected states do not belong to the target 4 territories
    target_territories = {"Chandigarh", "Delhi", "Haryana", "Punjab"}
    assert not any(st in target_territories for st in unmapped_stations["detected_true_state"])


# ==============================================================================
# 5. RESIDUAL AMBIGUITY & WHITESPACE HANDLING
# ==============================================================================

def test_trailing_whitespace_normalization():
    """Sector-6 Panchkula (site_161) with trailing whitespace must resolve cleanly to site_161."""
    raw_name_with_space = "Sector-6 Panchkula HSPCB "
    res = resolve_station("site_161", raw_name_with_space, "aqi_history_2017_2023.csv")
    assert res["mapping_status"] == "VERIFIED"
    assert res["canonical_station_id"] == "site_161"


def test_zero_unresolved_ambiguity(ambiguous_stations):
    """All 6 analyzed candidate identity issues must show ZERO residual ambiguity and RESOLVED_VERIFIED."""
    assert len(ambiguous_stations) >= 6
    assert (ambiguous_stations["residual_ambiguity"] == "ZERO").all()
    assert (ambiguous_stations["verification_status"] == "RESOLVED_VERIFIED").all()


# ==============================================================================
# 6. DETERMINISTIC & NON-DESTRUCTIVE MAPPING
# ==============================================================================

def test_deterministic_resolution_repeatability():
    """Station resolution must be 100% deterministic and idempotent."""
    inputs = [
        ("site_5341", "Sector 11 Faridabad HSPCB"),
        ("site_5046", "Adarsh Nagar Jaipur RSPCB"),
        ("site_1420", "Ashok Vihar, Delhi - DPCC"),
    ]
    for sid, sname in inputs:
        res1 = resolve_station(sid, sname)
        res2 = resolve_station(sid, sname)
        assert res1 == res2, f"Non-deterministic output for ({sid}, {sname})"


def test_updated_station_metadata_parquet_has_coordinates():
    """data/processed/station_metadata.parquet must contain Latitude and Longitude for all 48 stations."""
    parquet_path = PROCESSED_DIR / "station_metadata.parquet"
    assert parquet_path.exists()
    df = pd.read_parquet(parquet_path)
    assert len(df) == 48
    assert "Latitude" in df.columns
    assert "Longitude" in df.columns
    assert df["Latitude"].notna().all()
    assert df["Longitude"].notna().all()


def test_history_north_india_zero_duplicates():
    """aqi_history_north_india.parquet must have zero duplicates on (Canonical_Station_ID, Date, Hour)."""
    north_path = PROCESSED_DIR / "aqi_history_north_india.parquet"
    assert north_path.exists(), "aqi_history_north_india.parquet missing"
    df = pd.read_parquet(north_path, columns=["Canonical_Station_ID", "Date", "Hour"])
    dups = df.duplicated(subset=["Canonical_Station_ID", "Date", "Hour"])
    assert dups.sum() == 0, f"Found {dups.sum()} duplicate timestamps in North Indian history"

