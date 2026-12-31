# Learning Notes

## 2026-12-27 — NorthAir next steps

Reviewing the project README today, a few useful follow-ups stand out:

- Add a short troubleshooting note for the most common local setup issues (missing `.env` values, ports already in use, and DuckDB file locks).
- Document one example API request and response for the station/AQI endpoints, so a new contributor can verify the backend without reading the dashboard code first.
- Note which data files are required locally versus optional, and what the dashboard shows when live CPCB data is unavailable.

Keeping these notes here so the next work session can start from a clear, small checklist instead of re-reading the whole README.


## 2026-12-31 — Interpreting AQI alongside its context

A single AQI number is easiest to misread when it is separated from where and when it was measured. NorthAir's README notes that AQI follows the CPCB 0–500 scale and that PM2.5 is the dominant pollutant in the dataset, so a useful check before drawing conclusions is:

- Note the station and timestamp, not just the headline AQI — nearby stations can legitimately differ.
- Check whether the value is live, historical, or a forecast estimate, since the README treats these differently.
- Remember the stated limits: coverage depends on the 48 CAAQMS stations in the dataset, and readings can lag or be missing when source data is unavailable.
- Verify health-relevant decisions against official CPCB guidance rather than this dashboard alone.

Keeping that context next to the number makes comparisons between cities and days much more honest.
