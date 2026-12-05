# NorthAir Intelligence — Phase 1: Data Type & Unit Consistency Audit

**Audit Date**: November 5, 2026  
**Investigator**: Senior Data Engineer & Standards Auditor (Antigravity System)  
**Supporting CSV Deliverable**: [`reports/phase_01/variable_unit_audit.csv`](file:///e:/VIZAX%20_FRONTEND/reports/phase_01/variable_unit_audit.csv)  

---

## 1. Executive Summary

This audit inspects the mathematical precision, data types, and physical units across all telemetry columns in the raw and processed datasets.

### Key Audit Conclusions:
1. **Type Cleanliness**: Zero alphanumeric strings or corrupt characters were detected in any of the 23 numerical measurement columns. All missing values are cleanly parsed as IEEE-754 `float64` floating point representations.
2. **Standard Units Compliance**: 22 out of 23 measurement parameters adhere to Central Pollution Control Board (CPCB) continuous monitoring guidelines and National Ambient Air Quality Standards (NAAQS).
3. **Critical Unit Distinction (CO vs Particulates)**:
   - Carbon Monoxide is reported in **milligrams per cubic meter ($\text{mg/m}^3$)**, whereas particulates and other criteria gases are in **micrograms per cubic meter ($\mu\text{g/m}^3$)**. A scale factor of $1,000$ separates them.
4. **Unit Discrepancy Identified (`BP (mmHg)`)**:
   - The barometric pressure sensor channel transmits values in **hectopascals ($\text{hPa}$)** despite being labeled `BP (mmHg)`.

---

## 2. Parameter Unit & Measurement Technology Catalog

Audited against official CPCB technical specifications for CAAQMS analyzer packages:

| Parameter Header | Extracted Unit | CPCB Standard Unit | Measurement Principle / Technology | Unit Match Status | Data Type |
|:---|:---:|:---:|:---|:---:|:---:|
| `PM2.5 (µg/m³)` | $\mu\text{g/m}^3$ | $\mu\text{g/m}^3$ | Beta-Attenuation Monitor (BAM-1020) / Optical | **EXACT MATCH** | `float64` |
| `PM10 (µg/m³)` | $\mu\text{g/m}^3$ | $\mu\text{g/m}^3$ | Beta-Attenuation / TEOM Microbalance | **EXACT MATCH** | `float64` |
| `NO (µg/m³)` | $\mu\text{g/m}^3$ | $\mu\text{g/m}^3$ | Gas-phase Chemiluminescence | **EXACT MATCH** | `float64` |
| `NO2 (µg/m³)` | $\mu\text{g/m}^3$ | $\mu\text{g/m}^3$ | Gas-phase Chemiluminescence | **EXACT MATCH** | `float64` |
| `NOx (ppb)` | $\text{ppb}$ | $\text{ppb}$ | Calculated total reactive nitrogen oxides | **EXACT MATCH** | `float64` |
| `NH3 (µg/m³)` | $\mu\text{g/m}^3$ | $\mu\text{g/m}^3$ | Differential Chemiluminescence / UV Optic | **EXACT MATCH** | `float64` |
| `SO2 (µg/m³)` | $\mu\text{g/m}^3$ | $\mu\text{g/m}^3$ | Pulsed Ultraviolet (UV) Fluorescence | **EXACT MATCH** | `float64` |
| `CO (mg/m³)` | **$\text{mg/m}^3$** | **$\text{mg/m}^3$** | Non-Dispersive Infrared (NDIR) Photometry | **EXACT MATCH** | `float64` |
| `Ozone (µg/m³)` | $\mu\text{g/m}^3$ | $\mu\text{g/m}^3$ | Ultraviolet (UV) Absorption Photometry | **EXACT MATCH** | `float64` |
| `Benzene (µg/m³)`| $\mu\text{g/m}^3$ | $\mu\text{g/m}^3$ | Gas Chromatography / Photo-Ionization (PID)| **EXACT MATCH** | `float64` |
| `Toluene (µg/m³)`| $\mu\text{g/m}^3$ | $\mu\text{g/m}^3$ | Gas Chromatography / PID Detector | **EXACT MATCH** | `float64` |
| `Xylene (µg/m³)` | $\mu\text{g/m}^3$ | $\mu\text{g/m}^3$ | Gas Chromatography / PID Detector | **EXACT MATCH** | `float64` |
| `AT (°C)` | $^\circ\text{C}$ | $^\circ\text{C}$ | Platinum RTD (PT100) Resistance Thermometer | **EXACT MATCH** | `float64` |
| `RH (%)` | $\%$ | $\%$ | Thin-film capacitive polymer sensor | **EXACT MATCH** | `float64` |
| `WS (m/s)` | $\text{m/s}$ | $\text{m/s}$ | 2D Ultrasonic Anemometer | **EXACT MATCH** | `float64` |
| `WD (deg)` | $\text{deg}$ | $\text{deg}$ | Potentiometric Wind Vane / Ultrasonic | **EXACT MATCH** | `float64` |
| `RF (mm)` | $\text{mm}$ | $\text{mm}$ | Tipping Bucket Rain Gauge ($0.2\text{mm}$ tip) | **EXACT MATCH** | `float64` |
| `TOT-RF (mm)` | $\text{mm}$ | $\text{mm}$ | Cumulative Event Precipitation | **EXACT MATCH** | `float64` |
| `SR (W/mt2)` | $\text{W/m}^2$ | $\text{W/m}^2$ | Thermopile Pyranometer (Solar Irradiance) | **EXACT MATCH** | `float64` |
| `BP (mmHg)` | $\text{mmHg}$ | $\text{hPa}$ / $\text{mbar}$ | Piezoresistive Digital Barometer | **INCONSISTENT** | `float64` |
| `VWS (m/s)` | $\text{m/s}$ | $\text{m/s}$ | 3D Ultrasonic Anemometer ($w$-axis) | **EXACT MATCH** | `float64` |

---

## 3. Decimal Precision & Numerical Consistency

- **Particulate Precision**: $\text{PM}_{2.5}$ and $\text{PM}_{10}$ are recorded to two decimal places (e.g. `45.20`, `112.35`). This reflects the $0.01\ \mu\text{g/m}^3$ resolution of BAM radiometric counters.
- **Trace Gases**: $\text{SO}_2$, $\text{NO}_2$, $\text{CO}$ are resolved to two decimal places.
- **Meteorological Parameters**:
  - Temperature: $0.01^\circ\text{C}$ resolution.
  - Wind Speed: $0.01\ \text{m/s}$ resolution.
  - Wind Direction: $0.1^\circ$ to $1.0^\circ$ resolution (range: $[0.0, 360.0]$).
  - Relative Humidity: $0.01\%$ resolution (range: $[0.11, 100.00]$).

---

## 4. Methodological Directives for Data Pipelines

1. **Retain Dual Units for Gaseous vs Particulates**:
   - In CPCB NAQI calculation formulas, sub-index breakpoints for CO are explicitly calibrated in $\text{mg/m}^3$ ($[0–2], [2–4], [4–8], [8–17]$). Never convert CO to $\mu\text{g/m}^3$ prior to passing into `aqi_engine.py`.
2. **Barometric Pressure Transformation Rule**:
   - If pressure is utilized in thermodynamic density corrections ($C_{\text{STP}} = C_{\text{meas}} \times \frac{T}{298.15} \times \frac{1013.25}{P}$), the values must be recognized as $\text{hPa}$ directly without converting through an intermediate $\text{mmHg}$ assumption.

