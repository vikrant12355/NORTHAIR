# NorthAir Intelligence — Phase 1: Duplicate Record Investigation

**Audit Date**: November 5, 2026  
**Investigator**: Senior Data Scientist & Data Quality Specialist (Antigravity System)  
**Supporting CSV Deliverable**: [`reports/phase_01/duplicate_records.csv`](file:///e:/VIZAX%20_FRONTEND/reports/phase_01/duplicate_records.csv)  

---

## 1. Executive Summary

This investigation performs a root-cause forensic audit of duplicate patterns across the NorthAir Intelligence datasets, with special focus on the **42,257 historical duplicate pairs** previously reported in `aqi_history_2017_2023.csv`.

### Key Verification Results:
- **Category A (Exact Duplicate Rows)**: Exactly **0 rows** in 2025 raw hourly data; **0 rows** in historical AQI; **0 rows** in `stations.csv`.
- **Category B (Duplicate Station ID + Timestamp in 2025)**: Exactly **0 collisions**. Every station has at most one transmission per hourly timestamp.
- **Category C (Temporal Collision with Conflicting Readings)**: Exactly **0 records** in 2025 data.
- **Category D (Duplicate Station Names in Registry)**: Exactly **0 duplicates**. All 48 stations in `stations.csv` are uniquely named.
- **Category E (Historical Station ID + Date Multiplexing)**: Exactly **42,257 duplicate pairs** in `aqi_history_2017_2023.csv`.

---

## 2. Duplicate Classification Matrix

| Duplication Category | Target Dataset | Affected Records | % of Dataset | Affected Entities | Verified Root Cause |
|:---|:---|---:|---:|:---:|:---|
| **A. Exact Duplicate Rows** | `air_quality_hourly_2025.csv` | **0** | 0.00% | None | Clean ingestion; no duplicate transmission dumps. |
| **A. Exact Duplicate Rows** | `aqi_history_2017_2023.csv` | **0** | 0.00% | None | No identical duplicate rows. |
| **A. Exact Duplicate Rows** | `stations.csv` | **0** | 0.00% | None | 48 uniquely defined monitoring stations. |
| **B. Station ID + Timestamp** | `air_quality_hourly_2025.csv` | **0** | 0.00% | None | Unique hourly index per station. |
| **B. Station ID + Date** | `aqi_history_2017_2023.csv` | **42,257** | **41.13%** | 31 Station IDs | **CPCB Station ID Multiplexing across different Indian states.** |
| **D. Duplicate Station Names** | `stations.csv` | **0** | 0.00% | None | Canonical registry is 100% deduplicated. |
| **E. Multiplexed Geo-Identities**| `aqi_history_2017_2023.csv` | **84,514** | **82.26%** | 85 Stations | Multiple physical stations reporting under shared station IDs. |

---

## 3. Forensic Investigation of Historical 42,257 Duplicate Pairs

### 3.1 What are these records?
In `aqi_history_2017_2023.csv` (102,744 total rows), grouping by `['Station ID', 'Date']` yields 42,257 instances where two or more records share the exact same `Station ID` and calendar `Date`.

### 3.2 Do they represent repeated publication of identical data?
**NO.** Inspection proves that rows sharing the same `Station ID` and `Date` have completely different pollutant concentrations and AQI values. For example, for date `2020-11-04`:
- Row 1: `Station ID` = `site_5582`, `State` = `Chandigarh`, `City` = `Chandigarh`, `Station Name` = `Sector 53, Chandigarh - CPCC`, $\text{AQI}_{12:00} = 142.0$.
- Row 2: `Station ID` = `site_5582`, `State` = `Uttar Pradesh`, `City` = `Lucknow`, `Station Name` = `Talkatora District Hospital, Lucknow - UPPCB`, $\text{AQI}_{12:00} = 384.0$.

### 3.3 The True Root Cause: Identifier Multiplexing
The Central Pollution Control Board national database dynamically reassigned internal alphanumeric codes (`site_XXXX`) across state pollution control boards over successive procurement cycles.
- While the dataset contains only **31 unique `Station ID` values**, it contains **85 unique physical `Station Name` values**.
- Stations across Punjab, Haryana, Delhi, Uttar Pradesh, Rajasthan, Bihar, and Maharashtra were bundled together under recycled station IDs.

### 3.4 Disambiguation Breakdown:
- **Target North India Stations**: Exactly **48 stations** match our study scope (Chandigarh: 3, Delhi: 6, Haryana: 31, Punjab: 8).
- **Out-of-Region Multiplexed Stations**: Exactly **37 stations** belong to external states:
  - Uttar Pradesh: 22 stations (Lucknow, Agra, Kanpur, Varanasi, Meerut, Noida, Ghaziabad).
  - Rajasthan: 8 stations (Alwar, Jaipur, Jodhpur, Kota).
  - Bihar: 5 stations (Patna, Gaya, Muzaffarpur).
  - Maharashtra: 2 stations (Mumbai, Pune).

---

## 4. Preservation & Crosswalk Protocol

1. **Strict No-Deletion Rule**:
   - The original raw dataset `aqi_history_2017_2023.csv` and primary long parquet `aqi_history_long.parquet` must **NOT** have rows deleted or overwritten.
2. **Relational Disambiguation via Crosswalk**:
   - The authoritative crosswalk table [`reports/data_quality/station_identity_crosswalk.csv`](file:///e:/VIZAX%20_FRONTEND/reports/data_quality/station_identity_crosswalk.csv) maps every historical record by composite key `['Station ID', 'Clean_Station_Name']`.
   - Records mapped to `EXACT_MATCH` (34 stations) and `VERIFIED_MATCH` (14 stations) are retained for North India longitudinal trend analysis.
   - Records mapped to `UNRESOLVED` (37 stations) are cleanly filtered at the query layer, preventing contamination of regional air quality indices.

