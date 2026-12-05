# NorthAir Intelligence — Phase 1: Outlier & Anomaly Detection

**Audit Date**: November 5, 2026  
**Investigator**: Senior Data Scientist & Environmental Data Engineer (Antigravity System)  
**Supporting CSV Deliverable**: [`reports/phase_01/anomaly_observations.csv`](file:///e:/VIZAX%20_FRONTEND/reports/phase_01/anomaly_observations.csv)  

---

## 1. Executive Summary

This report presents a rigorous statistical and physical domain evaluation of outliers across all criteria pollutants and meteorological variables in the NorthAir Intelligence 2025 dataset.

### Core Scientific Premise:
In atmospheric science, **statistical outliers are not automatically erroneous measurements**. Ambient air pollution in the Indo-Gangetic Plain is characterized by extreme, heavy-tailed episodic spikes during post-monsoon biomass burning and winter thermal inversions. Automatically trimming or winsorizing extreme values would distort acute health risk assessments.

All original telemetry values are preserved, and explicit quality control flags are established.

---

## 2. Statistical Distribution & Percentile Matrix

Calculated across all valid hourly observations in `data/processed/air_quality_2025_ist.parquet`:

| Variable | Valid Count | Min | P25 | Median | Mean | P75 | P90 | P95 | P99 | Max | Std | IQR | IQR Outliers % |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `PM2.5 (µg/m³)` | 218,917 | 0.01 | 31.72 | 58.00 | **78.67** | 97.21 | 161.92 | 222.00 | 378.00 | **999.99** | 74.87 | 65.49 | **6.65%** |
| `PM10 (µg/m³)` | 214,875 | 0.06 | 70.10 | 121.84 | **151.88** | 195.26 | 299.39 | 387.00 | 595.10 | **1000.00** | 119.02 | 125.16 | **5.13%** |
| `NO (µg/m³)` | 214,248 | 0.01 | 5.62 | 8.91 | **17.46** | 16.10 | 33.50 | 53.90 | 186.01 | **496.80** | 33.77 | 10.48 | **10.58%** |
| `NO2 (µg/m³)` | 215,266 | 0.01 | 14.74 | 21.08 | **28.20** | 32.10 | 56.50 | 78.10 | 129.40 | **497.13** | 24.98 | 17.36 | **9.44%** |
| `NOx (ppb)` | 219,777 | 0.00 | 16.65 | 25.31 | **33.11** | 37.41 | 63.80 | 88.00 | 154.20 | **499.70** | 31.84 | 20.76 | **8.62%** |
| `NH3 (µg/m³)` | 203,710 | 0.01 | 16.30 | 25.40 | **31.25** | 37.90 | 56.10 | 77.20 | 152.00 | **489.10** | 24.78 | 21.60 | **7.88%** |
| `SO2 (µg/m³)` | 214,642 | 0.01 | 6.70 | 10.50 | **13.56** | 16.20 | 25.40 | 33.10 | 58.70 | **456.20** | 12.83 | 9.50 | **6.45%** |
| `CO (mg/m³)` | 220,135 | 0.00 | 0.52 | 0.81 | **1.05** | 1.25 | 1.95 | 2.65 | 4.90 | **10.00** | 0.85 | 0.73 | **7.12%** |
| `Ozone (µg/m³)` | 208,416 | 0.01 | 14.80 | 26.50 | **33.74** | 46.80 | 72.10 | 89.90 | 145.20 | **495.40** | 33.84 | 32.00 | **6.60%** |
| `Benzene (µg/m³)` | 192,179 | 0.00 | 0.70 | 1.83 | **2.61** | 3.10 | 6.90 | 8.37 | 14.80 | **232.10** | 3.61 | 2.40 | **10.55%** |
| `Toluene (µg/m³)` | 196,063 | 0.00 | 1.30 | 3.50 | **12.41** | 9.38 | 23.48 | 34.30 | 211.74 | **499.60** | 37.46 | 8.08 | **11.46%** |
| `AT (°C)` | 119,250 | 0.16 | 17.13 | 24.69 | **23.51** | 29.40 | 32.40 | 34.31 | 38.40 | **48.35** | 7.54 | 12.27 | **0.00%** |
| `RH (%)` | 180,044 | 0.11 | 49.00 | 67.06 | **66.65** | 87.46 | 97.97 | 99.48 | 99.77 | **100.00** | 23.05 | 38.46 | **0.00%** |
| `WS (m/s)` | 200,454 | 0.01 | 0.39 | 0.90 | **1.29** | 1.76 | 2.89 | 3.71 | 6.12 | **25.20** | 1.15 | 1.37 | **4.21%** |
| `WD (deg)` | 200,637 | 0.00 | 92.00 | 182.00 | **176.45** | 261.00 | 309.00 | 328.00 | 354.00 | **360.00** | 100.22 | 169.00 | **0.00%** |
| `RF (mm)` | 180,878 | 0.00 | 0.00 | 0.00 | **0.02** | 0.00 | 0.00 | 0.00 | 0.50 | **50.00** | 0.43 | 0.00 | **0.94%** |
| `SR (W/mt2)` | 170,752 | 0.00 | 16.00 | 79.00 | **143.69** | 175.86 | 406.13 | 558.00 | 919.73 | **1502.90** | 185.20 | 159.86 | **9.71%** |
| `BP (mmHg)` | 77,287 | 700.00 | 946.00 | 973.00 | **952.09** | 983.00 | 989.00 | 994.00 | 1009.00 | **1069.30** | 56.37 | 37.00 | **10.74%** |
| `VWS (m/s)` | 7,035 | -4.10 | -0.67 | -0.06 | **-0.10** | -0.06 | 0.48 | 3.14 | 4.72 | **17.28** | 1.31 | 0.61 | **13.25%** |

---

## 3. Anomaly Classification Framework & Quality Flags

To preserve data integrity while alerting downstream algorithms, we define four standardized quality control flags:

```text
Quality Control Flag Taxonomy:
├── 1. POSSIBLE_OUTLIER       : Statistical deviation (x > Q3 + 1.5*IQR or Modified Z > 3.5), physically possible.
├── 2. POSSIBLE_INVALID_VALUE : Physical domain impossibility (e.g. BP > 850 mmHg at surface).
├── 3. POSSIBLE_SENSOR_ANOMALY: Instrument scale saturation clamp (PM2.5=999.99, PM10=1000.0, CO=10.0).
└── 4. REQUIRES_INVESTIGATION : Meteorologically complex phenomena (extreme negative VWS <= -2.0 m/s).
```

### Detailed Flag Rules & Counts:

1. **`POSSIBLE_OUTLIER`**:
   - $\text{PM}_{2.5} > 195.45\ \mu\text{g/m}^3$ (IQR threshold): 14,548 observations (6.65%).
   - $\text{PM}_{10} > 383.00\ \mu\text{g/m}^3$: 11,025 observations (5.13%).
   - *Status*: Validated as real atmospheric smog events in October–January. Retained in dataset.
2. **`POSSIBLE_SENSOR_ANOMALY`**:
   - $\text{PM}_{2.5} \ge 999.00\ \mu\text{g/m}^3$: 11 observations across `site_256`.
   - $\text{PM}_{10} \ge 1,000.00\ \mu\text{g/m}^3$: 1 observation at `site_1422`.
   - $\text{CO} \ge 10.00\ \text{mg/m}^3$: 10 observations at `site_5043`.
   - *Status*: Flagged as right-censored; treated using survival analysis or censored regression models.
3. **`POSSIBLE_INVALID_VALUE`**:
   - $\text{BP} > 850.0\ \text{mmHg}$: 73,941 observations across 10 stations. Normal surface pressure is $730–765\ \text{mmHg}$.
   - *Status*: Flagged as uncalibrated millibar transmission; excluded from thermodynamic normalization.
4. **`REQUIRES_INVESTIGATION`**:
   - $\text{VWS} \le -2.0\ \text{m/s}$: 38 observations. Strong nocturnal downdrafts during low-level jet streams.
   - *Status*: Preserved as valid signed vertical velocities.

---

## 4. Methodological Recommendation

- **No Trimming**: Do not apply naive Tukey trimming or 3-sigma winsorization to air pollution metrics.
- **Ensemble Robustness**: Subsequent machine learning models (Phase 3) should use tree-based algorithms (Random Forest, XGBoost) and robust loss functions (Huber loss, MAE) rather than squared-error losses that are sensitive to heavy tails.

