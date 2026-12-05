# NorthAir Intelligence — Phase 0 Project Foundation Audit

**Audit Date**: November 5, 2026  
**Auditor**: Senior Data Engineer & Technical Auditor (Antigravity System)  
**Target Repository**: `E:\VIZAX _FRONTEND` (with raw data backing at `E:\VIZAX\data\raw`)  
**Status**: COMPLETE & VERIFIED  

---

## 1. Executive Summary

This document establishes the comprehensive technical baseline of the **NorthAir Intelligence** environmental data-science platform prior to initiating subsequent data cleaning, station identity reconciliation, and machine-learning modeling.

The NorthAir Intelligence platform is organized as a unified full-stack monorepo integrating:
1. An empirical **Python 3.12 data engineering & analytics core** (`src/northair/`, `scripts/`, `tests/`).
2. An embedded **vectorized analytical API engine** powered by **Node.js, Express, and DuckDB** (`backend/`).
3. A **React 18 Single-Page Application** configured with Tailwind CSS, Recharts, and Leaflet (`frontend/`).
4. Pre-calculated parquet datasets and comprehensive research reports (`data/processed/`, `reports/`).

---

## 2. Monorepo Directory Architecture

The repository tree was indexed, yielding 540 tracked files and directories (excluding `node_modules`, `.git`, and build caches):

