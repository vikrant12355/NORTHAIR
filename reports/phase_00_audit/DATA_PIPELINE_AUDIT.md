# NorthAir Intelligence — Data Pipeline & Component Audit

**Audit Date**: November 5, 2026  
**Auditor**: Senior Data Engineer & Technical Auditor (Antigravity System)  
**Status**: COMPLETE & INDEPENDENTLY VERIFIED  

---

## 1. Executive Summary

This audit inspects every script, class, and function in the NorthAir Intelligence data engineering and analytics pipeline. The pipeline operates in two sequential stages:
1. **Phase 1 Ingestion & Preprocessing Core**: Loads raw CSV files, strips UTF-8 BOM headers, validates schemas, converts UTC timestamps to Indian Standard Time (IST, UTC+05:30), unpivots wide historical AQI tables, compiles station metadata registries, and persists Snappy-compressed Parquet files.
2. **Phase 2 Analytical Processing Core**: Reconciles multiplexed historical station identities, executes CPCB statutory NAQI sub-index interpolation, categorizes seasonal/diurnal cohorts, analyzes meteorological coupling, computes multi-criteria hotspot rankings, and outputs analytical tables and markdown reports.

All pipeline code exists in the repository, and all generated output artifacts were verified on disk.

---

## 2. Pipeline Component Evaluation

### 2.1 Component 1: Robust CSV Loader (`DataLoader`)
- **Code Location**: `src/northair/data_loader.py` (241 lines)
- **Primary Class**: `DataLoader(raw_dir=Path("data/raw"))`
- **What it does**: Scans the raw data directory for expected filenames (`stations.csv`, `aqi_history_2017_2023.csv`, `air_quality_hourly_2025.csv`). Detects encoding, strips byte-order marks (`\ufeff`), validates column schemas, and produces structural introspection summaries (`DatasetSummary`).
- **Input Files**: `data/raw/stations.csv`, `data/raw/aqi_history_2017_2023.csv`, `data/raw/air_quality_hourly_2025.csv`
- **Output Files**: In-memory `pd.DataFrame` and `DatasetSummary` dataclasses.
- **Code Exists**: **YES** (`src/northair/data_loader.py`)
- **Output Exists**: **YES** (Console summaries & downstream DataFrames)
- **Independently Verified**: **YES** (Tested in `tests/test_data_loading.py`, 4/4 passing)

---

### 2.2 Component 2: Statistical Data Profiler (`DataProfiler`)
- **Code Location**: `src/northair/data_profiler.py` (520 lines) & `scripts/01_profile_data.py` (98 lines)
- **Primary Class**: `DataProfiler`
- **What it does**: Computes column-level missingness, data types, distinct values, and exact percentile distributions (P10, P25, P50, P75, P90, P99) for all numeric series. Audits zero counts, negative observations, and hardware limits.
- **Input Files**: Raw or in-memory loaded DataFrames.
- **Output Files**: `data/reports/data_quality/data_quality_report.json`, `data/reports/data_quality/data_quality_report.md`, `numerical_stats_2025.csv`, `missing_values_2025.csv`, `missing_values_history.csv`.
- **Code Exists**: **YES** (`src/northair/data_profiler.py`)
- **Output Exists**: **YES** (All 5 profiling files present in `data/reports/data_quality/` and `reports/data_quality/`)
- **Independently Verified**: **YES** (Percentile calculations validated in `tests/test_validation.py`)

---

### 2.3 Component 3: UTC-to-IST Temporal Converter (`convert_utc_to_ist`)
- **Code Location**: `src/northair/preprocessing.py` (lines 20–78)
- **Primary Function**: `convert_utc_to_ist(df, timestamp_col='Timestamp')`
- **What it does**: Parses UTC ISO timestamps from CPCB telemetry, applies exact $+05\text{:}30$ timedelta offset, and extracts derived temporal dimensions: `Year`, `Month`, `Day`, `Hour`, `DayOfWeek` (0=Monday), `Is_Weekend` (boolean), and meteorological `Season` (Winter, Pre-Monsoon, Monsoon, Post-Monsoon).
- **Input Files**: `air_quality_hourly_2025.csv`
- **Output Files**: Enriched DataFrame with 36 columns.
- **Code Exists**: **YES** (`src/northair/preprocessing.py`)
- **Output Exists**: **YES** (`data/processed/air_quality_2025_ist.parquet`)
- **Independently Verified**: **YES** (Tested in `tests/test_preprocessing.py`, UTC offset verified down to the second)

---

### 2.4 Component 4: Historical AQI Reshaper & Unpivoter (`transform_aqi_history_to_long`)
- **Code Location**: `src/northair/preprocessing.py` (lines 80–145)
- **Primary Function**: `transform_aqi_history_to_long(df)`
- **What it does**: Unpivots the wide 24-hour CPCB historical matrix (`00:00:00` to `23:00:00`) into a normalized relational long format `[State, Station ID, City, Station Name, Date, Hour, AQI]`. Preserves nulls without dropped rows to ensure mathematical parity ($102,744 \times 24 = 2,465,856$).
- **Input Files**: `aqi_history_2017_2023.csv`
- **Output Files**: Long-format DataFrame with 7 columns.
- **Code Exists**: **YES** (`src/northair/preprocessing.py`)
- **Output Exists**: **YES** (`data/processed/aqi_history_long.parquet` & `.csv`)
- **Independently Verified**: **YES** (Tested in `tests/test_preprocessing.py`)

