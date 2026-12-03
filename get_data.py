"""Fetch monthly-sector input files and write verifiable SHA-256 hashes.

Run from repository root: python get_data.py
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import io
import zipfile
import requests
import pandas as pd
import yfinance as yf

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
DATA.mkdir(parents=True, exist_ok=True)
SECTORS = ['XLB','XLE','XLF','XLI','XLK','XLP','XLU','XLV','XLY']
FRENCH_URL = 'https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip'


def checksum(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    tickers = SECTORS + ['^VIX']
    downloaded = yf.download(tickers, start='1998-12-01', end='2026-01-01',
                             auto_adjust=True, progress=False, threads=False)
    if downloaded.empty:
        raise RuntimeError('Yahoo Finance returned no observations')
    prices = downloaded['Close'].copy()
    missing = [s for s in tickers if s not in prices.columns]
    if missing:
        raise RuntimeError(f'Missing ticker columns: {missing}')
    prices = prices[tickers].rename(columns={'^VIX':'VIX'}).sort_index()
    prices.index = pd.to_datetime(prices.index).tz_localize(None).normalize()
    prices.index.name = 'Date'
    if prices.loc['1998-12':'2025-12', SECTORS].isna().all().any():
        raise RuntimeError('An ETF is entirely missing')
    prices.to_csv(DATA / 'prices.csv', float_format='%.12g')

    response = requests.get(FRENCH_URL, headers={'User-Agent':'Mozilla/5.0'}, timeout=90)
    response.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(response.content)) as archive:
        files = [name for name in archive.namelist() if name.lower().endswith(('.csv','.txt'))]
        if not files:
            raise RuntimeError('Factor ZIP contains no CSV/TXT')
        payload = archive.read(files[0])
    (DATA / 'F-F_Research_Data_Factors.csv').write_bytes(payload)
    text = payload.decode('utf-8-sig', errors='replace')
    if not any(len(line.split(',')[0].strip()) == 6 and line.split(',')[0].strip().isdigit()
               for line in text.splitlines()):
        raise RuntimeError('Monthly factor table missing')

    paths = [DATA/'prices.csv', DATA/'F-F_Research_Data_Factors.csv']
    readme = [
        '# Data download and integrity', '',
        'Run from the repository root:', '',
        '```bash', 'python get_data.py', '```', '',
        'Sources: Yahoo Finance historical adjusted ETF/VIX closing prices via yfinance; '
        'Kenneth R. French Data Library monthly Fama–French research factors.',
        f'Fama–French source: {FRENCH_URL}',
        'Yahoo Finance: https://finance.yahoo.com/', '',
        'Unit of observation: trading day for raw Yahoo prices; month for factor data.',
        'Coverage requested: 1998-12-01 to 2025-12-31.',
        'Source files are not redistributed in this repository; run the command to download them.',
        'The Yahoo file can change following corrections or corporate-action adjustments.',
        'SHA-256 values are for the particular downloaded copies, not permanent vendor identifiers.', '',
        '## SHA-256', ''
    ]
    for p in paths:
        digest = checksum(p)
        readme.append(f'{digest}  data/{p.name}')
        print(f'{digest}  data/{p.name}')
    (DATA/'README.md').write_text('\n'.join(readme)+'\n', encoding='utf-8')
    print('Data ready; README and hashes created in data/')


if __name__ == '__main__':
    main()