```text
NORTHAIR-INTELLIGENCE/ (E:\VIZAX _FRONTEND)
│
├── frontend/                               # React 18 SPA
│   ├── src/
│   │   ├── api/                            # Axios/Fetch API clients (endpoints.ts, map.api.ts, etc.)
│   │   ├── components/                     # Cards, Charts, Filters, Layout, Tables, UI
│   │   ├── context/                        # FilterContext.tsx (Global state, temporal & territorial filters)
│   │   ├── hooks/                          # Custom React hooks (useHotspots, useOverview, useStations)
│   │   ├── pages/                          # 18 domain pages (MapPage, Overview, Hotspots, Regional, etc.)
│   │   ├── types/                          # Shared TypeScript frontend interface definitions
│   │   ├── App.tsx                         # Client-side router configuration (18 routes)
│   │   ├── main.tsx                        # React DOM root entry
│   │   └── index.css                       # Tailwind CSS directives
│   ├── public/                             # Public static web assets
│   ├── package.json                        # Frontend dependencies (React 18, Vite 6, Leaflet 1.9, Recharts 2.15)
│   ├── tsconfig.json                       # TypeScript compiler options
│   └── vite.config.ts                      # Vite build pipeline & dev proxy
│
├── backend/                                # Node.js / Express / DuckDB Analytical Engine
│   ├── src/
│   │   ├── config/                         # database.ts (DuckDB in-memory manager), env.ts
│   │   ├── controllers/                    # 12 Express controllers (map, overview, regional, etc.)
│   │   ├── middleware/                     # errorHandler, requestLogger, validateRequest
│   │   ├── routes/                         # 12 route modules mapped under /api/*
│   │   ├── services/                       # DuckDB query services (map.service.ts, overview.service.ts, etc.)
│   │   ├── types/                          # Backend API interfaces & station schemas
│   │   ├── utils/                          # aggregation.ts, dateUtils.ts, response.ts
│   │   ├── app.ts                          # Express application configuration & security middleware
│   │   └── server.ts                       # Server bootstrap listening on port 5000
│   ├── tests/                              # tsx automated backend tests (services.test.ts, map.test.ts)
│   ├── dist/                               # Compiled TypeScript distribution (CommonJS/ESM output)
│   ├── package.json                        # Backend dependencies (express 4.21, duckdb 1.2, zod 3.24, helmet 8.0)
│   └── tsconfig.json                       # Backend TypeScript build configuration
│
├── data/                                   # Repository Data Store
│   ├── processed/                          # Optimized primary Parquet & mirror CSV datasets
│   │   ├── air_quality_2025_ist.parquet    # 414,255 rows x 36 cols (7.70 MB)
│   │   ├── aqi_history_long.parquet        # 2,465,856 rows x 7 cols (3.85 MB)
│   │   ├── station_metadata.parquet        # 48 rows x 12 cols (9.52 KB)
│   │   ├── air_quality_2025_ist.csv        # Uncompressed mirror (80.22 MB)
│   │   ├── aqi_history_long.csv            # Uncompressed mirror (180.58 MB)
│   │   ├── station_metadata.csv            # Uncompressed mirror (6.47 KB)
│   │   └── analytics/                      # 19 analytical aggregate parquet and CSV tables
│   └── reports/                            # Analytical crosswalks, coverage logs, and data quality CSVs
│
├── src/                                    # Python Core Package
│   └── northair/                           # Importable northair package
│       ├── __init__.py                     # Package definition
│       ├── data_loader.py                  # Robust CSV loader with BOM stripping & schema introspection
│       ├── data_profiler.py                # Missingness, percentile calculation, and statistical profiling
│       ├── preprocessing.py                # UTC-to-IST conversion, melting, metadata aggregation
│       ├── validation.py                   # Integrity validators, station consistency gates
│       └── analytics/                      # Phase 2 analytical modules
│           ├── aqi_engine.py               # Official CPCB NAQI calculation engine
│           ├── coverage_and_quality.py     # Hardware censoring & parameter coverage audits
│           ├── hotspot_detection.py        # Multi-criteria chronic & acute pollution ranking
│           ├── pipeline_phase2.py          # Seasonal, diurnal, meteorological, regional batch pipeline
│           └── station_reconciliation.py   # Historical station ID disambiguation & crosswalk generator
│
├── notebooks/                              # Phase 1 & 2 Jupyter Research Notebooks (7 notebooks)
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_quality_analysis.ipynb
│   ├── 03_data_preprocessing.ipynb
│   ├── 04_spatiotemporal_analysis.ipynb
│   ├── 05_diurnal_cycle_analysis.ipynb
│   ├── 06_weather_pollution_analysis.ipynb
│   └── 07_historical_aqi_analysis.ipynb
│
├── scripts/                                # Automation Scripts
│   ├── 01_profile_data.py                  # Profiles raw datasets
│   ├── 02_preprocess_data.py               # Converts UTC->IST, melts historical wide AQI, exports parquet
│   ├── 03_run_phase2_analytics.py          # Runs Phase 2 pipeline & exports aggregate tables
│   ├── generate_notebooks.py               # Programmatic builder for notebooks 01-03
│   ├── generate_phase2_notebooks.py        # Programmatic builder for notebooks 04-07
│   └── generate_reports.py                 # Markdown & summary report generator
│
├── tests/                                  # Python Pytest Test Suite
│   ├── test_data_loading.py                # 4 tests: BOM handling, missing detection, summary
│   ├── test_preprocessing.py               # 5 tests: IST offset, melting parity, date ambiguity
│   ├── test_validation.py                  # 4 tests: Station integrity, percentiles, output checks
│   └── test_analytics_phase2.py            # 12 tests: AQI engine, CPCB rules, crosswalk, hotspots
│
├── reports/                                # Comprehensive Documentation & Scientific Reports
│   ├── phase_00_audit/                     # Phase 0 Baseline Audit artifacts
│   ├── aqi/                                # CPCB NAQI methodology & validation reports
│   ├── charts/                             # 35 publication-grade research figures (PNG & SVG)
│   ├── data_quality/                       # Coverage, sensor limits, and identity crosswalk reports
│   ├── eda/                                # Diurnal, historical, regional, seasonal, weather reports
│   ├── findings/                           # Key empirical discoveries & statistical significance
│   ├── hotspot/                            # Hotspot identification methodology
│   ├── NORTHAIR_PHASE_2_FINAL_REPORT.md    # 15-section master research report
│   └── map_fix_and_validation.md           # Geospatial map repair documentation
│
├── analysis/                               # Secondary Analysis & Chart Generation Package
│   ├── notebooks/                          # 8 supplementary chart-specific notebooks
│   └── scripts/                            # 10 modular chart plotting scripts
│
├── visualizations/                         # Static & Interactive Chart Exports
│   ├── static/                             # 35 PNG publication figures
│   └── interactive/                        # 35 interactive Plotly HTML figures
│
├── stitch_northair_intelligence_dashboard/ # HTML/CSS static prototypes from design sprint
├── vercel.json                             # Multi-service deployment configuration
├── package.json                            # Monorepo root lifecycle script orchestrator
├── requirements.txt                        # Python 3.12 dependencies
├── .env.example                            # Configuration environment template
└── README.md                               # Project overview and runbooks
```

---

## 3. Technology Stack & Database Architecture