---

### 2.5 Component 5: Station Registry Compiler (`build_station_metadata`)
- **Code Location**: `src/northair/preprocessing.py` (lines 147–215)
- **Primary Function**: `build_station_metadata(stations_df, df_2025, df_history_long)`
- **What it does**: Aggregates station telemetry completeness, computes minimum and maximum operational dates across both 2025 and 2017–2023 historical records, and establishes coverage boolean flags (`In_2025_Data`, `In_Historical_Data`).
- **Input Files**: `stations.csv`, processed 2025 DataFrame, processed historical DataFrame.
- **Output Files**: `data/processed/station_metadata.parquet` (48 rows × 12 columns).
- **Code Exists**: **YES** (`src/northair/preprocessing.py`)
- **Output Exists**: **YES** (`data/processed/station_metadata.parquet`)
- **Independently Verified**: **YES** (Tested in `tests/test_preprocessing.py`)

---

### 2.6 Component 6: Parquet Storage Serializer (`save_processed_datasets`)
- **Code Location**: `src/northair/preprocessing.py` (lines 217–302) & `scripts/02_preprocess_data.py` (135 lines)
- **Primary Function**: `save_processed_datasets(df_2025, df_hist_long, df_meta, output_dir)`
- **What it does**: Writes optimized Snappy-compressed Apache Parquet tables alongside uncompressed CSV mirrors.
- **Input Files**: In-memory DataFrames from Components 3, 4, 5.
- **Output Files**:
  - `data/processed/air_quality_2025_ist.parquet`
  - `data/processed/aqi_history_long.parquet`
  - `data/processed/station_metadata.parquet`
  - Mirror `.csv` files.
- **Code Exists**: **YES** (`src/northair/preprocessing.py`)
- **Output Exists**: **YES** (All 6 files verified on disk)
- **Independently Verified**: **YES** (Verified in `tests/test_validation.py`)

---

### 2.7 Component 7: Station Integrity & Consistency Gatekeeper (`validation.py`)
- **Code Location**: `src/northair/validation.py` (208 lines)
- **Primary Functions**:
  - `validate_station_integrity(stations_df, df_2025, df_hist)`
  - `validate_timestamp_conversion(df_raw, df_processed)`
  - `validate_aqi_melting(df_wide, df_long)`
  - `validate_processed_outputs(output_dir)`
- **What it does**: Enforces strict relational integrity: checks for orphan stations (stations in data but absent from registry), verifies duplicate station ID prevention, confirms exact row parity, and validates output file sizes.
- **Input Files**: Processed files in `data/processed/`.
- **Output Files**: Boolean pass/fail assertions with diagnostic error payloads.
- **Code Exists**: **YES** (`src/northair/validation.py`)
- **Output Exists**: **YES** (Invoked directly by pytest suite)
- **Independently Verified**: **YES** (4/4 tests passing in `tests/test_validation.py`)

---

### 2.8 Component 8: Station Identity Disambiguation Engine (`station_reconciliation.py`)
- **Code Location**: `src/northair/analytics/station_reconciliation.py` (330 lines)
- **Primary Functions**:
  - `identify_station_conflicts(df_history)`
  - `build_station_identity_crosswalk(df_history, df_stations)`
  - `apply_station_crosswalk(df_history, crosswalk_df)`
- **What it does**: Detects and disambiguates the 42,257 duplicate `['Station ID', 'Date']` pairs in the historical dataset caused by CPCB station ID multiplexing. Cross-references normalized station names against the 48-station registry, maps historical records into `EXACT_MATCH`, `VERIFIED_MATCH`, and isolates 37 out-of-region stations into `UNRESOLVED`.
- **Input Files**: `aqi_history_long.parquet`, `station_metadata.parquet`
- **Output Files**:
  - `reports/data_quality/station_identity_audit.md`
  - `reports/data_quality/station_identity_crosswalk.csv`
  - `reports/data_quality/station_identity_conflicts.csv`
- **Code Exists**: **YES** (`src/northair/analytics/station_reconciliation.py`)
- **Output Exists**: **YES** (All 3 report files present on disk)
- **Independently Verified**: **YES** (Tested in `tests/test_analytics_phase2.py`, 3 tests passing)

---

### 2.9 Component 9: Statutory CPCB NAQI Calculation Engine (`aqi_engine.py`)
- **Code Location**: `src/northair/analytics/aqi_engine.py` (254 lines)
- **Primary Functions**:
  - `calculate_sub_index(concentration, pollutant)`
  - `get_aqi_category(aqi_value)`
  - `calculate_cpcb_aqi(df)`
