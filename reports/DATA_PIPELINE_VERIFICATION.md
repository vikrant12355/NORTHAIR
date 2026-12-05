# NorthAir Intelligence — Data Pipeline Verification Report

**Verification Date:** 2026-12-05  
**Script Executed:** `verify_data_pipeline.py` (run with `BypassSandbox: true` to read external `e:\VIZAX\data\raw\*.csv` alongside `e:\VIZAX _FRONTEND\data\processed\*.parquet`)

---

## 1. Raw-to-Processed Observation & Schema Parity

| Dataset | Raw Path & Size | Raw Shape | Processed Path & Size | Processed Shape | Parity Status |
| :--- | :--- | :---: | :--- | :---: | :---: |
| **Stations** | `e:\VIZAX\data\raw\stations.csv` (0.00 MB) | `48 × 4` | `data/processed/station_metadata.parquet` (0.01 MB) | `48 × 17` | **EXACT MATCH (48 stations, 48/48 WGS-84 coords)** |
| **2025 Hourly** | `e:\VIZAX\data\raw\air_quality_hourly_2025.csv` (56.98 MB) | `414,255 × 28` | `data/processed/air_quality_2025_ist.parquet` (7.70 MB) | `414,255 × 36` | **EXACT MATCH (414,255 rows)** |
| **History Wide→Long** | `e:\VIZAX\data\raw\aqi_history_2017_2023.csv` (14.70 MB) | `102,744 × 29` | `data/processed/aqi_history_long.parquet` (3.85 MB) | `2,465,856 × 7` | **EXACT MATCH (`102,744 × 24 = 2,465,856`; `2,291,589` valid AQI)** |
| **History North India** | Derived via Phase 2 crosswalk | — | `data/processed/aqi_history_north_india.parquet` (2.71 MB) | `1,753,416 × 15` | **VERIFIED (`1,623,643` valid AQI; 41 stations; 0 dups)** |

---

## 2. Timestamp, Duplicate, and Quality Flag Checks

* **UTC → IST Conversion:** Checked across all 414,255 rows (`Timestamp_IST - Timestamp`): `min = 19,800.0 s`, `max = 19,800.0 s` (exact `+05:30` across 100% of rows). IST range: `2025-01-01 05:30:00` to `2026-01-01 04:30:00`.
* **Duplicates:**
  * `air_quality_2025_ist.parquet`: `0` exact row duplicates, `0` `(Station ID, Timestamp_IST)` duplicates.
  * `aqi_history_north_india.parquet`: `0` `(Canonical_Station_ID, Date, Hour)` duplicates.
* **Quality Flags in `air_quality_2025_ist.parquet`:** `Flag_* columns = []` (**0 flags persisted**; `add_quality_flags()` in `coverage_and_quality.py` has not been executed onto the Parquet file).

---

## 3. Missingness & Anomaly Distributions (2025 Processed Parquet)

| Parameter | Valid Count | Missing % | Min | Max | Negatives | Censoring / Anomaly Count |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `PM2.5 (µg/m³)` | 218,917 | 47.15% | 0.01 | 999.99 | 0 | `11` obs `>= 999.0` |
| `PM10 (µg/m³)` | 214,875 | 48.13% | 0.06 | 1000.00 | 0 | `1` obs `>= 1000.0` |
| `NO2 (µg/m³)` | 215,266 | 48.04% | 0.01 | 497.13 | 0 | — |
| `SO2 (µg/m³)` | 196,791 | 52.50% | 0.01 | 198.22 | 0 | — |
| `CO (mg/m³)` | 207,093 | 50.01% | 0.00 | 10.00 | 0 | `10` obs `>= 10.0` |
| `Ozone (µg/m³)` | 208,311 | 49.71% | 0.01 | 495.40 | 0 | — |
| `AT (°C)` | 119,250 | **71.21%** | 0.16 | 48.35 | 0 | Severe missingness |
| `RH (%)` | 180,044 | 56.54% | 0.11 | 100.00 | 0 | — |
| `WS (m/s)` | 200,454 | 51.61% | 0.01 | 49.74 | 0 | — |
| `BP (mmHg)` | 77,287 | **81.34%** | 700.00 | 1069.30 | 0 | `73,952` obs `> 800.0` (hPa mislabeled as mmHg) |
| `VWS (m/s)` | 7,035 | **98.30%** | -4.10 | 17.28 | 5,950 | Valid sonic anemometer subsidence |
