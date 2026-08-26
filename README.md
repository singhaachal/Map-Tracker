# J.Klos Fine Jewelers — Google Maps Local Rank Grid Tracking System

A production-grade Python-based Local SEO and Google Maps Rank Grid Tracking System built specifically for **J.Klos Fine Jewelers** in **Nolensville, Tennessee**.

See detailed documentation and setup instructions in [jklos_maps_tracker/README.md](jklos_maps_tracker/README.md).

## Quick Start CLI Commands

```bash
# 1. View 7x7 Geographic Coordinate Grid Matrix
python main.py --grid

# 2. Run Fast Test Suite (3x3 grid, mock API)
python main.py --test

# 3. Run Full 7x7 Monthly Rank Tracking (980 Live Searches)
python main.py --run

# 4. Run Full 7x7 Dry-Run Simulation (Offline Mock Data)
python main.py --dry-run

# 5. Generate Reports from Existing Database
python main.py --report

# 6. Generate Reports for Specific Month
python main.py --month 2026-08
```

## Tracked 20 High-Intent Search Queries
**Near-Me Keywords (15):** Jewelry stores near me · Jeweler near me · Fine jewelry store near me · Engagement rings near me · Diamond engagement rings near me · Custom engagement rings near me · Wedding bands near me · Custom jewelry near me · Custom jeweler near me · Jewelry repair near me · Ring resizing near me · Lab-grown diamonds near me · Natural diamonds near me · Gold buyer near me · Sell gold near me

**Nolensville Keywords (5):** Jewelry store Nolensville TN · Engagement rings Nolensville TN · Custom jewelry Nolensville TN · Jewelry repair Nolensville TN · Gold buyer Nolensville TN

Full list lives in `DEFAULT_KEYWORDS` in `jklos_maps_tracker/config.py`.

## Generated Outputs
- **HTML Dashboard:** `monthly_report/YYYY-MM/report.html`
- **Excel Workbook:** `monthly_report/YYYY-MM/report.xlsx`
- **6 CSV Reports:** `rankings.csv`, `competitors.csv`, `monthly_summary.csv`, `keyword_summary.csv`, `competitor_summary.csv`, `geographic_summary.csv`
- **Vector & PNG Heatmaps:** `monthly_report/YYYY-MM/heatmaps/*.svg`
- **SQLite Database:** `jklos_maps_tracker/data/jklos_maps_tracker.db`
