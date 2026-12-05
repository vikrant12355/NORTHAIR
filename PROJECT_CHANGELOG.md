# NorthAir Intelligence — Project Changelog

All notable changes and auditing milestones of the NorthAir Intelligence platform are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

---

## [Phase 2 Station Identity Reconciliation & Dataset Mapping] — 2026-11-12

### Added
- **Phase 2 Station Identity Deliverables**: Created 9 core governance documents and CSV registries in `reports/phase_02/`:
  - `CANONICAL_STATION_REGISTRY.csv`: Definitive 48-station master registry with verified WGS-84 coordinates, operational dates, state/city attributes, and provenance.
  - `STATION_IDENTITY_CROSSWALK.csv`: Comprehensive 174-row crosswalk mapping every source station tuple across `stations.csv`, `air_quality_hourly_2025.csv`, and `aqi_history_2017_2023.csv` to canonical identities with audit rationales.
  - `UNMAPPED_STATIONS.csv`: Catalog of 37 non-target out-of-region stations multiplexed under `site_5046` with true states, cities, and agencies.
  - `AMBIGUOUS_STATIONS.csv`: Evaluation register of 6 candidate identity ambiguities, proving zero residual ambiguity across the target network.
  - `STATION_IDENTITY_INVESTIGATION.md`: Comprehensive 10-point investigation covering ID uniqueness, name variations, concurrency proof, and identity changes.
  - `STATION_MAPPING_AUDIT.md`: Independent technical audit of mapping determinism, coverage completeness, and lineage safety.
  - `GEOGRAPHICAL_VALIDATION.md`: Geospatial validation report confirming 100% WGS-84 coordinate bounding box compliance and spatial clustering.
  - `TEMPORAL_STATION_IDENTITY.md`: Longitudinal continuity analysis documenting 41 continuous stations, 7 post-2023 additions, and 0 decommissioned stations.
  - `PHASE_02_SUMMARY.md`: Executive synthesis report of Phase 2 reconciliation.
- **Station Mapping Engineering Modules**:
  - `scripts/station_mapping/station_resolver.py`: Core deterministic resolution engine with normalization, regex handling, and static verified dictionary.
  - `scripts/station_mapping/build_registry.py`: Automated build pipeline generating registries and crosswalks.
  - `scripts/station_mapping/apply_mapping.py`: Safe non-destructive dataset mapping pipeline.
- **Purified North Indian Historical Dataset**:
  - Generated `data/processed/aqi_history_north_india.parquet` containing 1,753,416 rows across 41 canonical North Indian stations with zero duplicate timestamps.
- **Synchronized Station Metadata**:
  - Updated `data/processed/station_metadata.parquet` and `station_metadata.csv` with native `Latitude` and `Longitude` columns (48/48, 100% coverage).
- **Automated Test Suite**:
  - Created `tests/station_mapping/test_station_identity.py` containing 15 automated pytest unit tests.

### Verified
- **Automated Test Execution**:
  - `pytest tests -q`: 52 passed in 32.32s (100% pass rate).
  - `npm --prefix backend test`: 25 passed in 1.73s (100% pass rate).
  - **Total Project Tests**: 77 / 77 passing (100%).
- **Non-Destructive Compliance**:
  - Zero modification to raw datasets in `e:/VIZAX/data/raw/`.
  - Zero dropped historical observations; unmapped records explicitly tagged with `Mapping_Status = 'UNMAPPED'`.
- **Concurrency & Multiplexing Resolution**:
  - 42,257 historical duplicate `[Station ID, Date]` entries successfully resolved into distinct physical stations with zero residual timestamp duplicates.
- **Strict Execution Boundaries**:
  - Phase 2 executed exclusively without starting machine-learning modeling or Phase 3.

---

## [Phase 1 Data Quality Investigation] — 2026-11-05

