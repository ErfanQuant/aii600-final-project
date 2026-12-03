# Data provenance and SHA-256 checks

Run from the project root:

```bash
python get_data.py
```

Sources: Yahoo Finance historical adjusted ETF closing prices and VIX (via yfinance), https://finance.yahoo.com/ ; Kenneth French monthly three-factor and RF table, https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library.html .

The source files are not republished. The script downloads `data/prices.csv` and `data/F-F_Research_Data_Factors.csv` and updates the checksums in this README. Daily prices are resampled to last available month-end observation by the notebook.

## SHA-256 checksums (from the successfully executed notebook's download; re-running may legitimately change source data)

25a38826cbc738f0a816783324b6cede5e35c5a58b621609de2ca93f743d4ae9  data/prices.csv
a3894d74d553cab812eabbe706bdbf443c97eb20b24b05e3e5f3ce47e46b90bb  data/F-F_Research_Data_Factors.csv