### 3.1 Backend & Database Configuration
- **Server Framework**: Node.js v22 with Express v4.21.2 written in TypeScript (ESNext modules).
- **Embedded Database**: DuckDB v1.2.0 (`duckdb` npm package).
- **Execution Mode**: In-memory database instance (`:memory:`) initialized on startup.
- **Data Access Pattern**: Zero disk-duplication vectorized SQL. DuckDB reads directly from Apache Parquet files via `read_parquet(...)` and mounts virtual relational views:
  - `v_air_quality_2025`
  - `v_calculated_aqi`
  - `v_aqi_history`
  - `v_station_metadata`
  - `v_hotspot_rankings`
  - `v_diurnal_profiles`
  - `v_monthly_pollution`
  - `v_state_comparison`
  - `v_city_comparison`
- **Query Optimization**: In-memory LRU query cache with configurable TTL (default: 300,000 ms / 5 minutes) and parameter sanitization for BigInt serialization.

### 3.2 Frontend Architecture
- **Framework**: React 18.3.1 with Vite 6.1.0 and TypeScript 5.7.
- **Styling**: Tailwind CSS 3.4 implementing the **Alpine Cleanroom Design System** (Warm background `#FAFAF8`, Forest Pine `#055237`, crisp borders `#E9EDE9`).
- **Interactive Mapping**: React-Leaflet 4.2 with Leaflet 1.9.4. Configured with licensed **CARTO Positron Light** tiles (`https://cartodb-basemaps-a.global.ssl.fastly.net/light_all/{z}/{x}/{y}{r}.png`) completely bypassing OpenStreetMap 403 access blocks.
- **Data Visualization**: Recharts 2.15 for responsive time-series, diurnal curves, and grouped comparisons.
- **Routing**: React Router DOM 6.29 with 18 distinct intelligence and analytics views.

### 3.3 Data Science & Analytics Core
- **Environment**: Python 3.12.6.
- **Core Libraries**: `pandas` 2.3.3, `pyarrow` 21.0.0, `numpy` 2.4.3, `scipy` 1.16.3, `statsmodels` 0.15.0, `pytest` 9.2.0, `matplotlib` 3.10.7, `seaborn` 0.13.2.
- **Data Formats**: Snappy-compressed Apache Parquet (`.parquet`) for high-throughput columnar scanning, supplemented by `.csv` exports for interoperability.

---

## 4. API Endpoints Inventory

The backend mounts 35 REST endpoints under `/api/*`, categorized across 12 domain controllers:

| Route Path | Method | Controller | Purpose |
|:---|:---:|:---|:---|
| `/api/` | GET | Root Router | Service status, version, and route catalog |
| `/api/health` | GET | SystemController | Database connectivity and uptime status |
| `/api/meta` | GET | SystemController | Available variables, date bounds, station counts |
| `/api/filters` | GET | SystemController | Filter options for states, cities, pollutants |
| `/api/reports/findings` | GET | SystemController | Executive summary of 5 major empirical discoveries |
| `/api/reports/methodology` | GET | SystemController | CPCB AQI and data science methodologies |
| `/api/overview/summary` | GET | OverviewController | High-level 2025 network metrics and active stations |
| `/api/overview/trends` | GET | OverviewController | Daily network-wide particulate trajectory |
| `/api/regions` | GET | RegionalController | State-level aggregates for Chandigarh, Delhi, Haryana, Punjab |
| `/api/regions/comparison` | GET | RegionalController | Particulate ratio and regional disparity metrics |
| `/api/regions/:state/cities`| GET | RegionalController | City-level metrics within a specific state |
| `/api/stations` | GET | StationController | 48-station registry with observation coverage |
| `/api/stations/:id` | GET | StationController | Detailed 360° telemetry profile for single station |
| `/api/hotspots` | GET | HotspotController | Multi-criteria ranked pollution hotspots |
| `/api/hotspots/vulnerability`| GET | HotspotController | Chronic exposure and persistence ratings |
| `/api/pollutants/summary` | GET | PollutantController| Metrics across PM2.5, PM10, NO2, SO2, CO, OZONE, NH3 |
| `/api/pollutants/distribution`| GET | PollutantController| Percentile distributions (P10 to P99) |
| `/api/weather/correlations`| GET | WeatherController | Pearson & Spearman correlation coefficients |
| `/api/historical/summary` | GET | HistoricalController| Annual multi-year AQI trends (2017–2023) |
| `/api/historical/progression`| GET | HistoricalController| Longitudinal yearly progression matrix |
| `/api/analytics/seasonal` | GET | AnalyticsController | Seasonal pollution aggregations |
| `/api/analytics/diurnal` | GET | AnalyticsController | 24-hour diurnal profiles across 5 IST windows |
| `/api/quality/summary` | GET | QualityController | Missingness statistics and sensor saturation flags |
| `/api/quality/coverage` | GET | QualityController | Station and monthly temporal completeness |
| `/api/map/regions` | GET | MapController | Bounding boxes, centroids, and regional aggregates |
| `/api/map/summary` | GET | MapController | Top-level map KPIs (active nodes, acute hotspot) |
| `/api/map/legend` | GET | MapController | Adaptive non-duplicate quantile interval boundaries |
| `/api/map/feature-values` | GET | MapController | Pre-computed choropleth feature values |
| `/api/map/stations` | GET | MapController | Verified WGS-84 station coordinates and readings |
| `/api/map/stations/:stationId`| GET | MapController | Single station popup profile |
| `/api/exports/measurements.csv`| GET | ExportController | Streamed CSV download of filtered measurements |

