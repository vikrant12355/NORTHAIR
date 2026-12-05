# NorthAir Intelligence — Phase 1: Variable Reliability Assessment

**Audit Date**: November 5, 2026  
**Investigator**: Senior Data Scientist & Environmental Quality Specialist (Antigravity System)  
**Status**: COMPLETE & TRANSPARENTLY DOCUMENTED  

---

## 1. Executive Summary

This report establishes the transparent, evidence-based reliability classification of all 23 measurement parameters in the NorthAir Intelligence platform. Rather than calculating an arbitrary overall data-quality index, each variable is evaluated against its empirical coverage, measurement technology, hardware limitations, and physical plausibility.

---

## 2. Four-Tier Reliability Classification Framework

```text
Data Reliability Classification Tiers:
├── [A] SUITABLE                            : Sufficient coverage (>= 45%), standard units, robust physics.
├── [B] SUITABLE WITH CAUTION               : Usable with documented limitations, moderate missingness (50-70%).
├── [C] REQUIRES INVESTIGATION              : Severe spatial concentration (>70% missing) or localized physics.
└── [D] NOT SUITABLE FOR PRIMARY ANALYSIS   : Severe missingness (>80%), unit mislabeling, or baseline drift.
```

---

## 3. Comprehensive Variable Assessment Catalog

### Tier A: SUITABLE (Primary Analytics & Modeling Core)

#### 1. $\text{PM}_{2.5}\ (\mu\text{g/m}^3)$
- **Classification**: **SUITABLE**
- **Evidence**: 218,917 valid observations across 48 stations (52.06% network completeness). Standard Beta-Attenuation / optical BAM technology.
- **Anomalies / Limitations**: 11 right-censored readings at $999.99\ \mu\text{g/m}^3$ at `site_256`.
- **Recommended Treatment**: Retain all raw values; assign `Flag_PM25_Censored = True` for $x \ge 999.0$. Primary target for statutory NAQI and forecasting models.

#### 2. $\text{PM}_{10}\ (\mu\text{g/m}^3)$
- **Classification**: **SUITABLE**
- **Evidence**: 214,875 valid observations across 48 stations (51.10% completeness). Coarse particulate tracer.
- **Anomalies / Limitations**: 1 right-censored reading at $1,000.00\ \mu\text{g/m}^3$ during post-monsoon peak.
- **Recommended Treatment**: Retain; calculate $\text{PM}_{2.5}/\text{PM}_{10}$ ratio to separate combustion smoke from crustal dust.

#### 3. $\text{NO}_2\ (\mu\text{g/m}^3)$
- **Classification**: **SUITABLE**
- **Evidence**: 215,266 valid observations (51.19% completeness). Reliable gas-phase chemiluminescence.
- **Anomalies / Limitations**: Moderate diurnal spikes during evening rush hour (P99 = $129.4\ \mu\text{g/m}^3$).
- **Recommended Treatment**: Primary gaseous tracer for urban vehicular emissions and photochemical ozone production.

#### 4. $\text{CO}\ (\text{mg/m}^3)$
- **Classification**: **SUITABLE**
- **Evidence**: 220,135 valid observations (52.35% completeness). NDIR optical absorption cell.
- **Anomalies / Limitations**: 10 saturated readings at $10.00\ \text{mg/m}^3$ at `site_5043`. Note unit is $\text{mg/m}^3$.
- **Recommended Treatment**: Never scale by $1,000$ before CPCB NAQI calculation; retain in $\text{mg/m}^3$.

#### 5. $\text{SO}_2\ (\mu\text{g/m}^3)$
- **Classification**: **SUITABLE**
- **Evidence**: 214,642 valid observations (51.04% completeness). UV fluorescence analyzer.
- **Anomalies / Limitations**: Low baseline across urban centers ($13.56\ \mu\text{g/m}^3$ mean); sharp spikes near thermal power plants.
- **Recommended Treatment**: Primary point-source coal combustion and industrial tracer.

#### 6. $\text{Ozone}\ (\mu\text{g/m}^3)$
- **Classification**: **SUITABLE**
- **Evidence**: 208,416 valid observations (49.56% completeness). UV absorption photometry.
- **Anomalies / Limitations**: Pronounced diurnal photochemical cycle (peaks between 13:00 and 16:00 IST).
- **Recommended Treatment**: Use 8-hour rolling average per statutory CPCB guidelines.

#### 7. Cumulative Rainfall (`TOT-RF (mm)`)
- **Classification**: **SUITABLE**
- **Evidence**: 394,200 valid observations (93.75% completeness). Highest temporal coverage in network.
- **Recommended Treatment**: Primary wet-scavenging feature for atmospheric washout modeling.

