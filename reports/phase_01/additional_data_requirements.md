# NorthAir Intelligence — Phase 1: Additional Data Requirements & Expansion Strategy

**Audit Date**: November 5, 2026  
**Investigator**: Senior Data Scientist & Environmental Systems Architect (Antigravity System)  
**Status**: STRATEGIC ASSESSMENT COMPLETE (NO EXTERNAL DATA INTEGRATED IN PHASE 1)  

---

## 1. Executive Summary

Based on the empirical findings of Phase 0 and Phase 1, this report provides a structured technical roadmap of external and ancillary datasets required to transition NorthAir Intelligence from a descriptive historical analytics platform into an operational 48-hour forward forecasting and automated policy intelligence engine.

In strict compliance with Phase 1 rules, **zero external data has been downloaded or integrated** at this stage.

---

## 2. Structured Data Requirements Matrix

| # | Data Requirement | Essential / Optional | Target Analysis / Model | Required Temporal Res | Required Spatial Res | Preferred Period |
|:---:|:---|:---:|:---|:---:|:---:|:---:|
| **1** | **Historical Hourly Pollutant Concentrations** | **ESSENTIAL** | Multi-year deep learning & trend modeling | Hourly | Station-level (48 stations) | 2017–2024 |
| **2** | **Direct Coordinate Table Integration** | **ESSENTIAL** | Spatial GIS queries, Kriging, inverse distance weighting | Static | Latitude / Longitude (WGS-84) | Permanent |
| **3** | **Station Operational & Maintenance Logs** | **OPTIONAL** | Sensor fault detection & automated QC | Daily / Event-based | Station-level | 2025–present |
| **4** | **Analyzer Hardware & Instrument Metadata** | **OPTIONAL** | Saturation correction & detector modeling | Static | Analyzer make/model | Permanent |
| **5** | **Zero/Span Instrument Calibration Records** | **OPTIONAL** | Sensor baseline drift correction | Weekly / Monthly | Station-level | 2025–present |
| **6** | **Historical Surface Meteorological Telemetry** | **ESSENTIAL** | Long-term weather-adjusted air quality trends | Hourly | Station-level / $0.1^\circ$ grid | 2017–2024 |
| **7** | **Planetary Boundary Layer Height (PBLH)** | **ESSENTIAL** | Inversion trapping & ventilation modeling | Hourly | $0.25^\circ \times 0.25^\circ$ grid | 2017–present |
| **8** | **Satellite Aerosol Optical Depth (AOD)** | **OPTIONAL** | Spatial gap-filling & transboundary plumes | Daily | $1\text{km} \times 1\text{km}$ (MODIS/MAIAC)| 2020–present |
| **9** | **Satellite Active Fire Radiative Power (FRP)**| **ESSENTIAL** | Post-monsoon biomass burning forecasting | Sub-daily (Overpass) | 375m (VIIRS / MODIS) | 2017–present |

---

## 3. Deep-Dive Requirement Justifications

### 3.1 Requirement 1: Multi-Year Historical Hourly Pollutant Concentrations
- **Why it is needed**: The current historical dataset (`aqi_history_2017_2023.csv`) contains only the single calculated composite AQI number, not the individual raw pollutant species concentrations ($\text{PM}_{2.5}$, $\text{PM}_{10}$, $\text{NO}_2$).
- **Impact**: Without multi-year hourly concentrations, long-term deep learning architectures (e.g. Temporal Convolutional Networks, LSTM) cannot learn historical inter-annual particulate degradation curves.
- **Priority**: **ESSENTIAL** for Phase 3 deep learning.

### 3.2 Requirement 2: Tabular Integration of WGS-84 Coordinates
- **Why it is needed**: While verified WGS-84 coordinates for all 48 stations exist in the backend application layer (`backend/src/services/map.service.ts`), they are absent from the underlying `station_metadata.parquet` tabular file.
- **Impact**: Adding `Latitude` and `Longitude` directly into `data/processed/station_metadata.parquet` in Phase 2 will enable spatial GIS operations directly in Python and DuckDB (e.g., Spatial Kriging, Voronoi tessellation).
- **Priority**: **ESSENTIAL**.

### 3.3 Requirement 6: Historical Meteorological Reanalysis (ERA5)
- **Why it is needed**: Meteorological measurements in the local dataset are limited to 2025. Historical AQI from 2017–2023 has zero meteorological context.
- **Impact**: Weather normalization is required to distinguish policy interventions (e.g., BS-VI fuel adoption, CAQM industrial bans) from meteorologically favorable rain/wind conditions.
- **Priority**: **ESSENTIAL**.

### 3.4 Requirement 7: Planetary Boundary Layer Height (PBLH)
- **Why it is needed**: Ground monitoring stations measure surface concentrations, but pollution dispersion is fundamentally constrained by vertical mixing volume (the Atmospheric Ventilation Coefficient: $\text{Vent} = \text{PBLH} \times \text{WS}_{\text{surface}}$).
- **Impact**: In winter, PBLH collapses from 2,000m at midday to $<100\text{m}$ at night, increasing particulate concentration by $+300\%$ without any increase in emissions. Integrating ERA5 hourly PBLH will dramatically boost $R^2$ in Phase 3 forecasting models.
- **Priority**: **ESSENTIAL**.

### 3.5 Requirement 9: NASA FIRMS Active Fire Radiative Power (FRP)
- **Why it is needed**: Agricultural stubble burning across Punjab and Haryana during late October and November generates dense pyrogenic aerosol plumes transported southeastward into Delhi NCR.
- **Impact**: Adding daily thermal anomaly counts and FRP within 72-hour backward air parcel trajectories (HYSPLIT) is critical for predicting catastrophic post-monsoon smog emergencies.
- **Priority**: **ESSENTIAL**.

