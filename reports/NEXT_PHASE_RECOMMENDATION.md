# NorthAir Intelligence — Next Phase Recommendation

**Audit Date:** 2026-12-05  
**Highest-Priority Next Development Phase:** **Complete Stage 3 (Data Cleaning & Correction) + Stage 5 (Meteorological Reanalysis Alignment)** before starting Stage 6–8 ML Forecasting.

---

## Why This Phase Is Highest Priority

1. **Prevents Garbage-In / Garbage-Out:** Persisting `Flag_*` censoring columns and converting `BP` from `hPa` to `mmHg` in a reproducible cleaned 2025 Parquet ensures models do not learn from mislabeled pressure units or unflagged saturation plateaus (`999.99`, `1000.0`, `10.0`).
2. **Unblocks Feature Engineering & ML:** Ground station `AT` (`71.21%` missing) and `WS`/`RH` (`51%–57%` missing) plus `0%` `PBLH` make raw station meteorology unusable alone for real-world forecasting. Aligning hourly reanalysis weather (e.g., ERA5 / Open-Meteo historical + forecast `u10`, `v10`, `t2m`, `d2m`, `sp`, `tp`, `blh`) to the 48 verified coordinates resolves this bottleneck.

## Recommended Next Three Actions

1. **Finish Stage 3 Cleaning & Backend Data Sync:** Create a reproducible cleaning pipeline outputting `data/processed/air_quality_2025_clean.parquet` (with `Flag_*` columns and corrected `BP`), point `backend/src/config/database.ts` `v_aqi_history` to `aqi_history_north_india.parquet`, and replace/gate hardcoded mocks in `PredictivePage.tsx` and `CompliancePage.tsx`.
2. **Resolve Stage 4/5 Data Scope & Weather Alignment:** Decide whether to ingest 2024 + speciated 2017–2024 CPCB data or scope v1 forecasting to 2025 hourly `PM2.5`/`PM10`, and align gridded hourly meteorological reanalysis + PBLH to all 48 coordinates.
3. **Build Stage 6 Feature Pipeline & Stage 8 Time-Split Evaluation Harness:** Implement causal lags, rolling stats, cyclical encodings, and spatial/dispersion features with leakage tests, plus chronological CV + persistence baseline (`MAE`, `RMSE`, `R²`) before benchmarking LightGBM, XGBoost, CatBoost, and Chronos/TimesFM in Stage 7.
