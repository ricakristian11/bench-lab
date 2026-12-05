# Scripts

| Script | Purpose | Status |
|---|---|---|
| [md2pdf.py](md2pdf.py) | Render Markdown to PDF. SOP: `python3 scripts/md2pdf.py sop/<file>.md`. Case study report: `python3 scripts/md2pdf.py docs/pdf-src/<name>.md -o case-studies/<name>.pdf`. Needs `pandoc` + Python Playwright with Chromium | working (used for the 2026-11-23 PDFs) |
| smart-check | Report SSD/HDD health (`smartctl`) for used drives | planned |
| gpu-burn-in | Stress + log temps/clocks/errors for a repaired GPU | planned |
| serial-log | Timestamped serial logging to a file | planned |