#### 8. Wind Speed (`WS (m/s)`) & Direction (`WD (deg)`)
- **Classification**: **SUITABLE**
- **Evidence**: ~200,500 valid observations each (47.7% completeness). Ultrasonic anemometry.
- **Recommended Treatment**: Compute Cartesian components $u = -WS \cdot \sin(WD)$ and $v = -WS \cdot \cos(WD)$.

#### 9. Relative Humidity (`RH (%)`)
- **Classification**: **SUITABLE**
- **Evidence**: 180,044 valid observations (42.8% completeness). Range strictly bounded $[0.11, 100.0]$.
- **Recommended Treatment**: Core hygroscopic growth predictor for secondary inorganic aerosol formation.

---

### Tier B: SUITABLE WITH CAUTION (Secondary & Localized Analytics)

#### 10. Nitric Oxide (`NO`) & Reactive Oxides (`NOx`)
- **Classification**: **SUITABLE WITH CAUTION**
- **Evidence**: ~215,000 valid observations. Units in $\mu\text{g/m}^3$ and $\text{ppb}$.
- **Limitations**: High sensitivity to local tailpipe proximity; rapid titration to $\text{NO}_2$.
- **Recommended Treatment**: Use in photochemical ratio analysis ($[\text{NO}]/[\text{NO}_2]$).

#### 11. Ammonia (`NH3 (µg/m³)`)
- **Classification**: **SUITABLE WITH CAUTION**
- **Evidence**: 203,710 valid observations (48.44% completeness).
- **Limitations**: Optical analyzer tape replacement gaps in rural Punjab/Haryana.
- **Recommended Treatment**: Use in regional agricultural fertilizer volatilization studies.

#### 12. Benzene (`Benzene (µg/m³)`) & Toluene (`Toluene (µg/m³)`)
- **Classification**: **SUITABLE WITH CAUTION**
- **Evidence**: ~195,000 valid observations (46% completeness).
- **Limitations**: Gas chromatography FID detectors require manual carrier gas cylinder swaps; periodic multi-day dropouts.
- **Recommended Treatment**: Useful for petrochemical and solvent fingerprinting.

#### 13. Solar Radiation (`SR (W/mt2)`)
- **Classification**: **SUITABLE WITH CAUTION**
- **Evidence**: 170,752 valid observations (40.61% completeness).
- **Limitations**: Zero at night; dust accumulation on pyranometer glass domes in summer.
- **Recommended Treatment**: Valid only for daytime photochemical correlation (06:00 to 18:00 IST).

#### 14. Ambient Temperature (`AT (°C)`)
- **Classification**: **SUITABLE WITH CAUTION**
- **Evidence**: 119,250 valid observations (28.36% completeness). Highly accurate at 28 reporting stations.
- **Limitations**: Omitted from 20 station packages.
- **Recommended Treatment**: Usable for localized thermodynamic correlation; spatial interpolation required for network-wide use.

---

### Tier C: REQUIRES INVESTIGATION (Specialized Research Use Only)

#### 15. Vertical Wind Speed (`VWS (m/s)`)
- **Classification**: **REQUIRES INVESTIGATION**
- **Evidence**: 7,035 valid observations (1.67% completeness). 84.58% negative readings down to $-4.10\ \text{m/s}$.
- **Limitations**: Measured at only 2 stations (`site_5024`, `site_5035`). Aerodynamic mast tilt contamination.
- **Recommended Treatment**: Retain as signed velocity. Valid strictly for hyper-local micrometeorological research at Bahadurgarh and Gurugram.

#### 16. Ethyl-Benzene & MP-Xylene
- **Classification**: **REQUIRES INVESTIGATION**
- **Evidence**: 120,000 valid observations (28.7% completeness). Omitted from 25 stations.
- **Recommended Treatment**: Exclude from general population exposure models.

---

### Tier D: NOT SUITABLE FOR PRIMARY ANALYSIS (Critical Technical Deficiencies)

#### 17. Barometric Pressure (`BP (mmHg)`)
- **Classification**: **NOT SUITABLE FOR PRIMARY ANALYSIS**
- **Evidence**: **81.34% missing across network** (37 out of 48 stations have 0 valid observations). Transmits in raw $\text{hPa}$ despite being labeled $\text{mmHg}$.
- **Limitations**: Severe spatial discontinuity makes network-wide regional mapping or universal ML input invalid.
- **Recommended Treatment**: Exclude from primary air quality dashboards. If utilized locally for the 11 reporting stations, apply mandatory $\text{hPa} \to \text{mmHg}$ conversion ($P \times 0.750062$).

#### 18. Xylene (`Xylene (µg/m³)`)
- **Classification**: **NOT SUITABLE FOR PRIMARY ANALYSIS**
- **Evidence**: **85.73% missingness**. Uncalibrated baseline drift across rural HSPCB monitors.
- **Recommended Treatment**: Exclude from primary index calculations.

