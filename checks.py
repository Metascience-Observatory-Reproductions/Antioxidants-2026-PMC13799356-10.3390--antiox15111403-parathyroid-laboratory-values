"""Consistency checks that need no random-number generator.

Reads the transcribed supplement (table_s1_patients.csv, table_s2_controls.csv), the
transcribed article tables (table_1.csv, table_2.csv) and compare.csv (written by replay.py).
"""

import csv
import re
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent


def read(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


controls = read("table_s2_controls.csv")
patients = read("table_s1_patients.csv")
table1 = {r["Parameter"]: r for r in read("table_1.csv")}
table2 = {r["Parameter"]: r for r in read("table_2.csv")}
compare = read("compare.csv")

# Table 1 row name -> supplement column name
T1 = {
    "PTH (pg/mL)": "PTH (pg/ml)", "Vit. D3 (ng/mL)": "Vitamin D3 (ng/ml)",
    "K+ (mmol/L)": "K⁺ (mmol/l)", "Na+ (mmol/L)": "Na⁺ (mmol/l)",
    "Ca2+ (mmol/L)": "Ca²⁺ (mmol/l)", "Ca total (mmol/L)": "Total Ca (mmol/l)",
    "P (mmol/L)": "Phosphate (mmol/l)", "WBC (×103/µL)": "WBC (×10³/µl)",
    "RBC (×106/μL)": "RBC (×10⁶/µl)", "HGB (g/dL)": "HGB (g/dl)", "HCT (%)": "HCT (%)",
    "PLT (103/μL)": "PLT (×10³/µl)", "Fibrinogen (mg/dL)": "Fibrinogen (mg/dl)",
    "APTT (s)": "APTT (s)", "INR": "INR", "CRP (mg/L)": "CRP (mg/l)",
    "Creatinine (mg/dL)": "Creatinine (mg/dl)", "Urea (mg/dL)": "Urea (mg/dl)",
    "Uric Acid (mg/dL)": "Uric acid (mg/dl)", "ALT (IU/L)": "ALT (IU/l)",
    "AST (IU/L)": "AST (IU/l)", "TSH (µIU/mL)": "TSH (µIU/ml)", "FT3 (pg/mL)": "FT3 (pg/ml)",
    "FT4 (ng/dL)": "FT4 (ng/dl)", "Cholesterol (mg/dL)": "Total cholesterol (mg/dl)",
    "LDL (mg/dL)": "LDL (mg/dl)", "TG (mg/dL)": "TG (mg/dl)", "HDL (mg/dL)": "HDL (mg/dl)",
    "Mg (mmol/L)": "Mg (mmol/l)",
}


def num(v):
    """Cell text -> float; '>3000' is set to 3000 as Table 1's caption says; blank -> nan."""
    v = v.strip()
    if v == "":
        return np.nan
    if v.startswith(">"):
        return float(v[1:])
    return float(v)


def column(rows, name):
    x = np.array([num(r[name]) for r in rows])
    return x[~np.isnan(x)]


def quartiles(x):
    # GraphPad Prism's percentile rule: rank p*(n+1), linear interpolation
    return np.percentile(x, [50, 25, 75], method="weibull")


def printed(cell):
    """'36.0 (25.2–48.0)' or '351.0 **** (201.0–780.8)' -> (strings, marks)"""
    m = re.match(r"([\d.]+)\s*([*#\s]*)\(([\d.]+)–([\d.]+)\)", cell)
    return [m.group(1), m.group(3), m.group(4)], m.group(2).strip()


def half_up(v, d):
    """Round half away from zero, as Prism prints (38.65 -> 38.7)."""
    return Decimal(repr(round(float(v), 9))).quantize(Decimal(1).scaleb(-d), ROUND_HALF_UP)


def agrees(x, texts):
    """Each recomputed value, rounded to the printed decimals, equals the printed one."""
    out = []
    for v, t in zip(quartiles(x), texts):
        d = len(t.split(".")[1]) if "." in t else 0
        out.append(half_up(v, d) == Decimal(t))
    return out


obs = 0


def head(title):
    global obs
    obs += 1
    print(f"\n{obs}. {title}")


# ---------------------------------------------------------------------------------------
head("Table 1 medians and quartiles, recomputed from the supplement (Prism percentile rule)")
for group, rows, suffix in (("Control", controls, ""), ("PHPT 0", patients, " PHPT 0"),
                            ("PHPT 6", patients, " PHPT 6")):
    n_cells = n_ok = 0
    worst = []
    for t1name, col in T1.items():
        texts, _ = printed(table1[t1name][group])
        ok = agrees(column(rows, col + suffix), texts)
        n_cells += 3
        n_ok += sum(ok)
        if not all(ok):
            worst.append(f"{t1name}: printed {texts[0]} ({texts[1]}–{texts[2]}), recomputed "
                         + " / ".join(f"{v:.4g}" for v in quartiles(column(rows, col + suffix))))
    print(f"   {group}: {n_ok} of {n_cells} printed medians and quartiles (29 parameters) "
          f"equal the recomputed value at the printed precision")
    for w in worst:
        print("     differs:", w)

# ---------------------------------------------------------------------------------------
head("Table 2 (MMP activity) recomputed from the supplement; these columns are not reproduced "
     "by the generator")
n_cells = n_ok = 0
for mmp in table2:
    for group, rows, suffix in (("Control", controls, ""), ("PHPT 0", patients, " PHPT 0"),
                                ("PHPT 6", patients, " PHPT 6")):
        texts, _ = printed(table2[mmp][group])
        x = column(rows, f"{mmp} (AFU/mg protein){suffix}")
        ok = agrees(x, texts)
        n_cells += 3
        n_ok += sum(ok)
        if not all(ok):
            print(f"     differs: {mmp} {group}: printed {texts[0]} ({texts[1]}–{texts[2]}), "
                  "recomputed " + " / ".join(f"{v:.4g}" for v in quartiles(x)))
print(f"   {n_ok} of {n_cells} printed medians and quartiles equal the recomputed value")

# ---------------------------------------------------------------------------------------
head("Significance marks of Table 1, control against PHPT 0 and PHPT 6 (Kruskal-Wallis ranks, "
     "Dunn's test, p multiplied by 3 comparisons)")


def dunn(groups):
    allx = np.concatenate(groups)
    ranks = stats.rankdata(allx)
    n = len(allx)
    _, counts = np.unique(allx, return_counts=True)
    tie = np.sum(counts ** 3 - counts) / (12 * (n - 1))
    idx = np.cumsum([0] + [len(g) for g in groups])
    mr = [ranks[idx[i]:idx[i + 1]].mean() for i in range(len(groups))]
    ns = [len(g) for g in groups]

    def p(i, j):
        se = np.sqrt((n * (n + 1) / 12 - tie) * (1 / ns[i] + 1 / ns[j]))
        z = abs(mr[i] - mr[j]) / se
        return min(1.0, 3 * 2 * stats.norm.sf(z))
    return p(0, 1), p(0, 2)


def marks(p):
    return "****" if p < 1e-4 else "***" if p < 1e-3 else "**" if p < 0.01 else "*" if p < 0.05 else ""


agree = 0
n_marked = 0
diffs = []
for t1name, col in T1.items():
    g = [column(controls, col), column(patients, col + " PHPT 0"), column(patients, col + " PHPT 6")]
    p0, p6 = dunn(g)
    _, m0 = printed(table1[t1name]["PHPT 0"])
    _, m6 = printed(table1[t1name]["PHPT 6"])
    m6 = m6.replace("#", "").strip()
    for lab, p, m in (("PHPT 0", p0, m0), ("PHPT 6", p6, m6)):
        n_marked += m != ""
        if marks(p) == m:
            agree += 1
        else:
            diffs.append(f"{t1name} {lab} vs control: printed '{m or 'none'}', recomputed p = {p:.2g}")
print(f"   {agree} of {2 * len(T1)} comparisons get the printed level, or no mark where none is printed ({n_marked} printed marks)")
for d in diffs:
    print("     differs:", d)

# ---------------------------------------------------------------------------------------
head("Rows of Table S2 that the stream does not fill")
not_rep = {}
cols_short = []
for col in T1.values():
    rep_rows = {r["sheet_row"] for r in compare if r["column"] == col}
    if len(rep_rows) < 52:
        rest = [r for r in controls if r["sheet_row"] not in rep_rows]
        not_rep[col] = rest
        cols_short.append(col)
n_cells = sum(len(v) for v in not_rep.values())
print(f"   {len(not_rep)} columns have rows outside the stream; {n_cells} cells in all, rows "
      + ", ".join(sorted({r['Control ID'] for v in not_rep.values() for r in v})))
coarse = 0
for col, rest in not_rep.items():
    decs = [len(r[col].split(".")[1]) if "." in r[col] else 0 for r in controls]
    dmax = max(decs)
    vals = [r[col] for r in rest]
    c = sum((len(v.split(".")[1]) if "." in v else 0) < dmax for v in vals)
    coarse += c
    print(f"     {col:22s} {', '.join(vals):18s}  ({c} of {len(vals)} printed with fewer decimals "
          f"than the column's {dmax})")
print(f"   {coarse} of {n_cells} of these cells have fewer decimals than the rest of their column")

# ---------------------------------------------------------------------------------------
head("Range of each reproduced control column (a to a + b) against Table 1's reference range")
inside = total = 0
for t1name, col in T1.items():
    ref = table1[t1name]["Reference Range"]
    m = re.match(r"^([\d.]+)–([\d.]+)$", ref)
    if not m:
        continue
    lo, hi = float(m.group(1)), float(m.group(2))
    x = np.array([float(r["published"]) for r in compare if r["column"] == col])
    total += 1
    ok = (x.min() >= lo) and (x.max() <= hi)
    inside += ok
    if not ok:
        n_out = int(np.sum((x < lo) | (x > hi)))
        print(f"     {col}: values {x.min():g}-{x.max():g}, reference range {ref}; "
              f"{n_out} of {len(x)} controls outside it")
print(f"   {inside} of {total} parameters with a single two-sided reference range have all "
      f"reproduced control values inside it")

# ---------------------------------------------------------------------------------------
head("Patients: PHPT 6 against PHPT 0, per patient, for the parameters other than PTH, "
     "vitamin D3, calcium and phosphate")
skip = {"PTH (pg/ml)", "Vitamin D3 (ng/ml)", "Ca²⁺ (mmol/l)", "Total Ca (mmol/l)",
        "Phosphate (mmol/l)"}
allr = []
n_par = 0
for col in T1.values():
    if col in skip:
        continue
    a = np.array([num(r[col + " PHPT 0"]) for r in patients])
    b = np.array([num(r[col + " PHPT 6"]) for r in patients])
    ok = ~np.isnan(a) & ~np.isnan(b) & (a != 0)
    allr.append(b[ok] / a[ok])
    n_par += 1
allr = np.concatenate(allr)
within = np.mean(np.abs(allr - 1) <= 0.025)
print(f"   {n_par} parameters, {len(allr)} patient pairs: PHPT 6 / PHPT 0 ranges "
      f"{allr.min():.3f}-{allr.max():.3f}, SD {allr.std(ddof=1):.4f}; "
      f"{100 * within:.1f}% of pairs within ±2.5%")
same = np.mean(np.isclose(allr, 1.0))
print(f"   {100 * same:.1f}% of pairs are printed with identical PHPT 0 and PHPT 6 values")
