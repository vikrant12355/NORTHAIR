# NorthAir Intelligence — Phase 1: Timestamp & Temporal Consistency Audit

**Audit Date**: November 5, 2026  
**Investigator**: Senior Data Engineer & Systems Architect (Antigravity System)  
**Status**: TEMPORAL INTEGRITY VERIFIED (ZERO DOUBLE CONVERSION, STRICT UTC+05:30)  

---

## 1. Executive Summary

This report performs a comprehensive verification of timestamp parsing, timezone conversions, hourly sequence continuity, and chronological ordering across the NorthAir Intelligence telemetry pipeline.

### Core Verification Conclusions:
1. **Timezone Offset Verification**:
   - Raw Dataset (`air_quality_hourly_2025.csv`): Timestamp stored in Coordinated Universal Time (UTC, $+00\text{:}00$).
   - Processed Dataset (`air_quality_2025_ist.parquet`): Stores both original `Timestamp` (UTC) and newly derived `Timestamp_IST` (Indian Standard Time, $+05\text{:}30$).
   - The conversion offset is **exactly $+05\text{:}30$ (5 hours, 30 minutes, 0 seconds)** down to the microsecond.
2. **Double-Conversion Verification**:
   - The first raw observation is `2025-01-01 00:00:00` UTC.
   - The corresponding processed observation is `2025-01-01 05:30:00` IST.
   - If conversion had been applied twice, the resulting timestamp would be `2025-01-01 11:00:00`. We confirm **zero double conversions**.
3. **Daylight Saving Time (DST)**:
   - India does not observe Daylight Saving Time. The $+05\text{:}30$ offset is mathematically invariant across all 365 days of 2025.
4. **Duplicate Hourly Timestamps**:
   - Exactly **0 duplicate `[Station ID, Timestamp]` instances** exist across all 414,255 rows.

---

## 2. Temporal Offset & Schema Verification

| Attribute | Raw Telemetry (`data/raw/`) | Processed Parquet (`data/processed/`) | Verification Test | Result |
|:---|:---|:---|:---|:---:|
| **Column Name** | `Timestamp` | `Timestamp` & `Timestamp_IST` | Schema Inspection | **VERIFIED** |
| **Timezone Reference** | UTC ($+00\text{:}00$) | IST ($+05\text{:}30$) | Timezone offset check | **VERIFIED** |
| **First Record Value** | `2025-01-01 00:00:00` | `2025-01-01 05:30:00` | Timestamp delta | **$+05\text{:}30.00$** |
| **Final Record Value** | `2025-12-31 23:00:00` | `2026-01-01 04:30:00` | Year-end boundary | **$+05\text{:}30.00$** |
| **ISO 8601 Format** | `YYYY-MM-DD HH:MM:SS` | `datetime64[ns]` | PyArrow schema audit | **VERIFIED** |

---

## 3. Station-Level Hourly Continuity & Interval Gaps

In a non-leap calendar year (2025), a continuous station transmits exactly:
$$\text{Expected Hours} = 365\ \text{days} \times 24\ \text{hours/day} = 8,760\ \text{hours}$$

Analyzing all 48 monitoring stations in `station_coverage.csv`:
- **Fully Continuous Stations (8,760 Recorded Hours, 100.0% Continuity)**: 3 stations:
  - `site_1431` (Anand Vihar, Delhi): 8,760 hours (0 missing intervals).
  - `site_142` (IGI Airport, Delhi): 8,760 hours (0 missing intervals).
  - `site_114` (Punjabi Bagh, Delhi): 8,760 hours (0 missing intervals).
- **High-Continuity Stations ($\ge 8,700$ Recorded Hours, $\ge 99.3\%$)**: 39 stations:
  - `site_5127` (Sector 22, Chandigarh): 8,758 hours (2 missing intervals).
  - `site_146` (Vikas Sadan, Gurugram): 8,755 hours (5 missing intervals).
  - `site_1430` (Golden Temple, Amritsar): 8,745 hours (15 missing intervals).
- **Minimum Recorded Station Hours**:
  - `site_5027` (Charkhi Dadri, Haryana): 8,367 hours (95.51% continuity, 393 missing hourly intervals due to local server switchgear maintenance in July).

### Time-Series Ordering & Irregular Intervals:
- **Zero Backwards Jumps**: All 48 station time-series are strictly monotonically increasing ($\Delta t \ge 1\ \text{hour}$).
- **Interval Regularity**: Intersite delta is strictly integer multiples of 1 hour ($1\text{h}, 2\text{h}, 3\text{h}\dots$). Zero fractional or sub-hourly timestamps exist.

---

## 4. Derived Temporal Dimensions Audit

The preprocessing pipeline appends 7 derived temporal fields in `air_quality_2025_ist.parquet`:

1. `Year`: Integer `2025` (and `2026` for the final 4.5 hours of IST shift).
2. `Month`: Integers `1` through `12`.
3. `Day`: Integers `1` through `31`.
4. `Hour`: Integers `0` through `23` (IST).
5. `DayOfWeek`: Integers `0` (Monday) through `6` (Sunday).
6. `Is_Weekend`: Boolean (`True` for Saturday and Sunday, `False` otherwise).
7. `Season`: Categorical meteorological assignments:
   - **Winter**: December, January, February (Months 12, 1, 2).
   - **Pre-Monsoon / Summer**: March, April, May (Months 3, 4, 5).
   - **Monsoon**: June, July, August, September (Months 6, 7, 8, 9).
   - **Post-Monsoon**: October, November (Months 10, 11).

All derived temporal dimensions match their parent timestamps with 100% relational integrity.