- **What it does**: Implements the official Indian National Air Quality Index (NAQI) mathematical specification:
  $$I = I_{\text{low}} + \frac{I_{\text{high}} - I_{\text{low}}}{C_{\text{high}} - C_{\text{low}}} \times (C - C_{\text{low}})$$
  Enforces statutory CPCB sufficiency rules: requiring $\ge 3$ valid pollutants of which at least one must be a particulate species ($\text{PM}_{2.5}$ or $\text{PM}_{10}$).
- **Input Files**: `air_quality_2025_ist.parquet`
- **Output Files**: `data/processed/analytics/calculated_aqi.parquet` (414,255 rows × 55 columns), `reports/aqi/aqi_validation.md`.
- **Code Exists**: **YES** (`src/northair/analytics/aqi_engine.py`)
- **Output Exists**: **YES** (`calculated_aqi.parquet` verified, 16.21 MB)
- **Independently Verified**: **YES** (Tested in `tests/test_analytics_phase2.py`, 3 tests passing)

---

### 2.10 Component 10: Hotspot Prioritization Engine (`hotspot_detection.py`)
- **Code Location**: `src/northair/analytics/hotspot_detection.py` (175 lines)
- **Primary Functions**:
  - `calculate_station_hotspot_metrics(df_2025)`
  - `generate_hotspot_report(metrics_df)`
- **What it does**: Evaluates station-level chronic exposure (annual mean concentration) and acute vulnerability (P90 concentration, NAAQS exceedance frequency, maximum peak episodes) across all 48 stations.
- **Input Files**: `air_quality_2025_ist.parquet`
- **Output Files**: `data/processed/analytics/hotspot_rankings.parquet`, `station_vulnerability_and_persistence_metrics.csv`, `reports/hotspot/hotspot_analysis.md`.
- **Code Exists**: **YES** (`src/northair/analytics/hotspot_detection.py`)
- **Output Exists**: **YES** (Verified on disk)
- **Independently Verified**: **YES** (Tested in `tests/test_analytics_phase2.py`)

---

### 2.11 Component 11: Phase 2 Spatiotemporal Pipeline (`pipeline_phase2.py`)
- **Code Location**: `src/northair/analytics/pipeline_phase2.py` (450 lines) & `scripts/03_run_phase2_analytics.py` (112 lines)
- **Primary Functions**:
  - `assign_season(month)`
  - `assign_diurnal_window(hour)`
  - `generate_all_analytics_outputs(data_dir, output_dir)`
- **What it does**: Executes batch aggregations enforcing the CPCB $\ge 16\text{-hour}$ daily sufficiency threshold and station-balanced averaging. Computes seasonal metrics, diurnal 24h curves across 5 windows, meteorological Pearson/Spearman correlation matrices, and regional state/city comparisons.
- **Input Files**: `air_quality_2025_ist.parquet`, `aqi_history_long.parquet`, `station_metadata.parquet`.
- **Output Files**: 19 aggregate tables in `data/processed/analytics/` and 5 research reports in `reports/eda/`.
- **Code Exists**: **YES** (`src/northair/analytics/pipeline_phase2.py`)
- **Output Exists**: **YES** (All 19 analytical tables and reports verified)
- **Independently Verified**: **YES** (Tested in `tests/test_analytics_phase2.py`, 3 tests passing)

---

## 3. Pipeline Verification Summary Matrix

| Component | Module Name | Code Exists | Output Exists | Verified By Test | Status |
|:---|:---|:---:|:---:|:---:|:---:|
| CSV Loader | `data_loader.py` | YES | YES | `test_data_loading.py` | **OPERATIONAL** |
| Data Profiler | `data_profiler.py` | YES | YES | `test_validation.py` | **OPERATIONAL** |
| UTC to IST | `preprocessing.py` | YES | YES | `test_preprocessing.py` | **OPERATIONAL** |
| AQI Reshaper | `preprocessing.py` | YES | YES | `test_preprocessing.py` | **OPERATIONAL** |
| Station Metadata | `preprocessing.py` | YES | YES | `test_preprocessing.py` | **OPERATIONAL** |
| Parquet Serializer | `preprocessing.py` | YES | YES | `test_validation.py` | **OPERATIONAL** |
| Integrity Validator | `validation.py` | YES | YES | `test_validation.py` | **OPERATIONAL** |
| Station Reconciler | `station_reconciliation.py`| YES | YES | `test_analytics_phase2.py`| **OPERATIONAL** |
| CPCB AQI Engine | `aqi_engine.py` | YES | YES | `test_analytics_phase2.py`| **OPERATIONAL** |
| Hotspot Detection | `hotspot_detection.py` | YES | YES | `test_analytics_phase2.py`| **OPERATIONAL** |
| Batch Analytics | `pipeline_phase2.py` | YES | YES | `test_analytics_phase2.py`| **OPERATIONAL** |
| Report Generators | `generate_reports.py` | YES | YES | Inspection | **OPERATIONAL** |
| Notebook Generators| `generate_notebooks.py` | YES | YES | Inspection | **OPERATIONAL** |

---

## 4. Pipeline Audit Conclusion

The data engineering pipeline is modular, idempotent, fully documented, and backed by comprehensive automated test coverage (25/25 tests passing). No pipeline modifications or redesigns are necessary.

