# NorthAir Intelligence — ML Model & Evaluation Status

**Audit Date:** 2026-12-05  
**Scope:** Stages 6 (Feature Engineering), 7 (Advanced Model Development), 8 (Model Evaluation), and 9 (Production Forecasting).

---

## 1. Summary Verdict

**Zero machine-learning or time-series forecasting models have been trained, saved, evaluated, or integrated into the platform.**

* **Stage 6 (Feature Engineering):** `NOT STARTED`
* **Stage 7 (Advanced Model Development):** `NOT STARTED`
* **Stage 8 (Model Evaluation):** `NOT STARTED`
* **Stage 9 (Production Forecasting):** `NOT STARTED`

---

## 2. Dependency & Artifact Inspection

* **`requirements.txt`:** Contains only data processing, visualization, notebook, and test libraries (`pandas`, `numpy`, `scipy`, `pyarrow`, `matplotlib`, `seaborn`, `plotly`, `jupyter`, `ipykernel`, `nbformat`, `pytest`).
* **Searched Libraries:** `lightgbm`, `catboost`, `xgboost`, `timesfm`, `chronos`, `scikit-learn`, `torch`, `joblib`, `pickle`, `onnx` — **0 occurrences** in `requirements.txt`, `src/`, `scripts/`, `backend/`, or `frontend/`.
* **Saved Model Artifacts:** **0** model files (`.pkl`, `.joblib`, `.onnx`, `.cbm`, `.pt`, or booster `.json`) exist in the repository.

---

## 3. Clarification on Existing Rolling & Predictive Components

1. **`src/northair/analytics/aqi_engine.py`:** Implements CPCB 24-hour (`PM2.5`, `PM10`, `NO2`, `NH3`, `SO2`) and 8-hour (`CO`, `Ozone`) rolling averages strictly for statutory AQI sub-index calculation — **not** causal ML forecasting features.
2. **`frontend/src/pages/predictive/PredictivePage.tsx`:** Displays a UI labeled *"Predictive Intelligence"* with a 24-hour projection chart and KPI cards (`1,840 m²/s`, `87.4%`, `220 meters`, `Delhi NCR (Bawana / Anand Vihar)`). Source inspection confirms **all values are hardcoded JavaScript constants** with zero backend API calls or model backing.

---

## 4. Model Evaluation & Production Forecasting Gaps

* **Missing Evaluation Harness (Stage 8):** No chronological train/validation/test splitters, no persistence baseline, no `MAE`/`RMSE`/`R²` metrics, no station-level/seasonal/extreme-event holdout breakdowns, no horizon comparisons (`+1h` to `+48h`), and no inference latency benchmarks.
* **Missing Production Forecasting (Stage 9):** [`backend/src/routes/index.ts`](file:///e:/VIZAX%20_FRONTEND/backend/src/routes/index.ts) exposes 0 forecasting endpoints (`/api/forecasts` returns HTTP `404`), with no prediction storage, model versioning, or drift monitoring.
