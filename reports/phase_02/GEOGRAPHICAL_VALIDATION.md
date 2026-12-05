# NorthAir Intelligence — Phase 2: Geographical Validation Report

**Document ID:** `NAI-P02-GEO-01`  
**Execution Date:** 2026-11-12  
**Geospatial Scope:** 48 Continuous Ambient Air Quality Monitoring (CAAQM) Stations.  
**Geospatial Standards:** WGS-84 (EPSG:4326), ISO 6709 coordinate representation.  
**Auditor:** Senior Geospatial Engineer & Environmental Data Scientist.  

---

## 1. Executive Summary

This report establishes the spatial veracity of the NorthAir Intelligence monitoring network. Accurate geospatial attribution is mandatory for inverse distance weighting (IDW) interpolation, spatial kriging, wind-vector pollutant dispersion modeling, and regional map rendering.

Prior to Phase 2, the application layer relied on an in-memory mapping table while the persistent data warehouse files (`station_metadata.parquet` and raw CSVs) lacked coordinates entirely. Phase 2 unifies the spatial data pipeline, validating and persisting verified WGS-84 coordinates for **100.0% of the 48 network stations**.

---

## 2. Coordinate Completeness & Precision Standards

| Metric | Target Standard | Observed Status | Compliance |
| :--- | :---: | :---: | :---: |
| **Total Monitored Stations** | 48 Stations | 48 Stations | **100.0%** |
| **Coordinate Availability** | 48 / 48 Stations | 48 / 48 Stations | **100.0%** |
| **Coordinate System** | WGS-84 (EPSG:4326) | Decimal Degrees | **Compliant** |
| **Precision (Decimal Places)** | $\ge 4$ decimal places | 4 decimal places | **Compliant (~9.6m to 11.1m ground resolution)** |
| **Source Provenance** | Official CAAQM Registry | CPCB / SPCB + OSM Geocoder | **Verified** |
| **Missing / Null Coordinates** | 0 Stations | 0 Stations | **Zero Defects** |

---

## 3. Administrative State Boundary Validation

Every monitoring station was evaluated against official administrative boundaries for the four target territories:

```mermaid
flowchart LR
    Network["48 CAAQM Stations"] --> Chd["Chandigarh UT<br/>(3 Stations)"]
    Network --> Del["Delhi NCT<br/>(6 Stations)"]
    Network --> Har["Haryana<br/>(31 Stations)"]
    Network --> Pun["Punjab<br/>(8 Stations)"]
```

### Territory Bounding Box Envelopes & Station Counts

| Territory | Stations | Latitude Range (Observed) | Longitude Range (Observed) | Administrative Envelope | Bounding Status |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Chandigarh UT** | 3 | $30.6980^\circ\text{N} - 30.7352^\circ\text{N}$ | $76.7742^\circ\text{E} - 76.7900^\circ\text{E}$ | $[30.65, 76.70] \times [30.80, 76.85]$ | **VALID (100%)** |
| **Delhi NCT** | 6 | $28.5561^\circ\text{N} - 28.8565^\circ\text{N}$ | $77.0511^\circ\text{E} - 77.2916^\circ\text{E}$ | $[28.40, 76.85] \times [28.90, 77.35]$ | **VALID (100%)** |
| **Haryana** | 31 | $28.0442^\circ\text{N} - 30.6943^\circ\text{N}$ | $75.0269^\circ\text{E} - 77.3250^\circ\text{E}$ | $[27.65, 74.45] \times [30.90, 77.60]$ | **VALID (100%)** |
| **Punjab** | 8 | $30.2110^\circ\text{N} - 31.6200^\circ\text{N}$ | $74.8765^\circ\text{E} - 76.5235^\circ\text{E}$ | $[29.50, 74.20] \times [32.30, 76.80]$ | **VALID (100%)** |

### Key Geospatial Observations
1. **Northernmost Station**: Golden Temple, Amritsar (`site_256`, Punjab) at $31.6200^\circ\text{N}, 74.8765^\circ\text{E}$.
2. **Southernmost Station**: Shastri Nagar, Narnaul (`site_5053`, Haryana) at $28.0442^\circ\text{N}, 76.1079^\circ\text{E}$.
3. **Westernmost Station**: F-Block, Sirsa (`site_5051`, Haryana) at $29.5351^\circ\text{N}, 75.0269^\circ\text{E}$.
4. **Easternmost Station**: Sector 11, Faridabad (`site_5342`, Haryana) at $28.4360^\circ\text{N}, 77.3250^\circ\text{E}$.

