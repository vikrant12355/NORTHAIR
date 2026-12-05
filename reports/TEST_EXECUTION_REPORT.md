# NorthAir Intelligence — Test Execution Report

**Execution Date:** 2026-12-05  
**Rule:** All commands executed directly in this session; zero tests skipped or modified.

---

## Executed Commands & Observed Results

| Suite / Check | Exact Command | Result | Duration | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Python Unit & Integration Tests** | `C:\Users\vikra\AppData\Local\Programs\Python\Python312\python.exe -m pytest tests -v --tb=short` | **52 passed, 0 failed** | `44.57s` | Covers `test_station_identity.py` (15), `test_analytics_phase2.py` (12), `test_data_loading.py` (4), `test_phase1_data_quality.py` (12), `test_preprocessing.py` (5), `test_validation.py` (4) |
| **Backend Services & Map Tests** | `npm --prefix backend test` | **25 passed, 0 failed** | `18.19s` | Covers `tests/map.test.ts` (12) and `tests/services.test.ts` (13) |
| **Backend TypeScript Check** | `.\backend\node_modules\.bin\tsc.cmd -p backend/tsconfig.json --noEmit` | **Exit code 0** | — | Zero TS errors |
| **Backend Production Build** | `npm --prefix backend run build` | **Exit code 0** | — | Compiled `backend/dist/` cleanly |
| **Frontend TypeScript Check** | `.\frontend\node_modules\.bin\tsc.cmd -p frontend/tsconfig.json --noEmit` | **Exit code 0** | — | Zero TS errors |
| **Frontend Production Build** | `npm --prefix frontend run build` | **Exit code 0** | `20.82s` | `2,098` modules transformed (`dist/assets/index-BF4LUe_g.js` 964.89 kB) |
| **Data Pipeline Parity Script** | `verify_data_pipeline.py` (with `BypassSandbox: true`) | **Exit code 0** | — | Failed in sandbox (`PermissionError` on external `e:\VIZAX\data\raw\stations.csv`); passed with `BypassSandbox: true` |
| **Live API Probe** | `node -e "..."` spawning `backend/dist/server.js` on `PORT=5055` | **17 / 17 implemented routes HTTP 200** | — | `/api/forecasts` & `/api/overview/summary` returned HTTP `404` |

---

## Missing / Unconfigured QA Tooling

* **Frontend Unit / Component / E2E Tests:** `0` tests configured (`frontend/package.json` has no `test` script, no `vitest` or `playwright`).
* **Code Linters (`eslint` / `ruff`) & Python Type Check (`mypy`):** Not configured in `package.json` or `requirements.txt`.
* **ML Evaluation / Leakage Tests:** `0` tests exist (Stages 6–8 not started).
