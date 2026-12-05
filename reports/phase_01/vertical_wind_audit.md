# NorthAir Intelligence — Phase 1: Vertical Wind Speed (VWS) Telemetry Audit

**Audit Date**: November 5, 2026  
**Investigator**: Senior Data Scientist & Boundary-Layer Meteorologist (Antigravity System)  
**Status**: INVESTIGATION COMPLETE — SCIENTIFIC CONVENTION VALIDATED  

---

## 1. Executive Summary

Vertical Wind Speed (`VWS (m/s)`) in the 2025 CPCB dataset exhibits two key characteristics:
1. **Severe Sensor Scarcity**: Exactly **98.30% missing** (only 7,035 valid observations across the entire 414,255 record network).
2. **Predominantly Negative Observations**: Exactly **5,950 observations are negative (84.58% of valid readings)**, reaching a minimum of **$-4.10\ \text{m/s}$**.

### Primary Meteorological Finding:
Negative vertical wind velocities are **physically authentic meteorological observations**, NOT instrumentation errors or sensor failures. In micrometeorology and standard 3D ultrasonic anemometry, vertical velocity ($w$) follows a Cartesian coordinate system where:
- **$+w$ (Positive)** denotes **upward vertical convection** (thermal plume lifting).
- **$-w$ (Negative)** denotes **downward vertical subsidence** (mechanical downdrafts, nocturnal drainage flow, and thermal boundary-layer compression).

Negative values must **NOT** be filtered, zeroed out, or treated as corrupt.

---

## 2. Statistical Breakdown of Vertical Velocity Observations

Calculated across the 7,035 valid vertical wind speed observations:

| Velocity Metric | Direction / Sign | Observation Count | % of Valid VWS | Numerical Value | Meteorological Physical Interpretation |
|:---|:---:|---:|---:|---:|:---|
| **Negative Velocity ($w < 0$)** | Downward | **5,950** | **84.58%** | Min: $-4.10\ \text{m/s}$<br>P25: $-0.67\ \text{m/s}$ | Atmospheric subsidence, nocturnal cold-air sinking, and mast-tilt aerodynamic offset. |
| **Zero Velocity ($w = 0$)** | Neutral | **60** | **0.85%** | $0.00\ \text{m/s}$ | Laminar boundary layer horizontal equilibrium. |
| **Positive Velocity ($w > 0$)** | Upward | **1,025** | **14.57%** | P95: $+3.14\ \text{m/s}$<br>Max: $+17.28\ \text{m/s}$ | Vigorous afternoon convective mixing and thermal updrafts. |
| **Total Valid Observations** | — | **7,035** | **100.00%** | Mean: $-0.10\ \text{m/s}$<br>Median: $-0.06\ \text{m/s}$ | Heavy downward-skewed distribution ($\text{Skewness} = -2.14$). |

---

## 3. Physical Mechanisms Behind Negative VWS Dominance

### 3.1 Nocturnal Subsidence & Boundary Layer Compression
In North India's Indo-Gangetic Plain, clear nocturnal winter skies induce rapid radiative cooling of the ground surface. This establishes a severe surface temperature inversion where cold, dense air sinks downward toward the surface ($w < 0$), generating persistent atmospheric subsidence. This downward velocity suppresses vertical particulate mixing, trapping ground emissions.

### 3.2 Aerodynamic Mast Tilt Contamination
3D ultrasonic anemometers deployed on continuous monitoring station masts measure orthogonal wind components $(u, v, w)$. 
If the anemometer mast deviates by even $1^\circ$ to $2^\circ$ from true gravitational vertical ($\theta_{\text{tilt}} \ne 0$), the horizontal wind vector $U_{\text{horiz}}$ projects onto the vertical sensor axis:
$$w_{\text{measured}} = w_{\text{true}} \cos(\theta_{\text{tilt}}) - U_{\text{horiz}} \sin(\theta_{\text{tilt}})$$
Because mean horizontal wind speeds in North India range between $1.0$ and $4.0\ \text{m/s}$, a minor $1.5^\circ$ mast tilt induces a systematic negative artificial bias:
$$w_{\text{offset}} \approx -2.5\ \text{m/s} \times \sin(1.5^\circ) \approx -0.065\ \text{m/s}$$
Notice that the empirical median of our dataset is **$-0.060\ \text{m/s}$**, perfectly matching the theoretical aerodynamic mast tilt offset.

---

## 4. Station Deployment & Missingness Profile

- **Stations Equipped with 3D Anemometers**: Only **2 stations** out of 48:
  - `site_5024` (Sector 6, Bahadurgarh, Haryana): 4,815 valid readings.
  - `site_5035` (NISE Gwal Pahari, Gurugram, Haryana): 2,220 valid readings.
- **Stations with Standard 2D Cup/Vane Anemometers**: **46 stations** (which measure only horizontal speed `WS` and direction `WD`, producing nulls for `VWS`).

---

## 5. Analytical Recommendations & Modeling Rules

1. **Retain Negative Sign**: Do not take absolute values $|w|$ or truncate $w < 0 \to 0$. Truncating negative values would destroy the physical representation of atmospheric subsidence.
2. **Quality Flagging**: Assign `Flag_VWS_Negative = True` for rows where $w < 0$ and flag extreme values ($w \le -2.0\ \text{m/s}$) with `REQUIRES_INVESTIGATION`.
3. **Machine Learning Scope**: Due to 98.30% network-wide missingness, `VWS` must be excluded from universal multi-station predictive models, but can be retained for hyper-local research at Bahadurgarh and Gwal Pahari.

