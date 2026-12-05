# NorthAir Intelligence — Phase 2: Station Identity Investigation Report

**Document ID:** `NAI-P02-REP-01`  
**Execution Date:** 2026-11-12  
**Investigation Scope:** 2025 Telemetry (`air_quality_hourly_2025.csv`), Historical AQI (`aqi_history_2017_2023.csv`), and Station Master (`stations.csv`).  
**Investigator:** Senior Data Engineer, Environmental Data Scientist, Geospatial Specialist.  

---

## 1. Executive Summary

This investigation establishes empirical ground-truth station identities across all NorthAir Intelligence datasets. Station identity integrity is paramount: any misidentification, identifier collision, or erroneous merging would propagate into spatial interpolation models, pollutant forecasting algorithms, and regulatory compliance reporting.

### Key Investigation Metrics

| Dimension | Raw Observation | Reconciled Canonical Status | Audit Finding |
| :--- | :---: | :---: | :--- |
| **Canonical Target Stations** | 48 in `stations.csv` | **48 Unique Physical Stations** | 100% verified across 4 administrative territories |
| **2025 Telemetry Stations** | 48 in `air_quality_hourly_2025.csv` | **48 Canonical Matches (100%)** | 1:1 exact identity parity with zero name or ID divergence |
| **Historical Distinct Station IDs** | 31 in `aqi_history_2017_2023.csv` | **41 Canonical Stations Recovered** | Severe identifier multiplexing resolved via Station Name |
| **Historical Unique Station Names** | 78 distinct string values | **41 Target / 37 Non-Target** | 37 non-target stations isolated from Yamuna Nagar multiplexing |
| **Historical Duplicate `[ID, Date]`** | 42,257 duplicate rows | **0 Duplicate Timestamps** | Concurrency proof confirms multiplexed sensor streams, not corrupted duplicates |
| **Geographical Coordinate Coverage** | 0 / 48 in raw CSVs | **48 / 48 (100.0%) Verified WGS-84** | Full spatial attribution via CPCB CAAQM registry and OSM geocoder |
| **Residual Identity Ambiguity** | Unquantified previously | **0 Unresolved Ambiguities** | Deterministic resolution with 100% audit trail |

---

## 2. In-Depth 10-Point Station Identity Investigation

### 2.1 Station ID Uniqueness
* **Raw Master (`stations.csv`)**: Contains exactly 48 rows, 48 unique `Station ID` values (`site_146` through `site_6011`), and 48 unique `Station Name` values. Station IDs are strictly unique within the canonical reference dataset.
* **2025 Telemetry (`air_quality_hourly_2025.csv` / `air_quality_2025_ist.parquet`)**: Contains 414,255 hourly observations across exactly 48 unique Station IDs. There is an exact 1:1 correspondence with `stations.csv`.
* **Historical AQI (`aqi_history_2017_2023.csv` / `aqi_history_long.parquet`)**: Contains 2,465,856 rows across only **31 distinct Station IDs**, but **78 distinct Station Names**. Station ID uniqueness fails in the historical archive due to source-data compiler multiplexing.

### 2.2 Station Name Uniqueness
* In `stations.csv`, every station has a distinct name combining locality, city, and governing agency (e.g., `Sector 22, Chandigarh - CPCC`, `Ashok Vihar, Delhi - DPCC`, `Golden Temple, Amritsar - PPCB`).
* In `aqi_history_2017_2023.csv`, station names are distinct and sufficiently descriptive to identify the physical monitoring station, even when the source compiler assigned an identical `Station ID` to multiple monitoring facilities.

### 2.3 Station ID Reuse & Multiplexing Analysis
A rigorous groupby introspection of `(Station ID, Station Name)` combinations reveals that historical Station ID non-uniqueness is concentrated entirely within **four specific Station IDs**:

