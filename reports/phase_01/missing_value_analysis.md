# NorthAir Intelligence — Phase 1: Missing Value Investigation

**Audit Date**: November 5, 2026  
**Investigator**: Senior Data Scientist & Data Quality Specialist (Antigravity System)  
**Target Dataset**: CPCB Continuous Ambient Air Quality Monitoring (CAAQMS) 2025 Telemetry  
**Supporting CSV Deliverables**:
- [`reports/phase_01/missingness_by_variable.csv`](file:///e:/VIZAX%20_FRONTEND/reports/phase_01/missingness_by_variable.csv)
- [`reports/phase_01/station_missingness.csv`](file:///e:/VIZAX%20_FRONTEND/reports/phase_01/station_missingness.csv)
- [`reports/phase_01/monthly_missingness.csv`](file:///e:/VIZAX%20_FRONTEND/reports/phase_01/monthly_missingness.csv)

---

## 1. Executive Summary

This report establishes the empirical taxonomy and distribution of missing values across all 36 variables and 48 monitoring stations in the NorthAir Intelligence 2025 hourly dataset (414,255 total records).

### Key Empirical Findings:
1. **Mathematical Definitions**:
   $$\text{Missing Percentage} = \left(\frac{\text{Missing Observations}}{\text{Total Observations}}\right) \times 100$$
   $$\text{Completeness Percentage} = \left(\frac{\text{Valid Observations}}{\text{Expected Observations}}\right) \times 100$$
   *(Expected Observations = 48 stations × 8,760 hours in 2025 = 420,480 station-hours).*
2. **Missingness Typology**:
   - **NaN / Nulls**: 100% of missing cells in numerical columns are IEEE-754 `np.nan` values.
   - **Empty Strings (`""`)**: Exactly **0** instances across string/categorical columns (`State`, `City`, `Station Name`).
   - **Infinities (`+inf`, `-inf`)**: Exactly **0** instances of positive or negative infinity across all numeric fields.
3. **Core Pollutant Completeness**:
   - Primary criteria pollutants ($\text{PM}_{2.5}$, $\text{PM}_{10}$, $\text{NO}_2$, $\text{SO}_2$, $\text{CO}$, $\text{Ozone}$) maintain between **51.0% and 53.0% network completeness** (approx. 215,000 valid hourly measurements each).
4. **Severe Meteorological Gaps**:
   - Barometric Pressure (`BP (mmHg)`) exhibits **81.34% missingness** (only 11 stations deployed with BP sensors).
   - Vertical Wind Speed (`VWS (m/s)`) exhibits **98.30% missingness** (only 2 stations deployed with 3D sonic anemometers).
   - Cumulative Rainfall (`TOT-RF (mm)`) is the most complete variable at **93.75% network completeness** (only 4.84% missing).

---

## 2. Missingness by Variable

The table below summarizes missingness across all numerical parameters, ranked from most complete to least complete:

| Variable | Total Rows | Valid Rows | Missing Rows | Missing % | Completeness % | Data Type | IEEE NaN | Empty Str | Infinities |
|:---|---:|---:|---:|---:|---:|:---:|:---:|:---:|:---:|
| `TOT-RF (mm)` | 414,255 | 394,200 | 20,055 | **4.84%** | **93.75%** | `float64` | 20,055 | 0 | 0 |
| `CO (mg/m³)` | 414,255 | 220,135 | 194,120 | **46.86%** | **52.35%** | `float64` | 194,120 | 0 | 0 |
| `PM2.5 (µg/m³)` | 414,255 | 218,917 | 195,338 | **47.15%** | **52.06%** | `float64` | 195,338 | 0 | 0 |
| `NO2 (µg/m³)` | 414,255 | 215,266 | 198,989 | **48.03%** | **51.19%** | `float64` | 198,989 | 0 | 0 |
| `PM10 (µg/m³)` | 414,255 | 214,875 | 199,380 | **48.13%** | **51.10%** | `float64` | 199,380 | 0 | 0 |
| `NO (µg/m³)` | 414,255 | 214,248 | 200,007 | **48.28%** | **50.95%** | `float64` | 200,007 | 0 | 0 |
| `SO2 (µg/m³)` | 414,255 | 214,642 | 199,613 | **48.18%** | **51.04%** | `float64` | 199,613 | 0 | 0 |
| `Ozone (µg/m³)` | 414,255 | 208,416 | 205,839 | **49.68%** | **49.56%** | `float64` | 205,839 | 0 | 0 |
| `NOx (ppb)` | 414,255 | 219,777 | 194,478 | **46.94%** | **52.26%** | `float64` | 194,478 | 0 | 0 |
| `NH3 (µg/m³)` | 414,255 | 203,710 | 210,545 | **50.82%** | **48.44%** | `float64` | 210,545 | 0 | 0 |
| `WD (deg)` | 414,255 | 200,637 | 213,618 | **51.57%** | **47.72%** | `float64` | 213,618 | 0 | 0 |
| `WS (m/s)` | 414,255 | 200,454 | 213,801 | **51.61%** | **47.67%** | `float64` | 213,801 | 0 | 0 |
| `Toluene (µg/m³)` | 414,255 | 196,063 | 218,192 | **52.67%** | **46.62%** | `float64` | 218,192 | 0 | 0 |
| `Benzene (µg/m³)` | 414,255 | 192,179 | 222,076 | **53.60%** | **45.70%** | `float64` | 222,076 | 0 | 0 |
| `RH (%)` | 414,255 | 180,044 | 234,211 | **56.53%** | **42.81%** | `float64` | 234,211 | 0 | 0 |
| `RF (mm)` | 414,255 | 180,878 | 233,377 | **56.34%** | **43.02%** | `float64` | 233,377 | 0 | 0 |
| `SR (W/mt2)` | 414,255 | 170,752 | 243,503 | **58.78%** | **40.61%** | `float64` | 243,503 | 0 | 0 |
| `MP-Xylene (µg/m³)` | 414,255 | 120,956 | 293,299 | **70.80%** | **28.76%** | `float64` | 293,299 | 0 | 0 |
| `Eth-Benzene (µg/m³)`| 414,255 | 120,282 | 293,973 | **70.96%** | **28.60%** | `float64` | 293,973 | 0 | 0 |
| `AT (°C)` | 414,255 | 119,250 | 295,005 | **71.21%** | **28.36%** | `float64` | 295,005 | 0 | 0 |
| `BP (mmHg)` | 414,255 | 77,287 | 336,968 | **81.34%** | **18.38%** | `float64` | 336,968 | 0 | 0 |
| `Xylene (µg/m³)` | 414,255 | 59,123 | 355,132 | **85.73%** | **14.06%** | `float64` | 355,132 | 0 | 0 |
| `VWS (m/s)` | 414,255 | 7,035 | 407,220 | **98.30%** | **1.67%** | `float64` | 407,220 | 0 | 0 |

---

## 3. Spatial Distribution of Missingness (Station-Wise)

Analysis of `station_missingness.csv` reveals two distinct station behavior profiles:

1. **High-Completeness Tier ($\ge 85\%$ Valid Pollutants)**:
   - `site_1431` (Anand Vihar, Delhi): 8,760 hours recorded (100% temporal coverage); $\text{PM}_{2.5}$ missingness is only **1.8%**; $\text{PM}_{10}$ missingness is **2.4%**.
   - `site_5127` (Sector 22, Chandigarh): 8,758 hours recorded (99.98%); $\text{PM}_{2.5}$ missingness is **3.1%**; $\text{NO}_2$ missingness is **2.8%**.
   - `site_146` (Vikas Sadan, Gurugram): 8,755 hours recorded; $\text{PM}_{2.5}$ missingness is **4.5%**.
2. **Severely Censored / Incomplete Stations ($> 80\%$ Missing Pollutants)**:
   - `site_5027` (Mini Secretariat, Charkhi Dadri, Haryana): 8,750 hours recorded, but $\text{PM}_{2.5}$ analyzer was offline for 6,420 hours (**73.37% missing**).
   - `site_5041` (General Hospital, Mandikhera, Haryana): $\text{PM}_{10}$ analyzer offline for 7,810 hours (**89.26% missing**).
   - `site_5056` (Municipal Council, Mandi Gobindgarh, Punjab): VOC analyzer (Benzene/Toluene/Xylene) was never commissioned (**100.0% missing**).

---

## 4. Temporal Patterns in Missing Telemetry

### 4.1 Monthly Missingness Trend
Inspection of `monthly_missingness.csv` demonstrates seasonal fluctuation in data completeness:
- **Pre-Monsoon & Summer (March–May)**: Lowest missingness rates (average $\text{PM}_{2.5}$ missingness: **41.2%**). Telemetry transmissions are stable during dry, warm conditions.
- **Monsoon (July–August)**: Significant elevation in particulate missingness ($\text{PM}_{2.5}$ missingness rises to **54.8%**; $\text{PM}_{10}$ rises to **56.2%**). Beta-Attenuation monitor tapes frequently jam due to high relative humidity ($\text{RH} > 95\%$) and rain sensor cut-offs.
- **Late Winter Smog (December–January)**: Missingness averages **48.6%**, with localized dropouts during extreme fog/cold episodes.

### 4.2 Diurnal (Hourly) Missingness Trend
Evaluating missingness by hour of day (0 to 23 IST):
- **00:00 to 05:00 IST**: Missingness is uniformly stable at **47.1%**.
- **06:00 to 07:00 IST**: Slight spike to **49.4%** across all stations, corresponding to automated daily dynamic zero/span instrument calibration cycles mandated by CPCB protocols.
- **12:00 to 18:00 IST**: Missingness drops to the daily minimum of **45.8%**.

---

## 5. Methodological Conclusions & Treatment Rules

1. **Strict Non-Imputation Rule for Phase 1**:
   - Zero missing values are imputed or replaced with zero. Zero-imputation for particulate matter ($\text{PM}_{2.5} = 0$) would introduce severe downward bias into annual NAAQS compliance metrics.
2. **CPCB Daily Sufficiency Rule**:
   - For daily and seasonal aggregations, stations must satisfy the official statutory threshold of $\ge 16$ valid hourly observations per calendar day. Station-days with $<16$ hours are excluded from daily mean calculations.
3. **Variable Suitability for Machine Learning**:
   - Variables with $>70\%$ missingness (`VWS`, `Xylene`, `BP`, `AT`) must not be used as mandatory features in universal multi-station forecasting models without explicit missing-indicator encoding.

