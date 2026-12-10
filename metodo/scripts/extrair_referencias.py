"""Build references/benchmark-2023.csv and references/history.csv from the official CBIE file.

Romelli's data are not redistributed here. Download CBIData_Romelli_2025.xlsx from
https://cbidata.org and run:

  python -I extrair_referencias.py CBIData_Romelli_2025.xlsx

The script keeps the 42 countries of the sample, copies every column of the sheet
"CBI data" and rounds numeric values to 4 decimals (the Excel stores float32).
Requires openpyxl.
"""
import csv, os, site, sys

try:
    import openpyxl
except ImportError:  # python -I hides user site-packages
    sys.path.append(site.getusersitepackages())
    import openpyxl

SAMPLE = ("ARG AUS AUT BRA CAN CHE CHL CHN CYP DEU DNK ESP EST FIN FRA GBR GRC HUN IDN IND IRL "
          "ITA JPN KOR LTU LUX LVA MEX MLT MYS NLD PRT ROU RUS SAU SGP SVK SVN SWE TUR USA ZAF").split()
REF = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "references")


def cell(v):
    if isinstance(v, float):
        return round(v, 4)
    return "" if v is None else v


def main():
    if len(sys.argv) != 2:
        print(__doc__); return 1
    ws = openpyxl.load_workbook(sys.argv[1], read_only=True, data_only=True)["CBI data"]
    rows = ws.iter_rows(values_only=True)
    header = list(next(rows))
    data = [[cell(v) for v in r] for r in rows if r[2] in SAMPLE]
    data.sort(key=lambda r: (r[2], r[1]))
    os.makedirs(REF, exist_ok=True)
    for name, keep in (("history.csv", data), ("benchmark-2023.csv", [r for r in data if r[1] == 2023])):
        with open(os.path.join(REF, name), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f); w.writerow(header); w.writerows(keep)
        print(f"{name}: {len(keep)} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
