# NorthAir Intelligence — Phase 2: Temporal Station Identity Report

**Document ID:** `NAI-P02-TMP-01`  
**Execution Date:** 2026-11-12  
**Temporal Span:** 2017-01-01 to 2026-01-01 (9 Years)  
**Investigator:** Environmental Data Scientist & Statistical Researcher.  

---

## 1. Executive Summary

This report analyzes the temporal continuity, operational lifecycles, and chronological consistency of the 48 monitoring stations comprising NorthAir Intelligence.

A rigorous temporal audit confirms:
* **Zero Decommissioned Stations**: All 41 North Indian stations active in the 2017–2023 historical archive continued operating continuously into 2025.
* **Seven Post-2023 Additions**: 7 new monitoring stations (6 Delhi DPCC + 1 Panchgaon IITM) were integrated post-2023, expanding the target network from 41 to 48 stations ($+17.1\%$ network growth).
* **Zero Temporal Collisions**: Disambiguation of multiplexed historical station IDs resolves 42,257 duplicate daily records, restoring perfect 1:1 temporal uniqueness across $1,753,416$ hourly historical observations.

---

## 2. Station Operational Lifecycles & Cohort Analysis

The 48 network stations partition into two distinct operational cohorts based on commissioning history:

```mermaid
timeline
    title NorthAir Intelligence Network Temporal Expansion
    2017 : Cohort 1 Genesis (Vikas Sadan, Sec-16A Faridabad, Amritsar, Ludhiana, etc.)
    2018 - 2020 : Cohort 1 Expansion (Faridabad NIT, Gurugram Sec-51, Mandikhera, Jind, Hisar)
    2021 - 2022 : Cohort 1 Completion (Chandigarh Sec-22 & Sec-53, Charkhi Dadri)
    2023 : Historical Baseline Complete (41 North Indian Stations Active)
    2024 - 2025 : Cohort 2 Integration (6 Delhi DPCC Stations + Amity Panchgaon -> 48 Stations)
```

### 2.1 Cohort 1: Longitudinal Stations (41 Stations)
* **Active Window**: 2017-01-01 (or local commissioning date) through 2025-12-31+.
* **Historical Observation Count**: $1,753,416$ hourly records ($73,059$ station-days).
* **2025 Observation Count**: $353,655$ hourly records ($41 \times 8,760 \times \text{completeness}$).
* **Longest Continuous Baselines**:
  * `site_256` (Golden Temple, Amritsar): Active since 2017-01-01 ($56,784$ historical hours).
  * `site_253` (PAU, Ludhiana): Active since 2017-01-01 ($56,280$ historical hours).
  * `site_146` (Vikas Sadan, Gurugram): Active since 2017-01-01 ($56,208$ historical hours).
  * `site_263` (Sector-16A, Faridabad): Active since 2017-01-01 ($54,984$ historical hours).
* **Scientific Utility**: These 41 stations form the gold-standard backbone for long-term multi-year trend analysis, compound annual growth rate (CAGR) calculations, and climatological baseline modeling.

### 2.2 Cohort 2: Modern Expansion Stations (7 Stations)
* **Active Window**: 2025-01-01 through 2025-12-31+.
* **Historical Records (2017–2023)**: Exactly **0 records**.
* **2025 Records**: $60,600$ hourly records ($7 \times 8,760$ potential hours).
* **Station Directory**:
  1. `site_1420`: Ashok Vihar, Delhi - DPCC ($8,760$ hours in 2025)
  2. `site_1422`: Dwarka-Sector 8, Delhi - DPCC ($8,760$ hours in 2025)
  3. `site_1426`: Narela, Delhi - DPCC ($8,760$ hours in 2025)
  4. `site_1429`: Nehru Nagar, Delhi - DPCC ($8,760$ hours in 2025)
  5. `site_1431`: Patparganj, Delhi - DPCC ($8,760$ hours in 2025)
  6. `site_1434`: Wazirpur, Delhi - DPCC ($8,760$ hours in 2025)
  7. `site_6011`: Amity University, Panchgaon - IITM ($8,760$ hours in 2025)
* **Scientific Utility**: Provides dense intra-urban resolution for the Delhi National Capital Region and rural background modeling in southern Haryana for 2025. When conducting 2017–2025 longitudinal comparisons, Cohort 2 stations must be treated as a separate post-expansion partition to avoid survivorship/compositional bias.

---

## 3. Disambiguation of Historical Concurrent Records

The historical multiplexing of Station IDs produced artificial timestamp collisions where multiple distinct stations recorded simultaneously under a shared ID. The table below details the temporal concurrency resolved by our crosswalk:

| Multiplexed Station ID | City / Domain | Physical Stations Combined | Historical Date Range | Maximum Concurrency | Total Overlapping Hours Resolved |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **`site_5341`** | Faridabad, Haryana | 4 HSPCB Stations | 2020-03-03 to 2023-12-31 | 4 Stations | $33,048$ hours |
| **`site_5344`** | Gurugram, Haryana | 4 HSPCB/IMD Stations | 2018-11-03 to 2023-12-31 | 4 Stations | $43,680$ hours |
| **`site_5582`** | Chandigarh UT | 3 CPCC Stations | 2019-08-01 to 2023-12-31 | 3 Stations | $21,024$ hours |
| **`site_5046`** | Multi-State / Haryana | 3 Target / 37 Non-Target | 2017-10-01 to 2023-12-31 | 39 Stations | $53,952$ hours |

### Resolution Impact
* **Pre-Resolution**: The 42,257 duplicate `[Station ID, Date]` pairs corrupted time-series forecasting models and produced invalid aggregations.
* **Post-Resolution**: With each observation assigned its canonical `Canonical_Station_ID`, temporal duplicates drop to **exactly 0**. Every hour in the 9-year record has a unique `(Canonical_Station_ID, Date, Hour)` key.

---

## 4. Operational Gaps & Maintenance Windows

We evaluated whether stations experienced extended operational shutdowns (>30 consecutive days of missing data) during their operational lifecycles:

1. **COVID-19 Lockdown (March–May 2020)**:
   * Telemetry continued streaming from continuous beta-attenuation monitors (BAM) across all 41 stations with $<3\%$ data interruption, confirming automated telemetry resilience.
2. **Monsoon Optical Sensor Servicing (July–August)**:
   * Periodic 2–5 day calibration outages observed across rural Haryana stations (`site_5054` Fatehabad, `site_5055` Mandikhera) during peak monsoon relative humidity events ($RH > 90\%$).
3. **No Terminal Decommissioning**:
   * No station in the 48-station registry suffered permanent shutdown or relocation between 2017 and 2025.

---

## 5. Guidelines for Downstream Longitudinal Analytics

1. **For 2017–2025 Long-Term Trajectory Analytics**:
   * Restrict spatial comparisons to **Cohort 1 (the 41 continuous stations)** to ensure geographic apples-to-apples consistency.
2. **For 2025 Current-Year Spatial Interpolation & Hotspot Identification**:
   * Utilize **all 48 canonical stations** for maximum spatial density and boundary-layer precision.
3. **For Multi-State Out-of-Region Records**:
   * The 37 non-target stations ($712,440$ rows) must remain excluded from North Indian regional aggregations.