### Added
- **Phase 1 Data Quality Investigation Artifacts**: Created 11 reports and CSV deliverables in `reports/phase_01/`:
  - `missing_value_analysis.md`: Detailed missingness breakdown across all 36 variables, 48 stations, and 12 calendar months.
  - `missingness_by_variable.csv`: Observations, valid counts, missing counts, nulls, empty strings, and infinities.
  - `station_missingness.csv`: 48-station missingness profiles across criteria pollutants and total telemetry.
  - `monthly_missingness.csv`: Seasonal completeness shifts by month.
  - `duplicate_investigation.md`: Categorical audit of exact, timestamp, and multiplexed duplicates.
  - `duplicate_records.csv`: Summary table of duplicate categories.
  - `outlier_analysis.md`: Non-destructive outlier investigation using IQR and modified Z-score with 4-tier quality flags.
  - `anomaly_observations.csv`: Sample instances of flagged saturation, drift, and extreme values.
  - `sensor_saturation_report.md`: Forensic audit of PM2.5 (999.99), PM10 (1000.0), and CO (10.0) hardware ceilings.
  - `barometric_pressure_audit.md`: Unit mislabeling discovery (raw hPa transmitted into mmHg header).
  - `vertical_wind_audit.md`: 3D sonic anemometer Cartesian sign convention validation for 5,950 negative VWS readings.
  - `timestamp_consistency_report.md`: Verification of UTC to IST +05:30 offset and station hourly continuity.
  - `data_type_consistency.md`: Data types and CPCB standard units audit.
  - `variable_unit_audit.csv`: Parameter-by-parameter unit and sensor technology catalog.
  - `station_coverage_report.md`: Spatial and temporal coverage evaluation (98.52% overall completeness).
  - `station_coverage.csv`: 48-station recorded hours, expected hours, and date spans.
  - `data_reliability_assessment.md`: Transparent 4-tier reliability taxonomy (Suitable, Suitable with Caution, Requires Investigation, Not Suitable for Primary Analysis).
  - `additional_data_requirements.md`: Strategic roadmap of 9 external data requirements evaluated without external integration.
- **Phase 1 Synthesis Report**: Generated `reports/PHASE_01_DATA_QUALITY_FINAL_REPORT.md` (17 sections).
- **Automated Data Quality Test Suite**: Created `tests/test_phase1_data_quality.py` adding 12 unit tests covering all Phase 1 quality criteria.

### Verified
- **Automated Pytest Execution**: Executed `pytest -q` with all 37 tests passing cleanly in 1.97s (100% pass rate).
- **Non-Destructive Execution**: Preserved all original raw datasets without deletion, row dropping, or synthetic zero-imputation.
- **Strict Compliance**: Executed Phase 1 exclusively without initiating Phase 2 or machine-learning model training.

---

## [Phase 0 Audit] — 2026-11-05

### Added
- **Phase 0 Baseline Audit Directory**: Created `reports/phase_00_audit/` housing 8 dedicated audit artifacts:
  - `PROJECT_AUDIT.md`: Exhaustive project architecture, stack components, DuckDB views, 35 API routes, and 18 React pages.
  - `DATASET_INVENTORY.csv`: Exact programmatic inventory of 28 datasets across Raw, Processed Primary, and Processed Analytics categories.
  - `PROCESSED_DATASET_AUDIT.md`: Introspection of `air_quality_2025_ist.parquet` (414,255 rows × 36 cols), `aqi_history_long.parquet` (2,465,856 rows × 7 cols), `station_metadata.parquet` (48 rows × 12 cols), and 19 analytics tables.
  - `DATA_PIPELINE_AUDIT.md`: Evaluation of 11 core data engineering and analytics pipeline components.
  - `EXISTING_QUALITY_FINDINGS.md`: Re-verification of 7 documented anomalies with 100% mathematical precision.
  - `STATION_METADATA_AUDIT.md`: Review of 48-station registry, territorial breakdown across 35 cities, and verification of 48/48 WGS-84 coordinates in the application layer.
  - `EXISTING_TEST_STATUS.md`: Test execution results for 50 automated tests (25 Python tests + 25 Node.js tests, 100% passing).
  - `PHASE_00_SUMMARY.md`: Final readiness assessment with evidence-based ratings across data, pipeline, and ML dimensions.
- **Project Progress Tracker**: Created `PROJECT_PROGRESS.md` establishing standardized status taxonomy (`NOT STARTED`, `IN PROGRESS`, `BLOCKED`, `COMPLETED`, `VERIFIED`) across Phases 0 through 5.
- **Project Changelog**: Created `PROJECT_CHANGELOG.md` tracking project evolution and audit milestones.

### Verified
- **Raw Datasets Parity**: Verified 517,047 raw rows across `air_quality_hourly_2025.csv` (414,255 rows), `aqi_history_2017_2023.csv` (102,744 rows), and `stations.csv` (48 rows).
- **Processed Parity**: Confirmed 100% row preservation in Parquet representations ($102,744 \times 24 = 2,465,856$ long records).
- **Automated Test Suite**: Executed `pytest tests -v` (25/25 passed in 12.87s) and `npm --prefix backend run test` (25/25 passed in 3.00s). Total 50/50 passing.
- **Machine Learning Scope**: Strictly classified ML tasks (PM2.5 forecasting, Linear Regression, Random Forest, XGBoost) as `NOT STARTED` due to absence of model artifacts or training code.
