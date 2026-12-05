# NorthAir Intelligence — Technical Debt and Risks Register

**Audit Date:** 2026-12-05

## 1. Critical & High-Severity Issues

1. **Hardcoded Mock Forecasting UI (`PredictivePage.tsx`):** Displays static arrays and hardcoded meteorological/AQI numbers (`1,840 m²/s`, `87.4%`, `220 meters`, `Delhi NCR (Bawana / Anand Vihar)`) with zero API backing.
2. **Backend Historical View Reads Unfiltered Multi-State Data (`database.ts`):** `v_aqi_history` reads `aqi_history_long.parquet` (`2,465,856` rows including 37 out-of-region stations under `site_5046`) instead of `aqi_history_north_india.parquet` (`1,753,416` rows).
3. **Stage 3 Quality Flags & BP Unit Correction Not Persisted:** `air_quality_2025_ist.parquet` has `0` `Flag_*` columns (`add_quality_flags()` is uncalled in pipeline scripts), and `BP (mmHg)` remains in raw `hPa` (`73,952` rows `> 800.0`).
4. **Severe Meteorological Missingness & Missing PBLH:** `AT (°C)` is `71.21%` missing, `WS (m/s)` `51.61%` missing, `RH (%)` `56.54%` missing, `BP (mmHg)` `81.34%` missing, `VWS (m/s)` `98.30%` missing, and `PBLH` is `100%` absent.
5. **2024 Historical Gap & Schema Mismatch:** `2024-01-01` to `2024-12-31` is completely missing; 2017–2023 history has `AQI` only (no speciated pollutants or weather).
6. **Vercel Serverless Packaging Risk (`vercel.json`):** `services.backend.root` is `"backend"`, while Parquet files reside outside `backend/` in `data/processed/` and `backend` depends on native C++ `duckdb` (`^1.2.0`).

## 2. Medium & Low-Severity Technical Debt

* **Hardcoded UI/Service Values:** `CompliancePage.tsx` (`UsesAPI = False`), `OverviewPage.tsx` (`<SeverityChip category="Moderate" />`), `OverviewService.ts` (`stationsOnline: 48`, `completenessPct: 98.52`, static `findings`), `QualityService.ts` (hardcoded summary scalars).
* **Route Metadata Mismatch:** `backend/src/routes/index.ts` lists `/api/overview/summary` (which returns `404`; actual route is `/api/overview`).
* **Threshold Drift:** `coverage_and_quality.py` (`PM2.5 >= 999.0`, `PM10 >= 999.9`) vs `QualityService.ts` (`PM2.5 >= 999.9`, `PM10 >= 1000.0`).
* **External Raw Data Path:** Raw CSVs live at `e:\VIZAX\data\raw\`, outside `e:\VIZAX _FRONTEND\`.
* **Missing Frontend & Lint Suites:** No `vitest`/`playwright` frontend tests and no `eslint`/`ruff`/`mypy` scripts.
* **Legacy Files:** Unused `frontend/src/components/charts/SpatialMap.tsx` and mislabeled test title `"Anand Vihar"` for `site_1434` (Wazirpur) in `backend/tests/services.test.ts`.
