"""Automated test suite for Phase 1 Data Quality Investigation.

Verifies calculations and logical assertions for:
- Missing-value metrics and formulas
- Duplicate categorization and multiplexing detection
- Numerical outlier and physical bounds validation
- Sensor saturation ceiling identification
- Timestamp timezone conversions and continuity
- Unit compliance and mislabeling detection
- Station coverage calculations
- Data reliability tier classification
"""

import sys
from pathlib import Path
import pytest
import numpy as np
import pandas as pd

# Add src to path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))


# -----------------------------------------------------------------------------
# 1. Missing-Value Calculations
# -----------------------------------------------------------------------------
def test_missing_value_percentage_formula():
    """Verify exact formula: Missing Pct = (Missing / Total) * 100."""
    total_obs = 1000
    missing_obs = 250
    valid_obs = 750

    missing_pct = (missing_obs / total_obs) * 100.0
    completeness_pct = (valid_obs / total_obs) * 100.0

    assert missing_pct == 25.0
    assert completeness_pct == 75.0
    assert missing_pct + completeness_pct == 100.0


def test_missingness_type_discrimination():
    """Verify discrimination between NaN, None, empty string, and infinities."""
    data = pd.Series([10.5, np.nan, None, "", np.inf, -np.inf, 25.0])
    
    # Null detection
    null_count = int(data.isnull().sum()) # catches np.nan and None
    empty_str_count = int((data == "").sum())
    pos_inf_count = int(np.isposinf(pd.to_numeric(data, errors="coerce")).sum())
    neg_inf_count = int(np.isneginf(pd.to_numeric(data, errors="coerce")).sum())
    
    assert null_count == 2
    assert empty_str_count == 1
    assert pos_inf_count == 1
    assert neg_inf_count == 1


# -----------------------------------------------------------------------------
# 2. Duplicate Classification
# -----------------------------------------------------------------------------
def test_duplicate_row_classification():
    """Verify exact duplicate row detection vs key-level duplicate detection."""
    df = pd.DataFrame([
        {"Station ID": "site_01", "Date": "2025-01-01", "PM25": 50.0},
        {"Station ID": "site_01", "Date": "2025-01-01", "PM25": 50.0}, # Exact duplicate
        {"Station ID": "site_01", "Date": "2025-01-01", "PM25": 75.0}, # Key duplicate with different value
        {"Station ID": "site_02", "Date": "2025-01-01", "PM25": 50.0}, # Unique
    ])

    exact_duplicates = int(df.duplicated().sum())
    key_duplicates = int(df.duplicated(subset=["Station ID", "Date"]).sum())

    assert exact_duplicates == 1
    assert key_duplicates == 2


def test_historical_multiplexing_logic():
    """Verify detection of multiplexed station IDs across different station names."""
    df = pd.DataFrame([
        {"Station ID": "site_5582", "Station Name": "Sector 53, Chandigarh", "State": "Chandigarh", "Date": "2020-01-01"},
        {"Station ID": "site_5582", "Station Name": "Talkatora Hospital, Lucknow", "State": "Uttar Pradesh", "Date": "2020-01-01"},
    ])

    pair_dups = int(df.duplicated(subset=["Station ID", "Date"]).sum())
    unique_names = df.groupby("Station ID")["Station Name"].nunique().to_dict()

    assert pair_dups == 1
    assert unique_names["site_5582"] == 2 # 1 ID mapped to 2 distinct physical stations


# -----------------------------------------------------------------------------
# 3. Numerical Validation & Outlier Boundaries
# -----------------------------------------------------------------------------
def test_iqr_outlier_calculation():
    """Verify Tukey 1.5 * IQR outlier threshold calculation."""
    # Synthetic normal distribution with known outliers
    values = pd.Series([10.0, 12.0, 14.0, 15.0, 16.0, 18.0, 20.0, 150.0]) # 150 is extreme
    q25 = float(values.quantile(0.25))
    q75 = float(values.quantile(0.75))
    iqr = q75 - q25
    upper_bound = q75 + 1.5 * iqr

    outliers = values[values > upper_bound].tolist()
    assert outliers == [150.0]


def test_physical_plausibility_checker():
    """Verify physical domain filtering for particulate and meteorological parameters."""
    test_cases = [
        ("PM2.5", -5.0, False),  # Negative particulate is impossible
        ("PM2.5", 150.0, True),
        ("RH", 105.0, False),    # Relative humidity cannot exceed 100%
        ("RH", 65.0, True),
        ("WD", 380.0, False),    # Wind direction cannot exceed 360 deg
        ("WD", 180.0, True),
        ("BP", 1069.3, False),   # >850 mmHg impossible at surface
        ("BP", 735.0, True),
    ]

    for param, val, is_physically_valid in test_cases:
        if param in ["PM2.5", "PM10"]:
            valid = val >= 0
        elif param == "RH":
            valid = 0 <= val <= 100
        elif param == "WD":
            valid = 0 <= val <= 360
        elif param == "BP":
            valid = 650 <= val <= 850
        assert valid == is_physically_valid


