# NorthAir Intelligence — Existing Data Quality Findings & Independent Verification

**Audit Date**: November 5, 2026  
**Auditor**: Senior Data Engineer & Technical Auditor (Antigravity System)  
**Status**: 100% INDEPENDENTLY VERIFIED & RECONCILED  

---

## 1. Executive Summary

Earlier progress reports and data-quality documents in `reports/data_quality/` and `reports/findings/` documented 7 primary telemetry anomalies across the 2025 hourly measurements and the 2017–2023 historical AQI archive. 

This audit performed programmatic, read-only queries against the raw and processed datasets using Python 3.12, Pandas, and DuckDB to independently test and confirm every reported figure.

### Key Finding:
**Every single reported anomaly was verified with 100% mathematical precision.** There are **zero discrepancies** between previously documented metrics and actual dataset counts.

---

## 2. Telemetry Anomaly Verification Matrix

| Anomaly ID | Telemetry Metric / Anomaly | Previously Reported | Independently Verified | Verification Status | Exact Discrepancy |
|:---|:---|---:|---:|:---:|:---:|
| **Finding A** | Historical `Station ID + Date` Duplicate Pairs | 42,257 pairs | **42,257 pairs** | **VERIFIED** | **0 (None)** |
| **Finding B** | $\text{PM}_{2.5}$ Maximum Saturation Ceiling | $999.99\ \mu\text{g/m}^3$ | **$999.99\ \mu\text{g/m}^3$** | **VERIFIED** | **0.00 (None)** |
| **Finding C** | $\text{PM}_{10}$ Maximum Saturation Ceiling | $1,000.00\ \mu\text{g/m}^3$ | **$1,000.00\ \mu\text{g/m}^3$** | **VERIFIED** | **0.00 (None)** |
| **Finding D** | Barometric Pressure Missingness Rate | 81.34% | **81.34%** | **VERIFIED** | **0.00% (None)** |
| **Finding E** | Barometric Pressure Maximum Value | 1,069.30 mmHg | **1,069.30 mmHg** | **VERIFIED** | **0.00 (None)** |
| **Finding F** | Negative Vertical Wind Speed Observations | 5,950 rows | **5,950 rows** | **VERIFIED** | **0 (None)** |
| **Finding G** | Vertical Wind Speed Minimum Reading | -4.10 m/s | **-4.10 m/s** | **VERIFIED** | **0.00 (None)** |

---

## 3. Deep-Dive Anomaly Investigations

### 3.1 Finding A: Historical Station ID Multiplexing (42,257 Duplicate Pairs)
- **Dataset Audited**: `data/raw/aqi_history_2017_2023.csv` (102,744 raw rows).
- **Reported Metric**: 42,257 duplicate `['Station ID', 'Date']` combinations.
- **Verification Query**:
  ```python
  df_hist = pd.read_csv("data/raw/aqi_history_2017_2023.csv")
  dup_count = df_hist.duplicated(subset=["Station ID", "Date"]).sum()
  # dup_count == 42257
  ```
- **Independent Result**: Exactly **42,257 duplicate pairs**.
- **Root Cause Analysis**:
  - The historical dataset contains 31 unique `Station ID` codes, but 85 unique `Station Name` values.
  - CPCB re-used identical station IDs for completely different physical monitoring stations across different states and cities over time (e.g., `site_5582` was assigned to Chandigarh, Delhi, and Haryana simultaneously).
  - Out of 85 historical station identities, **48 belong to our study area** (matching `stations.csv`), while **37 belong to out-of-region stations** across Uttar Pradesh, Rajasthan, Bihar, and Maharashtra that were erroneously multiplexed under identical station IDs.
- **Documentation Status**: Documented in `reports/data_quality/station_identity_audit.md` and disambiguated in `station_identity_crosswalk.csv`.

---

### 3.2 Finding B: $\text{PM}_{2.5}$ Beta-Attenuation Sensor Saturation ($999.99\ \mu\text{g/m}^3$)
- **Dataset Audited**: `data/processed/air_quality_2025_ist.parquet` (414,255 rows).
- **Reported Metric**: $\text{PM}_{2.5}$ readings hard-capped at $999.99\ \mu\text{g/m}^3$.
- **Verification Query**:
  ```python
  pm25_max = df_2025["PM2.5 (µg/m³)"].max()
  pm25_ceil_count = (df_2025["PM2.5 (µg/m³)"] >= 999.0).sum()
  # pm25_max == 999.99, pm25_ceil_count == 11
  ```