---

## 5. Duplicate, Unused, and Redundant Files Audit

The inspection identified four categories of redundancy that do not impair execution but represent technical debt:

1. **Uncompressed Processed CSV Duplicates**:
   - `data/processed/aqi_history_long.csv` (180.58 MB) mirrors `aqi_history_long.parquet` (3.85 MB).
   - `data/processed/air_quality_2025_ist.csv` (80.22 MB) mirrors `air_quality_2025_ist.parquet` (7.70 MB).
   - *Impact*: Consumes ~260 MB of disk space. Kept for transparency and CSV export fallback; Parquet is strictly used by DuckDB.
2. **Parallel Notebook Collections**:
   - `notebooks/` (7 notebooks): Core data science workflow (01 Understanding to 07 Historical).
   - `analysis/notebooks/` (8 notebooks): Specialized notebooks matching the 35 chart exports.
   - *Recommendation*: Retain both; distinguish between pipeline research notebooks and visualization notebooks.
3. **Redundant Visualization Generation Scripts**:
   - `analysis/scripts/` contains 10 separate plotting scripts (`diurnal_charts.py`, `hotspot_charts.py`, etc.) which duplicate logic consolidated in `scripts/generate_reports.py`.
4. **Static Design Mockup Directory**:
   - `stitch_northair_intelligence_dashboard/` contains static HTML prototypes from the initial UI design phase. Not referenced by the production React build.

---

## 6. Machine Learning Implementation Status

A strict audit of all Python modules, scripts, notebooks, and frontend components was conducted to evaluate Machine Learning implementation:

- **PM2.5 Forecasting**: **NOT STARTED / PLANNED ONLY**. The frontend page (`PredictivePage.tsx`) presents deterministic baseline projections based on diurnal coefficients, but no dynamic inference engine is linked.
- **Linear Regression**: **NOT STARTED**. No scikit-learn regression models trained or serialized.
- **Random Forest**: **NOT STARTED**. No tree-based ensemble estimators trained or serialized.
- **XGBoost**: **NOT STARTED**. No gradient boosting models trained or serialized.
- **Model Artifacts**: Zero model binary files (`.pkl`, `.joblib`, `.onnx`, `.pt`) exist in the repository.

---

## 7. Deployment Configuration Audit

- **Vercel Services Configuration**: Defined in root `vercel.json` utilizing the modern multi-service schema:
  - `backend`: Rooted at `backend/`, framework `express`, build command `npm run build`, entrypoint `dist/server.js`.
  - `frontend`: Rooted at `frontend/`, framework `vite`.
  - Rewrites: Routed in specific-to-general order: `/api/(.*)` -> backend, `/(.*)` -> frontend.
- **Build Verification**:
  - `npm --prefix frontend run build` completes cleanly (13.64s, 0 errors).
  - `npm --prefix backend run build` completes cleanly (`tsc` compiles to `dist/server.js`, 0 errors).

---

## 8. Conclusion

The NorthAir Intelligence repository structure, database views, API routes, and frontend pages are completely functional and verified. The foundation is robust, with zero missing dependencies in the automated tests. Data cleaning and machine learning models have not yet been initiated, matching Phase 0 expectations.