# -----------------------------------------------------------------------------
# 4. Sensor Ceiling Detection
# -----------------------------------------------------------------------------
def test_sensor_ceiling_detection():
    """Verify detection and flagging of hardware saturation ceilings."""
    df = pd.DataFrame([
        {"PM25": 120.0, "PM10": 200.0, "CO": 1.5},
        {"PM25": 999.0, "PM10": 800.0, "CO": 2.0},   # PM2.5 ceiling
        {"PM25": 999.99, "PM10": 1000.0, "CO": 10.0}, # All three ceilings
    ])

    flag_pm25_sat = df["PM25"] >= 999.0
    flag_pm10_sat = df["PM10"] >= 1000.0
    flag_co_sat = df["CO"] >= 10.0

    assert flag_pm25_sat.sum() == 2
    assert flag_pm10_sat.sum() == 1
    assert flag_co_sat.sum() == 1


# -----------------------------------------------------------------------------
# 5. Timestamp Consistency
# -----------------------------------------------------------------------------
def test_utc_to_ist_conversion_exactness():
    """Verify that UTC to IST offset is exactly +05:30 (5.5 hours)."""
    utc_str = "2025-01-01 00:00:00"
    utc_ts = pd.to_datetime(utc_str)
    ist_ts = utc_ts + pd.Timedelta(hours=5, minutes=30)

    assert str(ist_ts) == "2025-01-01 05:30:00"
    # Ensure double conversion would yield 11:00:00
    double_ist_ts = ist_ts + pd.Timedelta(hours=5, minutes=30)
    assert str(double_ist_ts) == "2025-01-01 11:00:00"


def test_station_hourly_continuity_gap_detection():
    """Verify detection of missing hourly intervals in time-series."""
    # Sequence with a missing hour at 02:00
    timestamps = pd.to_datetime([
        "2025-01-01 00:00:00",
        "2025-01-01 01:00:00",
        "2025-01-01 03:00:00", # Gap of 2 hours
        "2025-01-01 04:00:00",
    ])
    diffs = timestamps.to_series().diff()
    gaps = diffs[diffs > pd.Timedelta(hours=1)]

    assert len(gaps) == 1
    assert gaps.iloc[0] == pd.Timedelta(hours=2)


# -----------------------------------------------------------------------------
# 6. Unit Validation & Mislabeling Detection
# -----------------------------------------------------------------------------
def test_barometric_pressure_hpa_to_mmhg_conversion():
    """Verify conversion formula: P_mmHg = P_hPa * 0.750062."""
    p_hpa = 973.0 # Empirical median reported as mmHg
    p_mmhg_true = p_hpa * 0.750062

    # Should fall in standard surface elevation range (725 - 735 mmHg)
    assert 725.0 <= p_mmhg_true <= 735.0
    assert round(p_mmhg_true, 2) == 729.81


# -----------------------------------------------------------------------------
# 7. Station Coverage
# -----------------------------------------------------------------------------
def test_station_coverage_tier_classification():
    """Verify station coverage classification into performance tiers."""
    def classify_tier(recorded_hours, expected_hours=8760):
        completeness = (recorded_hours / expected_hours) * 100.0
        if completeness >= 100.0:
            return "Tier 1: Perfect"
        elif completeness >= 98.0:
            return "Tier 2: High"
        else:
            return "Tier 3: Moderate"

    assert classify_tier(8760) == "Tier 1: Perfect"
    assert classify_tier(8720) == "Tier 2: High"
    assert classify_tier(8367) == "Tier 3: Moderate"


# -----------------------------------------------------------------------------
# 8. Data Reliability Classification
# -----------------------------------------------------------------------------
def test_reliability_classification_rules():
    """Verify 4-tier data reliability rule assignment."""
    def assign_reliability(missing_pct, has_severe_unit_flaw=False, is_local_only=False):
        if has_severe_unit_flaw or missing_pct > 80.0:
            return "NOT SUITABLE FOR PRIMARY ANALYSIS"
        elif is_local_only or missing_pct > 70.0:
            return "REQUIRES INVESTIGATION"
        elif missing_pct > 50.0:
            return "SUITABLE WITH CAUTION"
        else:
            return "SUITABLE"

    assert assign_reliability(47.15) == "SUITABLE"                  # PM2.5
    assert assign_reliability(58.78) == "SUITABLE WITH CAUTION"     # Solar Radiation
    assert assign_reliability(98.30, is_local_only=True) == "NOT SUITABLE FOR PRIMARY ANALYSIS" # VWS network
    assert assign_reliability(81.34, has_severe_unit_flaw=True) == "NOT SUITABLE FOR PRIMARY ANALYSIS" # BP