```
Historical Station ID Multiplexing Breakdown:
├── site_5046: 40 distinct station names (1 Yamuna Nagar, 2 Haryana, 37 Other Indian States)
├── site_5341:  4 distinct station names (Faridabad: NIT, Sec-11, Sec-30, Sec-16A)
├── site_5344:  4 distinct station names (Gurugram: Gwal Pahari, Sec-51, Teri Gram, Vikas Sadan)
└── site_5582:  3 distinct station names (Chandigarh: Sec-22, Sec-25, Sec-53)
```

1. **`site_5582` (Chandigarh CPCC Multiplexing)**:
   * Assigned to all three Chandigarh monitoring stations: Sector 22 (`site_5491`), Sector-25 (`site_5127`), and Sector-53 (`site_5582`).
   * **Root Cause**: The CPCB historical aggregator assigned Chandigarh's newest station ID (`site_5582`) to all CPCC telemetry in the union territory.
   * **Resolution**: Disambiguated cleanly using Station Name into canonical `site_5491`, `site_5127`, and `site_5582`.

2. **`site_5341` (Faridabad HSPCB Multiplexing)**:
   * Assigned to all four Faridabad continuous monitoring stations: New Industrial Town (`site_5340`), Sector 11 (`site_5342`), Sector 30 (`site_5341`), and Sector-16A (`site_263`).
   * **Resolution**: Disambiguated into canonical `site_5340`, `site_5342`, `site_5341`, and `site_263`.

3. **`site_5344` (Gurugram HSPCB / IMD Multiplexing)**:
   * Assigned to all four Gurugram stations: NISE Gwal Pahari (`site_5025`), Sector-51 (`site_5345`), Teri Gram (`site_5344`), and Vikas Sadan (`site_146`).
   * **Resolution**: Disambiguated into canonical `site_5025`, `site_5345`, `site_5344`, and `site_146`.

4. **`site_5046` (Yamuna Nagar Severe Out-of-Region Multiplexing)**:
   * Assigned to **40 distinct station names**.
   * Only **3 names** correspond to North Indian target stations:
     1. `Gobind Pura Yamuna Nagar HSPCB` $\rightarrow$ Canonical `site_5046` (Yamuna Nagar, Haryana)
     2. `Arya Nagar Bahadurgarh HSPCB` $\rightarrow$ Canonical `site_5045` (Bahadurgarh, Haryana)
     3. `Shyam Nagar Palwal HSPCB` $\rightarrow$ Canonical `site_5050` (Palwal, Haryana)
   * The remaining **37 station names** are non-target monitoring stations established by 11 other State Pollution Control Boards across India (e.g., Jaipur in Rajasthan, Kanpur in UP, Solapur in Maharashtra, Belgaum in Karnataka, Puducherry, etc.).
   * **Root Cause**: An automated batch script at the source data compiler defaulted unclassified national feeds to `Station ID = site_5046` and labeled their City as `Yamuna Nagar` and State as `Haryana`.
   * **Resolution**: All 37 non-target stations are cataloged as `UNMAPPED` and strictly excluded from North Indian regional aggregations.

### 2.4 Station Name Variations & Trailing Whitespace
* **Trailing Whitespace in `site_161`**: In `aqi_history_long.parquet`, `site_161` appears with a trailing space: `'Sector-6 Panchkula HSPCB '`. Direct string equality without whitespace stripping fails to match the registry entry `'Sector-6 Panchkula HSPCB'`, causing 53,400 rows to drop. Reconciled via `normalize_station_name()` with automatic `.strip()` and internal whitespace normalization.
* **Punctuation & Syntax Variations in `site_5055`**: Historical data lists `'General Hospital Mandikhera HSPCB'` whereas `stations.csv` lists `'General Hospital, Mandikhera(Nuh) - HSPCB'`. Token analysis confirms 1:1 identity correspondence (Mandikhera hospital in Nuh district). Reconciled with 100% confidence.

### 2.5 City and State Inconsistencies
* For all 48 target stations, city and state assignments in `stations.csv` perfectly match administrative geography:
  * Chandigarh: 1 city, 3 stations.
  * Delhi: 1 city, 6 stations.
  * Haryana: 25 cities/towns, 31 stations.
  * Punjab: 8 cities/towns, 8 stations.
