"""Regenerate the laboratory values of Table S2 (healthy controls) and the PHPT 6 PTH column
of Table S1 (patients) in the supplement of Lewoc-Magnuszewska et al., Antioxidants 2026,
15, 1403, and compare every cell with the published workbook (transcribed in
table_s2_controls.csv and table_s1_patients.csv).

NumPy only. Writes compare.csv (published, generated, diff for every reproduced cell) and
exits non-zero unless every one of them equals the published value.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# Table S2 columns in the order they are drawn from np.random.seed(42).
# Each column takes a window of 61 consecutive draws; value = a + b * u, rounded to `dec`.
# `first`/`last`: the draws of the window (0-based, last exclusive) that fill rows C01, C02, ...
# For the 13 columns with first = 3, the rows after the last stream value (C50-C52; for Na,
# C51-C52) hold other numbers, which are listed as not reproduced.
CONTROLS = [
    # column,               a,     b,    dec, first, last
    ("Vitamin D3 (ng/ml)",  31.0,  17.0, 1, 0, 52),
    ("PTH (pg/ml)",         18.0,  40.0, 1, 3, 52),
    ("Total Ca (mmol/l)",   2.18,  0.34, 2, 3, 52),
    ("Ca²⁺ (mmol/l)",       1.16,  0.16, 2, 3, 52),
    ("Phosphate (mmol/l)",  0.85,  0.55, 2, 3, 52),
    ("Mg (mmol/l)",         0.78,  0.24, 2, 3, 52),
    ("K⁺ (mmol/l)",         3.6,   1.3,  1, 3, 52),
    ("Na⁺ (mmol/l)",        136.0, 8.0,  0, 3, 53),
    ("WBC (×10³/µl)",       4.2,   5.3,  2, 3, 52),
    ("RBC (×10⁶/µl)",       4.1,   1.2,  2, 3, 52),
    ("HGB (g/dl)",          12.2,  3.6,  1, 3, 52),
    ("HCT (%)",             37.0,  9.5,  1, 3, 52),
    ("PLT (×10³/µl)",       160.0, 220.0, 0, 3, 52),
    ("Fibrinogen (mg/dl)",  210.0, 180.0, 0, 3, 52),
    ("APTT (s)",            27.0,  8.5,  1, 0, 52),
    ("INR",                 0.85,  0.3,  2, 0, 52),
    ("CRP (mg/l)",          0.3,   3.2,  1, 0, 52),
    ("Creatinine (mg/dl)",  0.55,  0.4,  2, 0, 52),
    ("Urea (mg/dl)",        18.0,  24.0, 1, 0, 52),
    ("Uric acid (mg/dl)",   2.8,   3.0,  1, 0, 52),
    ("ALT (IU/l)",          12.0,  22.0, 0, 0, 52),
    ("AST (IU/l)",          14.0,  18.0, 0, 0, 52),
    ("TSH (µIU/ml)",        0.5,   3.3,  3, 0, 52),
    ("FT3 (pg/ml)",         2.2,   1.8,  2, 0, 52),
    ("FT4 (ng/dl)",         0.95,  0.6,  2, 0, 52),
    ("Total cholesterol (mg/dl)", 160.0, 35.0, 0, 0, 52),
    ("LDL (mg/dl)",         70.0,  42.0, 0, 0, 52),
    ("TG (mg/dl)",          60.0,  75.0, 0, 0, 52),
    ("HDL (mg/dl)",         45.0,  30.0, 0, 0, 52),
]
WINDOW = 61


def read(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fmt_diff(d):
    return "0" if d == 0 else f"{d:.2e}"


controls = read("table_s2_controls.csv")
patients = read("table_s1_patients.csv")
rows_out = []
n_ok = n_all = 0
per_col = []

# --- Table S2 (controls): one stream, seed 42, 29 windows of 61 draws
rs = np.random.RandomState(42)
for k, (col, a, b, dec, first, last) in enumerate(CONTROLS):
    u = rs.random_sample(WINDOW)
    gen = a + b * u[first:last]
    ok_col = 0
    for i, g in enumerate(gen):
        r = controls[i]
        pub = float(r[col])
        match = round(float(g), dec) == pub
        ok_col += match
        rows_out.append({
            "sheet": "Table S2 Controls", "sheet_row": r["sheet_row"], "id": r["Control ID"],
            "column": col, "stream": "seed 42", "draw": WINDOW * k + first + i,
            "published": r[col], "generated": repr(float(g)),
            "diff": fmt_diff(pub - float(g)),
        })
    n_ok += ok_col
    n_all += len(gen)
    per_col.append((col, WINDOW * k + first, WINDOW * k + last - 1, ok_col, len(gen)))

# --- Table S1 (patients): PTH six months after surgery, seed 123, draws 0-51
rs = np.random.RandomState(123)
u = rs.random_sample(52)
gen = 22.0 + 30.0 * u
col = "PTH (pg/ml) PHPT 6"
ok_col = 0
for i, g in enumerate(gen):
    r = patients[i]
    pub = float(r[col])
    match = round(float(g), 1) == pub
    ok_col += match
    rows_out.append({
        "sheet": "Table S1 Patients", "sheet_row": r["sheet_row"], "id": r["Patient ID"],
        "column": col, "stream": "seed 123", "draw": i,
        "published": r[col], "generated": repr(float(g)),
        "diff": fmt_diff(pub - float(g)),
    })
n_ok += ok_col
n_all += len(gen)
per_col.append(("Table S1 " + col, 0, 51, ok_col, len(gen)))

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows_out[0]))
    w.writeheader()
    w.writerows(rows_out)

print("column                          draws        reproduced")
for col, d0, d1, ok, n in per_col:
    print(f"{col:31s} {d0:4d}-{d1:<4d}    {ok} of {n}")
print(f"{n_ok} of {n_all} published cells reproduced at their printed precision.")
sys.exit(0 if n_ok == n_all else 1)
