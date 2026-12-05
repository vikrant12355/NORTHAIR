# NorthAir Intelligence — Complete Project Stage Audit

**Audit Date:** 2026-12-03  
**Audited Repository:** `e:\VIZAX _FRONTEND` (with external raw data verification at `e:\VIZAX\data\raw\`)  
**Auditor Role:** Senior AI/ML Architect, Data Engineer, MLOps Engineer, Technical Project Auditor  
**Audit Scope:** Evidence-based audit across Stages 0–10 (no code modified, no models trained, no datasets altered)

---

## Executive Overview

NorthAir Intelligence currently possesses a **strong descriptive analytics, data-quality auditing, station reconciliation, and interactive visualization foundation** (Stages 0–2 verified complete; Stage 10 partially complete as a descriptive analytics web application). However, **all machine-learning forecasting stages (Stages 6–9) have not been started**, **Stage 3 (cleaned ML-ready datasets & BP unit correction)** and **Stage 5 (meteorological completeness & PBLH integration)** remain only partially complete, and the frontend `PredictivePage.tsx` currently displays **hardcoded static forecast values** with no backend model backing.

### Verification Commands Executed in This Audit Session

| Check | Command | Observed Result |
| :--- | :--- | :--- |
| **Python Test Suite** | `C:\Users\vikra\AppData\Local\Programs\Python\Python312\python.exe -m pytest tests -q` | **52 passed in 12.99s** |
| **Backend Test Suite** | `npm --prefix backend test` | **25 passed** (12 map tests + 13 service tests, 1922.76ms) |
| **Backend Build** | `npm --prefix backend run build` (`tsc`) | **Exit code 0** (clean TypeScript compilation) |
| **Frontend Build** | `npm --prefix frontend run build` (`tsc && vite build`) | **Exit code 0** (2,098 modules, 18.43s) |
| **GRAVITAS Doctor** | `...python.exe .agents/skills/gravitas/scripts/doctor.py` | **Core detected** (`gravitas_core_detected: true`, native hooks unavailable) |

---

## Stage-by-Stage Detailed Audit

### Stage 0 — Project Discovery and Data Audit

| Field | Audit Assessment |
| :--- | :--- |
| **Stage** | Stage 0 — Project Discovery and Data Audit |
| **Status** | **VERIFIED COMPLETE** |
| **Evidence** | - Architecture, dataset inventory, schemas, pipeline, and readiness reports in [`reports/phase_00_audit/`](file:///e:/VIZAX%20_FRONTEND/reports/phase_00_audit/) (`PROJECT_AUDIT.md`, `DATASET_INVENTORY.csv`, `PROCESSED_DATASET_AUDIT.md`, `DATA_PIPELINE_AUDIT.md`, `EXISTING_QUALITY_FINDINGS.md`, `STATION_METADATA_AUDIT.md`, `EXISTING_TEST_STATUS.md`, `PHASE_00_SUMMARY.md`).<br>- Core ingestion & profiling modules: [`src/northair/data_loader.py`](file:///e:/VIZAX%20_FRONTEND/src/northair/data_loader.py), [`src/northair/data_profiler.py`](file:///e:/VIZAX%20_FRONTEND/src/northair/data_profiler.py), [`scripts/01_profile_data.py`](file:///e:/VIZAX%20_FRONTEND/scripts/01_profile_data.py).<br>- Verified Parquet dimensions: `air_quality_2025_ist.parquet` (`414,255 × 36`), `aqi_history_long.parquet` (`2,465,856 × 7`), `station_metadata.parquet` (`48 × 17`), plus 11 Parquet/CSV analytics tables in `data/processed/analytics/`.<br>- Unit tests in `tests/test_data_loading.py` and `tests/test_validation.py` pass inside the `52 passed` `pytest` run. |
| **Missing work** | None required for Stage 0 audit scope. |
| **Risks** | Raw CSVs (`air_quality_hourly_2025.csv`, `aqi_history_2017_2023.csv`, `stations.csv`) reside externally at `e:\VIZAX\data\raw\`, while `e:\VIZAX _FRONTEND\data\raw\` does not exist; scripts referencing `PROJECT_ROOT / "data" / "raw"` (`scripts/02_preprocess_data.py`, `scripts/03_run_phase2_analytics.py`) cannot run standalone inside `e:\VIZAX _FRONTEND` without `data/raw/` present or configurable path override. |
| **Next action** | No further Stage 0 work needed; ensure `data/raw/` pathing or symlink is documented when re-running raw ingestion scripts. |
| **Dependencies** | None. |

---

### Stage 1 — Data Quality Investigation

| Field | Audit Assessment |
| :--- | :--- |
| **Stage** | Stage 1 — Data Quality Investigation |
| **Status** | **VERIFIED COMPLETE** |
| **Evidence** | - 18 detailed deliverables in [`reports/phase_01/`](file:///e:/VIZAX%20_FRONTEND/reports/phase_01/) and synthesis report [`reports/PHASE_01_DATA_QUALITY_FINAL_REPORT.md`](file:///e:/VIZAX%20_FRONTEND/reports/PHASE_01_DATA_QUALITY_FINAL_REPORT.md).<br>- Quality audit logic in [`src/northair/analytics/coverage_and_quality.py`](file:///e:/VIZAX%20_FRONTEND/src/northair/analytics/coverage_and_quality.py) and [`src/northair/data_profiler.py`](file:///e:/VIZAX%20_FRONTEND/src/northair/data_profiler.py).<br>- Empirically re-verified in Parquet: criteria pollutant completeness (~51–53%), IEEE `NaN` representation, BP mislabeling (`BP (mmHg)` mean `952.09`, median `973.0`, max `1069.3` — hPa values), VWS valid negative downdrafts (`7,035` valid reads, 98.30% missing), and UTC→IST (`+05:30`) conversion.<br>- 12 automated tests in [`tests/test_phase1_data_quality.py`](file:///e:/VIZAX%20_FRONTEND/tests/test_phase1_data_quality.py) pass as part of `pytest tests -q` (`52 passed`). |
| **Missing work** | None required for Stage 1 investigation scope. |
| **Risks** | Slight threshold discrepancy between Python audit (`coverage_and_quality.py`: `PM2.5 >= 999.0`, `PM10 >= 999.9`, `BP > 800`) and backend SQL (`quality.service.ts`: `PM2.5 >= 999.9`, `PM10 >= 1000.0`), causing divergent saturation counts across layers. |
| **Next action** | Harmonize threshold constants during Stage 3 cleaning implementation. |
| **Dependencies** | Stage 0. |

---

### Stage 2 — Station Identity Reconciliation

| Field | Audit Assessment |
| :--- | :--- |
| **Stage** | Stage 2 — Station Identity Reconciliation |
| **Status** | **VERIFIED COMPLETE** |
| **Evidence** | - 9 deliverables in [`reports/phase_02/`](file:///e:/VIZAX%20_FRONTEND/reports/phase_02/): `CANONICAL_STATION_REGISTRY.csv` (48 stations), `STATION_IDENTITY_CROSSWALK.csv` (174 source tuples), `STATION_IDENTITY_INVESTIGATION.md`, `STATION_MAPPING_AUDIT.md`, `GEOGRAPHICAL_VALIDATION.md`, `TEMPORAL_STATION_IDENTITY.md`, `UNMAPPED_STATIONS.csv` (37 out-of-region stations), `AMBIGUOUS_STATIONS.csv` (6 resolved candidate ambiguities), `PHASE_02_SUMMARY.md`.<br>- Deterministic mapping modules in [`scripts/station_mapping/`](file:///e:/VIZAX%20_FRONTEND/scripts/station_mapping/) (`station_resolver.py`, `build_registry.py`, `apply_mapping.py`).<br>- Verified `data/processed/station_metadata.parquet` (`48 × 17` with `48/48` non-null `Latitude`/`Longitude`) and `data/processed/aqi_history_north_india.parquet` (`1,753,416 × 15`, 0 duplicate `(Canonical_Station_ID, Date, Hour)`).<br>- 15 tests in [`tests/station_mapping/test_station_identity.py`](file:///e:/VIZAX%20_FRONTEND/tests/station_mapping/test_station_identity.py) pass inside `pytest tests -q` (`52 passed`); 12 map tests in `backend/tests/map.test.ts` pass (`25 passed`). |
| **Missing work** | Core Stage 2 deliverables are complete; downstream backend view wiring (`v_aqi_history` in `backend/src/config/database.ts`) still points to `aqi_history_long.parquet` rather than `aqi_history_north_india.parquet` (tracked under Stage 10). |
| **Risks** | Two parallel crosswalk artifacts exist (`reports/data_quality/station_identity_crosswalk.csv` from earlier Phase 2 analytics vs `reports/phase_02/STATION_IDENTITY_CROSSWALK.csv`); `site_161` trailing whitespace broke exact join on the older crosswalk. |
| **Next action** | Deprecate or synchronize legacy `reports/data_quality/station_identity_crosswalk.csv` and wire backend `v_aqi_history` to `aqi_history_north_india.parquet`. |
| **Dependencies** | Stages 0–1. |

---

### Stage 3 — Data Cleaning and Correction

| Field | Audit Assessment |
| :--- | :--- |
| **Stage** | Stage 3 — Data Cleaning and Correction |
| **Status** | **PARTIALLY COMPLETE** |
| **Evidence** | - Implemented preprocessing rules in [`src/northair/preprocessing.py`](file:///e:/VIZAX%20_FRONTEND/src/northair/preprocessing.py) (UTC→IST conversion, wide-to-long AQI melting, NaN preservation, zero-imputation ban).<br>- Quality flag helper `add_quality_flags()` implemented in [`src/northair/analytics/coverage_and_quality.py`](file:///e:/VIZAX%20_FRONTEND/src/northair/analytics/coverage_and_quality.py#L328-L341) and rules documented in `reports/data_quality/data_quality_decisions.md`.<br>- Filtered historical North India Parquet created at [`data/processed/aqi_history_north_india.parquet`](file:///e:/VIZAX%20_FRONTEND/data/processed/aqi_history_north_india.parquet) (`1,753,416` rows). |
| **Missing work** | - **Quality flags are NOT persisted**: Direct Parquet inspection confirms `air_quality_2025_ist.parquet` and `calculated_aqi.parquet` contain **0 `Flag_*` columns** (`add_quality_flags()` is defined but never invoked in `02_preprocess_data.py`, `03_run_phase2_analytics.py`, or `pipeline_phase2.py`).<br>- **BP unit correction not applied**: `BP (mmHg)` in `air_quality_2025_ist.parquet` still holds raw hPa readings (`mean 952.09`, `median 973.0`, `max 1069.3`).<br>- **No reproducible cleaned ML dataset**: No cleaned 2025 Parquet (`air_quality_2025_clean.parquet`) applying physical bounds checks, censored-indicator columns, and an explicit ML missing-data strategy (e.g., short-gap interpolation limits vs missingness masks). |
| **Risks** | Downstream feature engineering or ML training run directly on `air_quality_2025_ist.parquet` will ingest uncorrected hPa values under `BP (mmHg)` and unflagged right-censored spikes (`999.99`, `1000.0`, `10.0`), biasing model weights and evaluation tails. |
| **Next action** | Implement a reproducible `scripts/clean_telemetry.py` pipeline generating a cleaned, quality-flagged 2025 Parquet (`Flag_*` columns persisted, `BP` converted from hPa to mmHg with provenance flag, physical bounds enforced, raw Parquet preserved untouched) with unit tests. |
| **Dependencies** | Stages 1 and 2. |

---

### Stage 4 — Historical Data Acquisition

| Field | Audit Assessment |
| :--- | :--- |
| **Stage** | Stage 4 — Historical Data Acquisition |
| **Status** | **PARTIALLY COMPLETE** |
| **Evidence** | - Multi-year historical archive (`aqi_history_2017_2023.csv`) reshaped and reconciled into [`data/processed/aqi_history_north_india.parquet`](file:///e:/VIZAX%20_FRONTEND/data/processed/aqi_history_north_india.parquet) covering `2017-01-01` to `2023-12-31` (`1,753,416` hourly slots; `1,623,643` valid AQI reads across 41 North Indian stations).<br>- Historical summary analytics in `data/processed/analytics/historical_aqi_summary.parquet` and `annual_historical_aqi_progression.csv`. |
| **Missing work** | - **Missing Year 2024**: Complete 366-day temporal gap (`2024-01-01` to `2024-12-31`) between historical AQI (`2023-12-31`) and 2025 telemetry (`2025-01-01`).<br>- **Schema incompatibility with 2025**: 2017–2023 history contains **only composite hourly `AQI`** — zero speciated pollutants (`PM2.5`, `PM10`, `NO2`, `SO2`, `CO`, `Ozone`) and zero meteorological variables.<br>- **7 Post-2023 stations absent**: 6 Delhi DPCC stations (`site_1420`–`site_1434`) and `site_6011` have zero historical observations.<br>- **No automated ingestion / provenance pipeline**: No scripts or connectors to acquire CPCB/OpenAQ 2024 or live 2026+ telemetry. |
| **Risks** | Training multi-year pollutant (`PM2.5`) forecasting models across 2017–2025 is currently impossible using the existing historical file because only `AQI` exists for 2017–2023 and 2024 is completely missing (breaking lag continuity across the year boundary). |
| **Next action** | Acquire verified 2024 (and ideally 2017–2024 speciated `PM2.5`/`PM10`/`NO2`+) CPCB CAAQM data via documented official/open sources, reconcile via `station_resolver.py`, or explicitly scope v1 forecasting models to 2025 hourly data if external acquisition is deferred. |
| **Dependencies** | Stage 2 (station resolver) and Stage 3 (cleaning rules). |

---

### Stage 5 — Meteorological Data Integration

| Field | Audit Assessment |
| :--- | :--- |
| **Stage** | Stage 5 — Meteorological Data Integration |
| **Status** | **PARTIALLY COMPLETE** |
| **Evidence** | - 9 meteorological columns present in 2025 telemetry (`air_quality_2025_ist.parquet`): `AT (°C)`, `RH (%)`, `WS (m/s)`, `WD (deg)`, `RF (mm)`, `TOT-RF (mm)`, `SR (W/mt2)`, `BP (mmHg)`, `VWS (m/s)`.<br>- Pearson & Spearman correlation tables generated (`data/processed/analytics/weather_correlations.csv`, `weather_pearson_correlations.csv`, `weather_spearman_correlations.csv`).<br>- Exposed via [`backend/src/services/weather.service.ts`](file:///e:/VIZAX%20_FRONTEND/backend/src/services/weather.service.ts) and [`frontend/src/pages/weather/WeatherPage.tsx`](file:///e:/VIZAX%20_FRONTEND/frontend/src/pages/weather/WeatherPage.tsx). |
| **Missing work** | - **Extreme missingness in co-located station sensors** (verified directly): `AT (°C)` **71.21% missing**, `SR (W/mt2)` **58.78% missing**, `RH (%)` **56.54% missing**, `RF (mm)` **56.34% missing**, `WS (m/s)` **51.61% missing**, `WD (deg)` **51.57% missing**, `BP (mmHg)` **81.34% missing** (plus hPa mislabeling), `VWS (m/s)` **98.30% missing**.<br>- **Zero Boundary Layer Height (`PBLH`) data**: `PBLH` / mixing height is absent from all datasets (despite `PredictivePage.tsx` displaying hardcoded `"220 meters"` and `"1,840 m²/s"`).<br>- **Zero historical meteorology (2017–2024)** and **zero spatial-temporal reanalysis integration** (e.g., ERA5 / ERA5-Land hourly gridded temperature, wind u/v, surface pressure, boundary layer height, and precipitation aligned to the 48 station coordinates). |
| **Risks** | With 51%–71% missing core weather features in 2025 ground stations and 0% `PBLH`, ML models relying on station meteorology alone will either lose over half the training rows or suffer severe imputation distortion. |
| **Next action** | Integrate gridded meteorological reanalysis (e.g., Copernicus ERA5 / Open-Meteo historical hourly API matched to the 48 verified WGS-84 coordinates, including `u10`, `v10`, `t2m`, `d2m`, `sp`, `tp`, `blh`) as a validated, leak-free auxiliary meteorological layer. |
| **Dependencies** | Stage 2 (48 verified WGS-84 coordinates) and Stage 3 (BP unit correction). |

---

### Stage 6 — Feature Engineering

| Field | Audit Assessment |
| :--- | :--- |
| **Stage** | Stage 6 — Feature Engineering |
| **Status** | **NOT STARTED** |
| **Evidence** | - Full codebase search across `src/`, `scripts/`, `backend/`, `frontend/`, and `analysis/` found **zero** ML feature-engineering modules.<br>- Only descriptive calendar attributes (`Year`, `Month`, `Day`, `Hour`, `Day_of_Week`, `Season`, `Diurnal_Window`) and CPCB statutory AQI rolling windows (`Rolling_PM2.5` 24h, `Rolling_CO`/`Rolling_Ozone` 8h in [`src/northair/analytics/aqi_engine.py`](file:///e:/VIZAX%20_FRONTEND/src/northair/analytics/aqi_engine.py)) exist. |
| **Missing work** | - Target-horizon lag features (`t-1h`, `t-2h`, `t-3h`, `t-6h`, `t-12h`, `t-24h`, `t-48h`, `t-168h`).<br>- Multi-window causal rolling statistics (`mean`, `std`, `min`, `max`, `ewm` strictly backward-looking).<br>- Cyclical time encodings (`sin`/`cos` of hour-of-day, day-of-year, day-of-week).<br>- Meteorological dispersion interactions (wind vectors `u`/`v` from `WS`/`WD`, ventilation index `WS × PBLH`, thermal inversion proxy, humidity-particulate interaction).<br>- Spatial neighbor features (upwind/nearest-station inverse-distance weighted lags from verified coordinates).<br>- Automated **data-leakage prevention tests** (ensuring no future target/weather leakage into `t+h` predictors). |
| **Risks** | Without strictly causal feature generation (including distinguishing target-date weather forecasts vs observed past weather), any forecasting pipeline risks catastrophic lookahead data leakage. |
| **Next action** | Design and implement `src/northair/features/` after Stage 3 cleaned telemetry and Stage 5 meteorological integration are complete. |
| **Dependencies** | Stages 3 and 5 (and Stage 4 if multi-year training is included). |

---

### Stage 7 — Advanced Model Development

| Field | Audit Assessment |
| :--- | :--- |
| **Stage** | Stage 7 — Advanced Model Development |
| **Status** | **NOT STARTED** |
| **Evidence** | - [`requirements.txt`](file:///e:/VIZAX%20_FRONTEND/requirements.txt) contains zero ML/DL packages (`lightgbm`, `catboost`, `xgboost`, `scikit-learn`, `torch`, `timesfm`, `chronos` are all absent).<br>- Full codebase search confirmed **0 model training scripts**, **0 serialized model artifacts** (`.pkl`, `.joblib`, `.onnx`, `.cbm`, `.pt`, `.json` boosters), and **0 model inference wrappers**. |
| **Missing work** | - Tabular gradient-boosted multi-horizon implementations: **LightGBM**, **CatBoost**, **XGBoost** (including right-censoring / quantile / extreme-event loss evaluation).<br>- Zero-shot / fine-tuned time-series foundation model benchmarks: **Chronos** and/or **TimesFM** on reconciled station time series.<br>- Spatial-temporal graph/panel architecture evaluation (justified if cross-station advection lags improve over global GBDT + spatial features).<br>- Reproducible training config, random-seed determinism, and model artifact persistence. |
| **Risks** | Premature model training on uncleaned BP/censored data or leaky features would produce non-reproducible hackathon scores that collapse in real-world forecasting. |
| **Next action** | Defer model training until Stages 3, 5, 6, and Stage 8 evaluation harness are established; begin with LightGBM/XGBoost/CatBoost alongside Chronos/TimesFM benchmarks. |
| **Dependencies** | Stages 3, 5, 6, and Stage 8 split/baseline framework. |

---

### Stage 8 — Model Evaluation

| Field | Audit Assessment |
| :--- | :--- |
| **Stage** | Stage 8 — Model Evaluation |
| **Status** | **NOT STARTED** |
| **Evidence** | - No evaluation harness, walk-forward/chronological splitter, persistence baseline, or metric reports exist anywhere in `src/`, `scripts/`, `tests/`, or `reports/`. |
| **Missing work** | - Chronological / rolling-origin time-series cross-validation (no random shuffling).<br>- Naive baselines: Persistence (`y(t+h) = y(t)`), 24h seasonal persistence (`y(t+h) = y(t+h-24)`), and linear/ridge baseline.<br>- Quantitative metrics (`MAE`, `RMSE`, `R²`, `sMAPE`, and quantile pinball loss) across horizons (`+1h`, `+6h`, `+12h`, `+24h`, `+48h`).<br>- Stratified breakdowns: station-wise (48 stations including Cohort 1 vs Cohort 2), seasonal (Winter, Pre-Monsoon, Monsoon, Post-Monsoon), and **extreme-event recall/precision** (AQI > 300/400 and saturation censoring regimes).<br>- Inference latency, memory footprint, and formal leakage verification tests. |
| **Risks** | Evaluating with random splits or aggregate annual `R²` masks seasonal breakdown during Post-Monsoon stubble burning and Winter thermal inversions. |
| **Next action** | Build the time-based evaluation harness and persistence baseline *prior to or alongside* Stage 7 first-model training. |
| **Dependencies** | Stages 6 and 7. |

---

### Stage 9 — Production Forecasting

| Field | Audit Assessment |
| :--- | :--- |
| **Stage** | Stage 9 — Production Forecasting |
| **Status** | **NOT STARTED** |
| **Evidence** | - [`backend/src/routes/index.ts`](file:///e:/VIZAX%20_FRONTEND/backend/src/routes/index.ts) exposes 12 analytical/system route groups (`/overview`, `/regions`, `/stations`, `/hotspots`, `/pollutants`, `/weather`, `/historical`, `/analytics`, `/quality`, `/exports`, `/map`, system) and **0 forecasting/prediction endpoints**.<br>- No prediction database/table, model registry, batch/real-time inference job, drift monitor, or failure fallback exists. |
| **Missing work** | - Scheduled / on-demand forecast generation pipeline (`1h–48h` horizons across 48 canonical stations).<br>- Prediction storage (Parquet/DuckDB or managed DB table with issue timestamp, target timestamp, point forecast, and uncertainty intervals).<br>- Model versioning, artifact registry, and graceful fallback (e.g., to seasonal/persistence baseline on missing live telemetry).<br>- Operational monitoring (forecast error drift, missing input alerts, latency tracking) and REST API endpoints (`/api/forecasts`). |
| **Risks** | Serving unversioned or unmonitored forecasts without live NWP weather forecasts (or fallback when station telemetry drops out during monsoon/maintenance) will fail in production. |
| **Next action** | Implement forecast batch/inference pipeline and `/api/forecasts` backend contract after Stage 7 & 8 validation passes. |
| **Dependencies** | Stages 7 and 8. |

---

### Stage 10 — Application and Deployment

| Field | Audit Assessment |
| :--- | :--- |
| **Stage** | Stage 10 — Application and Deployment |
| **Status** | **PARTIALLY COMPLETE** |
| **Evidence** | - **Backend (`backend/`)**: Express + TypeScript + in-memory DuckDB serving `/api/*`; `npm --prefix backend test` (**25/25 passing**), `npm --prefix backend run build` (**passed**).<br>- **Frontend (`frontend/`)**: React 18 + Vite + Tailwind CSS + Recharts + React-Leaflet with 19 page components; `npm --prefix frontend run build` (**passed**, 2,098 modules).<br>- **Interactive Map (`frontend/src/pages/map/MapPage.tsx`)**: Configurable tile provider (`VITE_MAP_TILE_URL` / CARTO Positron fallback + tile-error state), 48/48 verified station markers, adaptive non-duplicate legend (`MapService.buildAdaptiveLegend`), multi-pollutant (`PM25`, `PM10`, `NO2`, `SO2`, `CO`, `OZONE`, `NH3`) and period/regional filters, smooth fly-to bounds.<br>- **API Connectivity**: 16 of 19 frontend pages integrate backend API hooks/clients; Express includes `helmet`, `cors`, `express-rate-limit`, `pino` logging, Zod request validation, and centralized `errorHandler.ts`. |
| **Missing work** | - **Fake/Hardcoded Forecasting UI**: [`frontend/src/pages/predictive/PredictivePage.tsx`](file:///e:/VIZAX%20_FRONTEND/frontend/src/pages/predictive/PredictivePage.tsx) displays hardcoded arrays (`projections`, `1,840 m²/s`, `87.4%`, `220 meters`, `"Delhi NCR (Bawana / Anand Vihar)"`) with **zero API integration**.<br>- **Hardcoded Compliance Page**: [`frontend/src/pages/compliance/CompliancePage.tsx`](file:///e:/VIZAX%20_FRONTEND/frontend/src/pages/compliance/CompliancePage.tsx) uses hardcoded observed means and exceedance rates (`118.4 µg/m³`, `68.4% of days`) instead of backend DuckDB queries.<br>- **Backend Hardcoded Fields & Unfiltered History**: `database.ts` still reads `aqi_history_long.parquet` (37 out-of-region stations included) instead of `aqi_history_north_india.parquet`; `OverviewService.ts` hardcodes `stationsOnline: 48`, `completenessPct: 98.52`, and static `findings` even when regional filters are applied; `OverviewPage.tsx` hardcodes `<SeverityChip category="Moderate" />`; `QualityService.ts` hardcodes top-level summary scalars.<br>- **Frontend Tests**: Zero automated UI/component/E2E tests (`vitest` / `playwright`).<br>- **Vercel Serverless Deployment Risk**: [`vercel.json`](file:///e:/VIZAX%20_FRONTEND/vercel.json) configures `services.backend` with `root: "backend"`, but `backend` depends on native C++ `duckdb` (`^1.2.0`) and reads Parquet files from `../data/processed/` outside `backend/`; serverless bundling, native binary compatibility, and cold-start limits on Vercel have not been verified by an actual deployment test. |
| **Risks** | Presenting `PredictivePage.tsx` or `CompliancePage.tsx` as live platform intelligence misleads users with static mock numbers; deploying `backend` as-is to Vercel Serverless may fail if `../data/processed/*.parquet` and native `duckdb` bindings are excluded from the `backend` build root. |
| **Next action** | 1) Wire `v_aqi_history` to `aqi_history_north_india.parquet`; 2) Replace hardcoded UI/service values (`CompliancePage.tsx`, `OverviewService.ts`, `QualityService.ts`); 3) Clearly label or gate `PredictivePage.tsx` as unbacked until Stage 9 `/api/forecasts` is live; 4) Verify Vercel production bundle/runtime architecture. |
| **Dependencies** | Stage 2 (clean history parquet) for clean regional historical views; Stage 9 for live forecast visualization. |