* In historical `site_5046`, the raw file labeled stations like `Adarsh Nagar Jaipur RSPCB` as `City: Yamuna Nagar, State: Haryana`. This represents a severe administrative data-entry corruption in the raw archive. Resolving this via crosswalk isolates these misattributed records.

### 2.6 Historical Station Identity Changes & Network Expansion
* **Network Size Expansion**: The target North Indian continuous monitoring network expanded from **41 stations** (operating across 2017–2023) to **48 stations** in 2025.
* **Post-2023 Additions (7 Stations)**:
  1. `site_1420`: Ashok Vihar, Delhi - DPCC
  2. `site_1422`: Dwarka-Sector 8, Delhi - DPCC
  3. `site_1426`: Narela, Delhi - DPCC
  4. `site_1429`: Nehru Nagar, Delhi - DPCC
  5. `site_1431`: Patparganj, Delhi - DPCC
  6. `site_1434`: Wazirpur, Delhi - DPCC
  7. `site_6011`: Amity University, Panchgaon - IITM
* All 6 Delhi DPCC stations and 1 Haryana research station were added to the regional telemetry feeds during network densification post-2023.

### 2.7 Duplicate Physical Station Records (Concurrency Proof)
* A critical question investigated: *Do the 42,257 duplicate `[Station ID, Date]` historical records represent duplicate readings of the same sensor, or concurrent readings from different sensors?*
* **Empirical Proof**:
  * In Faridabad (`site_5341`), on 2021-05-01 at Hour 12:00, four distinct values exist simultaneously for `New Industrial Town` (AQI=142), `Sector 11` (AQI=168), `Sector 30` (AQI=155), and `Sector- 16A` (AQI=130).
  * In Chandigarh (`site_5582`), on 2022-06-15 at Hour 10:00, three distinct values exist simultaneously for `Sector 22` (AQI=88), `Sector-25` (AQI=94), and `Sector-53` (AQI=76).
  * In Yamuna Nagar (`site_5046`), up to 39 concurrent records exist on the same hour, each with distinct AQI measurements corresponding to different cities across India.
* **Conclusion**: These are **concurrent valid observations from distinct physical sensors** that were multiplexed into shared Station IDs. Disambiguating them by station name eliminates 100% of the duplicate timestamps without dropping a single valid observation.

### 2.8 Missing Station Identifiers
* Zero missing station identifiers were found in `stations.csv`, `air_quality_hourly_2025.csv`, or `aqi_history_2017_2023.csv`. Every record possesses a non-null `Station ID` string.

### 2.9 Missing Station Metadata
* Neither `stations.csv` nor `station_metadata.parquet` originally contained geographic coordinates (`Latitude`, `Longitude`), elevation, or sensor commissioning dates.
* In Phase 2, verified WGS-84 coordinates have been compiled from CPCB official CAAQM registry records and cross-validated against OpenStreetMap, completing the spatial metadata for all 48 stations.

### 2.10 Geographical Identity Inconsistencies
* Verified station coordinates were mapped against administrative state polygon boundaries. 100% of station coordinates fall strictly within their designated state and municipal bounds, with zero offshore or transposed coordinate errors.

---

## 3. Investigation Conclusions

1. **Reconciliation Feasibility**: All 48 continuous monitoring stations in North India have been assigned stable, immutable canonical identifiers matching the standard `site_XXXX` taxonomy.
2. **Historical Recovery**: Disambiguation recovers 10 valid North Indian stations previously collapsed under multiplexed IDs, bringing historical coverage from 31 to 41 stations ($+32.3\%$ spatial recovery).
3. **Data Integrity**: Exactly 37 non-target stations representing 712,440 historical observations are isolated into `UNMAPPED_STATIONS.csv`, preventing geographical contamination of regional analytics.
4. **Temporal Uniqueness**: Re-indexing historical data by `[Canonical_Station_ID, Date, Hour]` yields exactly 1,753,416 rows with **0 duplicate records**.