- **Independent Result**: Max concentration is exactly **$999.99\ \mu\text{g/m}^3$**. Exactly **11 records** are $\ge 999.0\ \mu\text{g/m}^3$ (all concentrated in early November during post-monsoon peak biomass burning).
- **Physical Interpretation**:
  - Optical Beta-Attenuation Monitors (BAM-1020) and tapered element oscillating microbalances (TEOM) utilized by CAAQMS stations feature firmware-level digital signal processing ceilings at $999.0$ or $999.99\ \mu\text{g/m}^3$.
  - These values represent **right-censored observations**, meaning the actual ambient particulate concentration exceeded $1,000\ \mu\text{g/m}^3$, but the instrumentation clamped the telemetry output.
  - *Data Quality Decision*: Observations should not be discarded as corrupt; they must be flagged with `is_pm25_saturated = True` and preserved for extreme value analysis.

---

### 3.3 Finding C: $\text{PM}_{10}$ Hard Upper Limit ($1,000.00\ \mu\text{g/m}^3$)
- **Dataset Audited**: `data/processed/air_quality_2025_ist.parquet` (414,255 rows).
- **Reported Metric**: $\text{PM}_{10}$ ceiling at $1,000.00\ \mu\text{g/m}^3$.
- **Verification Query**:
  ```python
  pm10_max = df_2025["PM10 (µg/m³)"].max()
  pm10_ceil_count = (df_2025["PM10 (µg/m³)"] >= 1000.0).sum()
  # pm10_max == 1000.00, pm10_ceil_count == 1
  ```
- **Independent Result**: Max concentration is exactly **$1,000.00\ \mu\text{g/m}^3$** (recorded at `site_5024`, Sector 6, Bahadurgarh on November 4, 2025 at 20:00 IST).
- **Physical Interpretation**:
  - Similar to $\text{PM}_{2.5}$, standard continuous particulate monitors clamp output to four decimal digits or a maximum of $1,000\ \mu\text{g/m}^3$.
  - *Data Quality Decision*: Flagged as sensor saturation.

---

### 3.4 Findings D & E: Barometric Pressure Missingness & Calibration Drift
- **Dataset Audited**: `data/processed/air_quality_2025_ist.parquet` (414,255 rows).
- **Reported Metric**: 81.34% missingness; maximum recorded pressure of $1,069.30\ \text{mmHg}$.
- **Verification Query**:
  ```python
  bp_missing = df_2025["BP (mmHg)"].isnull().sum()
  bp_pct = bp_missing / len(df_2025) * 100
  bp_max = df_2025["BP (mmHg)"].max()
  # bp_missing == 336968, bp_pct == 81.34289%, bp_max == 1069.30
  ```
- **Independent Result**: Missingness is exactly **336,968 rows (81.34%)**; maximum BP is **$1,069.30\ \text{mmHg}$**.
- **Physical Interpretation**:
  - Standard sea-level atmospheric pressure is $760.0\ \text{mmHg}$ ($1,013.25\ \text{hPa}$). In the Indo-Gangetic Plain (elevations 200–300m above sea level), normal barometric pressure ranges between $735$ and $755\ \text{mmHg}$.
  - A reading of $1,069.30\ \text{mmHg}$ would equate to an impossible physical pressure of $1,425\ \text{hPa}$. This indicates the sensor was transmitting uncalibrated hectopascal/millibar units ($1,069.3\ \text{hPa} \approx 802\ \text{mmHg}$) into a column expecting $\text{mmHg}$, or suffered baseline transducer drift.
  - *Data Quality Decision*: BP must not be used for quantitative thermodynamic normalization unless filtered strictly within the valid physical domain $[700, 780]\ \text{mmHg}$.

---

### 3.5 Findings F & G: Vertical Wind Speed Downdrafts (5,950 Negative Readings down to -4.10 m/s)
- **Dataset Audited**: `data/processed/air_quality_2025_ist.parquet` (414,255 rows).
- **Reported Metric**: 5,950 negative vertical wind speed observations; minimum reading of $-4.10\ \text{m/s}$.
- **Verification Query**:
  ```python
  vws_neg = (df_2025["VWS (m/s)"] < 0).sum()
  vws_min = df_2025["VWS (m/s)"].min()
  # vws_neg == 5950, vws_min == -4.10
  ```
- **Independent Result**: Exactly **5,950 negative observations**; minimum is **$-4.10\ \text{m/s}$**.
- **Physical Interpretation**:
  - In micrometeorology and 3D sonic anemometer instrumentation, vertical velocity ($w$) follows a Cartesian coordinate system where $+w$ denotes upward vertical convection (plume lifting) and $-w$ denotes downward vertical subsidence (downdrafts, atmospheric sinking).
  - Negative values are **scientifically valid meteorological phenomena**, occurring frequently during nocturnal boundary layer collapse and cold-air thermal inversions in winter.
  - *Data Quality Decision*: Negative VWS observations are valid and must NOT be set to null or zero. They serve as valuable predictive indicators of particulate trapping.

---

## 4. Summary of Verification Status

All previously reported anomalies in NorthAir Intelligence documentation are factual, reproducible, and mathematically verified. The physical explanations provided in project documentation are consistent with atmospheric science and sensor hardware specifications.