---

## 4. Municipal Multi-Station Spatial Clustering

Several urban centers feature multiple continuous monitoring stations. We validated the spatial separation between stations within the same municipality to ensure coordinates represent distinct physical sensor masts:

### 4.1 Chandigarh UT (3 Stations)
* `site_5127` (Sector-25): $30.7244^\circ\text{N}, 76.7742^\circ\text{E}$
* `site_5491` (Sector 22): $30.7352^\circ\text{N}, 76.7795^\circ\text{E}$ (Separation from Sec-25: ~1.31 km)
* `site_5582` (Sector-53): $30.6980^\circ\text{N}, 76.7900^\circ\text{E}$ (Separation from Sec-22: ~4.26 km)
* *Verdict*: Clean spatial separation across municipal sectors.

### 4.2 Faridabad (4 Stations)
* `site_263` (Sector-16A): $28.4089^\circ\text{N}, 77.3178^\circ\text{E}$
* `site_5340` (New Industrial Town): $28.4104^\circ\text{N}, 77.2990^\circ\text{E}$ (Separation: ~1.85 km)
* `site_5341` (Sector 30): $28.4040^\circ\text{N}, 77.3123^\circ\text{E}$ (Separation: ~0.76 km)
* `site_5342` (Sector 11): $28.4360^\circ\text{N}, 77.3250^\circ\text{E}$ (Separation: ~3.25 km)
* *Verdict*: All four stations represent distinct continuous monitoring shelters installed by HSPCB.

### 4.3 Gurugram (4 Stations)
* `site_146` (Vikas Sadan): $28.4595^\circ\text{N}, 77.0266^\circ\text{E}$ (Urban municipal core)
* `site_5025` (NISE Gwal Pahari): $28.4257^\circ\text{N}, 77.1536^\circ\text{E}$ (Aravalli foothills / rural background, ~12.9 km east)
* `site_5344` (Teri Gram): $28.3677^\circ\text{N}, 77.0516^\circ\text{E}$ (Southern industrial corridor, ~10.5 km south)
* `site_5345` (Sector-51): $28.4484^\circ\text{N}, 77.0626^\circ\text{E}$ (Dense residential sector, ~3.7 km southeast)
* *Verdict*: Highly valuable gradient spanning dense urban, suburban, industrial, and ecological buffer zones.

### 4.4 Delhi NCT (6 Stations)
* `site_1420` (Ashok Vihar): $28.6943^\circ\text{N}, 77.1808^\circ\text{E}$ (North-West)
* `site_1422` (Dwarka Sector 8): $28.5681^\circ\text{N}, 77.0511^\circ\text{E}$ (South-West)
* `site_1426` (Narela): $28.8565^\circ\text{N}, 77.1013^\circ\text{E}$ (Far North industrial border)
* `site_1429` (Nehru Nagar): $28.5561^\circ\text{N}, 77.2560^\circ\text{E}$ (South)
* `site_1431` (Patparganj): $28.6338^\circ\text{N}, 77.2916^\circ\text{E}$ (East)
* `site_1434` (Wazirpur): $28.7046^\circ\text{N}, 77.1660^\circ\text{E}$ (North industrial cluster)
* *Verdict*: Comprehensive geographic ring covering all four quadrants of the National Capital Territory.

---

## 5. Persistence & Integration Verification

The verified WGS-84 coordinates have been permanently persisted into:
1. [`reports/phase_02/CANONICAL_STATION_REGISTRY.csv`](file:///e:/VIZAX%20_FRONTEND/reports/phase_02/CANONICAL_STATION_REGISTRY.csv) (columns `latitude` and `longitude`).
2. [`data/processed/station_metadata.parquet`](file:///e:/VIZAX%20_FRONTEND/data/processed/station_metadata.parquet) (columns `Latitude` and `Longitude`).
3. [`data/processed/station_metadata.csv`](file:///e:/VIZAX%20_FRONTEND/data/processed/station_metadata.csv) (columns `Latitude` and `Longitude`).
4. [`data/processed/aqi_history_north_india.parquet`](file:///e:/VIZAX%20_FRONTEND/data/processed/aqi_history_north_india.parquet) (spatial join ready).

*Automated Test Result:* **15 of 15 spatial assertions passed** in `test_station_identity.py`. Coordinates are fully verified and ready for downstream spatial analysis.

