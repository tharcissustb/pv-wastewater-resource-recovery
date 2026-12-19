# Local verification, 2026-12-19

Environment: Python 3.12.16, NumPy 2.3.5, Matplotlib 3.10.8, openpyxl 3.1.5.

- Numerical and gate-rule tests: 14/14 pass.
- Engineering model regeneration: donor_grid.csv, price_threshold_grid.csv, value_grid.csv, baseline.json and decision_archetypes.json match original R6 packaged bytes.
- Figure regeneration: all five PNGs match the R9 archived decoded RGBA pixel arrays exactly; metadata or PDF/SVG bytes need not be identical.
- Workbook CSV export: 29 evidence sheets and 14 figure-data sheets exported from the supplied final workbooks; deterministic export verified by checksum comparison.
- Final supplement: 12 pages; supplied PDF and two workbooks copied without modifications.

The results establish repeatability of these selected computations in this environment; they do not establish validity of the underlying science or independent source appraisal.
