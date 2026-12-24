# Reproducing data in "Oxidative and Nitrosative Stress and Matrix Metalloproteinase Profile in Patients with Parathyroid Adenoma Before and After Parathyroidectomy" with a random number generator

**Summary**

- 1,522 cells of the supplementary workbook are reproduced exactly at their printed precision: 1,470 laboratory values of the 52 healthy controls (Table S2, 29 columns from PTH to Mg) and the 52 patients' PTH values six months after surgery (Table S1, column PTH PHPT 6).
- The control values are NumPy uniform draws after `np.random.seed(42)`, read column by column in one stream, each column scaled as `a + b * u` with round constants (for example vitamin D3 = `31 + 17 * u`) and rounded. The patients' PTH PHPT 6 values are `22 + 30 * u` from `np.random.seed(123)`.
- The supplement is presented as "Individual data of healthy controls (n = 52)" and "Individual data of patients with parathyroid adenoma before (PHPT 0) and six months after (PHPT 6) parathyroidectomy", and the data availability statement points to it. The paper does not say that any values were simulated.
- The control and PHPT 6 summaries in Table 1 (87 of 87 control medians and quartiles) and the significance level against the controls in all 58 comparisons of Table 1 (26 printed marks and 32 without a mark) recompute from the workbook values that include these cells.

**Paper.** Marta Lewoc-Magnuszewska, Barbara Choromańska, Mateusz Maciejczyk, Agata Kolanek, Julia Grymuza, Radosław Sielawa, Kamil Waczyński, Dariusz Śledziński, Piotr Radziwon, Anna Zalewska, Małgorzata Żendzian-Piotrowska, Jacek Dadan, Piotr Myśliwiec. "Oxidative and Nitrosative Stress and Matrix Metalloproteinase Profile in Patients with Parathyroid Adenoma Before and After Parathyroidectomy." *Antioxidants* 2026; 15(11): 1403. [doi:10.3390/antiox15111403](https://doi.org/10.3390/antiox15111403) · [Europe PMC](https://europepmc.org/article/PMC/PMC13799356).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download the supplementary workbook `antioxidants-4586737-supplementary.xlsx` from the article's page, <https://www.mdpi.com/article/10.3390/antiox15111403/s1> (also linked from [Europe PMC](https://europepmc.org/article/PMC/PMC13799356)). Open sheet `Table S2 Controls`, columns B (PTH) to AD (Mg), rows 6–57 (controls C01–C52), and sheet `Table S1 Patients`, column F (PTH, PHPT 6), cells F7:F58 (patients P01–P52). `table_s2_controls.csv` and `table_s1_patients.csv` in this repository are transcriptions of the two whole sheets (the column `sheet_row` gives the workbook row).
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Antioxidants-2026-PMC13799356-10.3390--antiox15111403-parathyroid-laboratory-values.git
   cd Antioxidants-2026-PMC13799356-10.3390--antiox15111403-parathyroid-laboratory-values
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed`), whose stream has not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   column                          draws        reproduced
   Vitamin D3 (ng/ml)                 0-51      52 of 52
   PTH (pg/ml)                       64-112     49 of 49
   Total Ca (mmol/l)                125-173     49 of 49
   Ca²⁺ (mmol/l)                    186-234     49 of 49
   Phosphate (mmol/l)               247-295     49 of 49
   Mg (mmol/l)                      308-356     49 of 49
   K⁺ (mmol/l)                      369-417     49 of 49
   Na⁺ (mmol/l)                     430-479     50 of 50
   WBC (×10³/µl)                    491-539     49 of 49
   RBC (×10⁶/µl)                    552-600     49 of 49
   HGB (g/dl)                       613-661     49 of 49
   HCT (%)                          674-722     49 of 49
   PLT (×10³/µl)                    735-783     49 of 49
   Fibrinogen (mg/dl)               796-844     49 of 49
   APTT (s)                         854-905     52 of 52
   INR                              915-966     52 of 52
   CRP (mg/l)                       976-1027    52 of 52
   Creatinine (mg/dl)              1037-1088    52 of 52
   Urea (mg/dl)                    1098-1149    52 of 52
   Uric acid (mg/dl)               1159-1210    52 of 52
   ALT (IU/l)                      1220-1271    52 of 52
   AST (IU/l)                      1281-1332    52 of 52
   TSH (µIU/ml)                    1342-1393    52 of 52
   FT3 (pg/ml)                     1403-1454    52 of 52
   FT4 (ng/dl)                     1464-1515    52 of 52
   Total cholesterol (mg/dl)       1525-1576    52 of 52
   LDL (mg/dl)                     1586-1637    52 of 52
   TG (mg/dl)                      1647-1698    52 of 52
   HDL (mg/dl)                     1708-1759    52 of 52
   Table S1 PTH (pg/ml) PHPT 6        0-51      52 of 52
   1522 of 1522 published cells reproduced at their printed precision.
   ```
   Success is the last line `1522 of 1522 ...` and exit status 0. It writes `compare.csv`, with the published value, the generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** Paste into a Python session with NumPy:
   ```python
   import numpy as np
   np.random.seed(42)
   u = np.random.uniform(0, 1, 61)          # first window: Vitamin D3
   print(np.round(31 + 17 * u[:4], 1))
   u = np.random.uniform(0, 1, 61)          # second window: PTH, rows from draw 3
   print(np.round(18 + 40 * u[3:7], 1))
   ```
   It prints `[37.4 47.2 43.4 41.2]` and `[29.2 39.7 23.6 50.1]`. These are sheet `Table S2 Controls` cells C6:C9 (vitamin D3 of controls C01–C04: 37.4, 47.2, 43.4, 41.2) and B6:B9 (PTH of C01–C04: 29.2, 39.7, 23.6, 50.1).

## Dataset

The supplementary materials are listed as "Table S1. Individual data of patients with parathyroid adenoma before (PHPT 0) and six months after (PHPT 6) parathyroidectomy (n = 52); Table S2. Individual data of healthy controls (n = 52)." (Supplementary Materials). The workbook's two sheets carry the same titles.

The Methods (Section 2.1) describe the controls: "A control group consisted of 52 healthy individuals (46 women and 6 men), matched for age and sex distribution with the study group, recruited at the Regional Centre for Transfusion Medicine in Bialystok, Poland. All control participants had laboratory test results within the established reference ranges". Section 2.4.1 states: "Laboratory tests of the control and study group patients were assessed in the Laboratory of Biochemical Diagnostics, University Hospital in Bialystok, Poland." The Data Availability Statement reads: "The original contributions presented in this study are included in the article/ Supplementary Materials ."

Table 1 reports the medians (Q1–Q3) of these laboratory parameters for the controls, PHPT 0 and PHPT 6, with significance marks; its caption says "Data are presented as median (interquartile range, Q1–Q3)". A search of the article for simulated, random, synthetic, seed, illustrative and example values found no statement that any values were generated; "hypothetical" appears only in the Discussion, about mechanisms.

## Finding

The complete program below writes all 1,522 reproduced values:

```python
import numpy as np

# Table S2 "Controls": one stream, np.random.seed(42), read column by column.
# Each laboratory column uses a window of 61 consecutive uniform draws u on [0, 1):
# value = a + b * u, rounded to the column's printed decimals.
# Columns with first = 0 fill rows C01-C52 from draws 0-51 of their window.
# Columns with first = 3 fill rows C01-C49 from draws 3-51 (Na: C01-C50 from draws 3-52);
# their remaining rows hold numbers that are not in the stream.
CONTROLS = [
    # column,                     a,     b,     decimals, first, last
    ("Vitamin D3 (ng/ml)",        31.0,  17.0,  1, 0, 52),
    ("PTH (pg/ml)",               18.0,  40.0,  1, 3, 52),
    ("Total Ca (mmol/l)",         2.18,  0.34,  2, 3, 52),
    ("Ca2+ (mmol/l)",             1.16,  0.16,  2, 3, 52),
    ("Phosphate (mmol/l)",        0.85,  0.55,  2, 3, 52),
    ("Mg (mmol/l)",               0.78,  0.24,  2, 3, 52),
    ("K+ (mmol/l)",               3.6,   1.3,   1, 3, 52),
    ("Na+ (mmol/l)",              136.0, 8.0,   0, 3, 53),
    ("WBC (x10^3/ul)",            4.2,   5.3,   2, 3, 52),
    ("RBC (x10^6/ul)",            4.1,   1.2,   2, 3, 52),
    ("HGB (g/dl)",                12.2,  3.6,   1, 3, 52),
    ("HCT (%)",                   37.0,  9.5,   1, 3, 52),
    ("PLT (x10^3/ul)",            160.0, 220.0, 0, 3, 52),
    ("Fibrinogen (mg/dl)",        210.0, 180.0, 0, 3, 52),
    ("APTT (s)",                  27.0,  8.5,   1, 0, 52),
    ("INR",                       0.85,  0.3,   2, 0, 52),
    ("CRP (mg/l)",                0.3,   3.2,   1, 0, 52),
    ("Creatinine (mg/dl)",        0.55,  0.4,   2, 0, 52),
    ("Urea (mg/dl)",              18.0,  24.0,  1, 0, 52),
    ("Uric acid (mg/dl)",         2.8,   3.0,   1, 0, 52),
    ("ALT (IU/l)",                12.0,  22.0,  0, 0, 52),
    ("AST (IU/l)",                14.0,  18.0,  0, 0, 52),
    ("TSH (uIU/ml)",              0.5,   3.3,   3, 0, 52),
    ("FT3 (pg/ml)",               2.2,   1.8,   2, 0, 52),
    ("FT4 (ng/dl)",               0.95,  0.6,   2, 0, 52),
    ("Total cholesterol (mg/dl)", 160.0, 35.0,  0, 0, 52),
    ("LDL (mg/dl)",               70.0,  42.0,  0, 0, 52),
    ("TG (mg/dl)",                60.0,  75.0,  0, 0, 52),
    ("HDL (mg/dl)",               45.0,  30.0,  0, 0, 52),
]

np.random.seed(42)
controls = {}
for name, a, b, decimals, first, last in CONTROLS:
    u = np.random.uniform(0, 1, 61)               # this column's window of 61 draws
    values = a + b * u[first:last]                # rows C01 onwards, in order
    controls[name] = np.round(values, decimals)

# Table S1 "Patients": PTH six months after surgery (PHPT 6), rows P01-P52.
np.random.seed(123)
pth_phpt6 = np.round(22 + 30 * np.random.uniform(0, 1, 52), 1)

# Write the values: one line per column.
for name, values in controls.items():
    print("Table S2", name, ", ".join(str(v) for v in values))
print("Table S1 PTH (pg/ml) PHPT 6", ", ".join(str(v) for v in pth_phpt6))
```

- **Distributions.** Every reproduced column is uniform between `a` and `a + b` with round constants, rounded to the column's printed decimals (0 to 3).
- **Stream positions.** The control columns are drawn from one seed-42 stream in this order: vitamin D3, PTH, total Ca, Ca²⁺, phosphate, Mg, K⁺, Na⁺, WBC, RBC, HGB, HCT, PLT, fibrinogen, then APTT to HDL in sheet order. Each column takes 61 draws (draws 61k to 61k + 60 for the k-th column, k = 0–28). Vitamin D3 and APTT–HDL (16 columns) use draws 0–51 of their window for rows C01–C52. PTH to fibrinogen and Mg (13 columns) use draws 3–51 for rows C01–C49 (Na⁺: draws 3–52 for C01–C50).
- **Rows outside the stream.** In those 13 columns, rows C50–C52 (C51–C52 for Na⁺), 38 cells, hold other numbers (see "Not explained").
- **Patients.** Only the PTH PHPT 6 column of Table S1 is reproduced (seed 123, draws 0–51, rows P01–P52, `22 + 30 * u`, 1 decimal).
- No derived column is involved; OSI (TOS/TAC) is a spreadsheet formula on columns that are not reproduced.
- The paper does not say that any of these values were simulated.

To run and check it, see "How to reproduce".

## Published vs generated values

Six of the 29 control columns, first and last rows (all 1,522 cells are in `compare.csv`):

<table>
<tr><th rowspan="2">Control ID</th><th colspan="2">PTH (pg/ml)</th><th colspan="2">Vitamin D3 (ng/ml)</th><th colspan="2">Na⁺ (mmol/l)</th><th colspan="2">RBC (×10⁶/µl)</th><th colspan="2">TSH (µIU/ml)</th><th colspan="2">HDL (mg/dl)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>C01</td><td>29.2</td><td>29.2</td><td>37.4</td><td>37.4</td><td>137</td><td>137</td><td>4.76</td><td>4.76</td><td>3.365</td><td>3.365</td><td>64</td><td>64</td></tr>
<tr><td>C02</td><td>39.7</td><td>39.7</td><td>47.2</td><td>47.2</td><td>142</td><td>142</td><td>4.77</td><td>4.77</td><td>2.9</td><td>2.900</td><td>65</td><td>65</td></tr>
<tr><td>C03</td><td>23.6</td><td>23.6</td><td>43.4</td><td>43.4</td><td>141</td><td>141</td><td>5.15</td><td>5.15</td><td>2.951</td><td>2.951</td><td>50</td><td>50</td></tr>
<tr><td colspan="13">rows C04–C47 in <code>compare.csv</code></td></tr>
<tr><td>C48</td><td>24.4</td><td>24.4</td><td>39.8</td><td>39.8</td><td>140</td><td>140</td><td>4.15</td><td>4.15</td><td>1.998</td><td>1.998</td><td>69</td><td>69</td></tr>
<tr><td>C49</td><td>55.2</td><td>55.2</td><td>40.3</td><td>40.3</td><td>144</td><td>144</td><td>4.3</td><td>4.30</td><td>1.279</td><td>1.279</td><td>74</td><td>74</td></tr>
<tr><td>C50</td><td>25</td><td>(not from the stream)</td><td>34.1</td><td>34.1</td><td>140</td><td>140</td><td>4.5</td><td>(not from the stream)</td><td>0.743</td><td>0.743</td><td>60</td><td>60</td></tr>
<tr><td>C51</td><td>30</td><td>(not from the stream)</td><td>47.5</td><td>47.5</td><td>143</td><td>(not from the stream)</td><td>4.4</td><td>(not from the stream)</td><td>1.06</td><td>1.060</td><td>48</td><td>48</td></tr>
<tr><td>C52</td><td>50</td><td>(not from the stream)</td><td>44.2</td><td>44.2</td><td>139</td><td>(not from the stream)</td><td>5.1</td><td>(not from the stream)</td><td>2.215</td><td>2.215</td><td>61</td><td>61</td></tr>
</table>

Table S1, PTH PHPT 6 (first and last rows):

| Patient ID | PTH PHPT 6, published | generated |
|---|---|---|
| P01 | 42.9 | 42.9 |
| P02 | 30.6 | 30.6 |
| P03 | 28.8 | 28.8 |
| P51 | 25.6 | 25.6 |
| P52 | 46.8 | 46.8 |

## Blocks by seed

Two seeds of NumPy's legacy generator are used, one per sheet.

| seed | generator | blocks | cells | draws used (0-based) | where |
|---|---|---|---|---|---|
| 42 | NumPy `RandomState` uniform | 29 | 1470 | 0–51, 64–112, 125–173, 186–234, 247–295, 308–356, 369–417, 430–479, 491–539, 552–600, 613–661, 674–722, 735–783, 796–844, 854–905, 915–966, 976–1027, 1037–1088, 1098–1149, 1159–1210, 1220–1271, 1281–1332, 1342–1393, 1403–1454, 1464–1515, 1525–1576, 1586–1637, 1647–1698, 1708–1759 | Table S2 Controls, 29 laboratory columns (B–AD), rows C01–C52 |
| 123 | NumPy `RandomState` uniform | 1 | 52 | 0–51 | Table S1 Patients, PTH PHPT 6 (F7:F58) |
| **total** | | **30** | **1522** | | |

The 29 seed-42 blocks lie in consecutive 61-draw windows. Draws 52–60 of every window, and draws 0–2 of the 13 windows that start at draw 3, appear in no cell of the workbook.

## Supporting observations

`python checks.py` prints:

1. **Table 1 recomputes from the workbook.** With GraphPad Prism's percentile rule, 87 of 87 printed control medians and quartiles, 87 of 87 for PHPT 0 and 86 of 87 for PHPT 6 equal the values recomputed from the sheets (the exception is the PHPT 6 HCT median, printed 38.2, recomputed 38.14). The control PTH entry, 36.0 (25.2–48.0), and the PHPT 6 PTH entry, 36.5 (31.6–42.8), are among those that agree.
2. **Table 2 (MMPs)**, which comes from columns the generator does not reproduce, recomputes for 51 of 54 printed values.
3. **Significance marks.** Kruskal–Wallis ranks with Dunn's test (p multiplied by 3 comparisons), as described in Section 2.5, give the same mark as Table 1, or no mark where Table 1 prints none, for all 58 comparisons of PHPT 0 and PHPT 6 against the controls (26 printed marks).
4. **Rows outside the stream.** The 38 cells of rows C50–C52 that are not reproduced are listed per column; 16 of them are printed with fewer decimals than the rest of their column (PTH 25, 30, 50; HGB 13, 12, 14; RBC 4.5, 4.4, 5.1).
5. **Reference ranges.** For 15 of the 17 parameters with a single two-sided reference range in Table 1, every reproduced control value lies inside it. FT3 (values 2.21–3.98, reference 1.71–3.71) has 12 of 52 controls above the range and FT4 (0.95–1.55, reference 0.70–1.48) has 3, although the Methods say "All control participants had laboratory test results within the established reference ranges".
6. **Patients, PHPT 6 against PHPT 0.** For the 24 parameters other than PTH, vitamin D3, calcium and phosphate, 98.0% of the 1,213 patient pairs have a PHPT 6 value within ±2.5% of the PHPT 0 value, and 27.9% are printed identical. These PHPT 6 columns are not reproduced by any generator searched (see "Not explained").

## Not explained

- **Rows C50–C52 of 13 control columns** (38 cells: PTH, K⁺, Na⁺ (C51–C52 only), Ca²⁺, total Ca, phosphate, WBC, RBC, HGB, HCT, PLT, fibrinogen, Mg). They do not equal the draws that would continue each run (`checks.py` observation 4 lists them), and they are not reproduced. Nor is it known why these 13 windows start at draw 3 rather than draw 0.
- **The 9 unused draws per 61-draw window.** What consumed draws 52–60 of each window (and 0–2 of 13 windows) is not known; a different program structure (for example 61 values per column, or a second call per column) would give the same windows.
- **The other columns of Table S2** (TAC, TOS, NO, ONOO⁻, S-nitrosothiols, total AGEs, pentosidine, dityrosine, MMP-1 to MMP-13; OSI is their formula) and **all columns of Table S1 except PTH PHPT 6**. The original screen covered the whole workbook against its index of generators and seeds and matched none of them. A repeat CPU screen of six PHPT 6 columns (vitamin D3, Ca²⁺, total Ca, phosphate, TSH, FT3; `screen/*.csv`) found no match in its standard mode (`*.standard.json`, complete) or in its deep mode (`*.deep_cpu.json`, stopped at the 600 s limit without a match). A correlation search of the PHPT 6 / PHPT 0 ratios of five parameters against seeds 0, 1, 42, 123, 2024, 2025 and 12345 (NumPy legacy and PCG64, uniform and normal, strides 1–79, start positions 0–7,999) found no match.

## Open checks

- Whether an earlier version of this work (a dissertation or conference abstract by the first or senior author) contains the control table. None was looked up for this repository.
- Whether the PHPT 6 values of the other patient columns were made from the PHPT 0 values with a small multiplicative change from a generator not covered by the searches above.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(123)`, then `22 + 30 * np.random.random_sample(52)` | `rng(123)`, then `22 + 30 * rand(52, 1)` | 0–51 | 52 of 52 |
| F2B1 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `31 + 17 * np.random.random_sample(52)` | `rng(42)`, then `31 + 17 * rand(52, 1)` | 0–51 | 52 of 52 |
| F2B2 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `27 + 8.5 * np.random.random_sample(906)` | `rng(42)`, then `27 + 8.5 * rand(906, 1)` | 854–905 | 52 of 52 |
| F2B3 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `0.85 + 0.3 * np.random.random_sample(967)` | `rng(42)`, then `0.85 + 0.3 * rand(967, 1)` | 915–966 | 52 of 52 |
| F2B4 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `0.3 + 3.2 * np.random.random_sample(1028)` | `rng(42)`, then `0.3 + 3.2 * rand(1028, 1)` | 976–1027 | 52 of 52 |
| F2B5 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `0.55 + 0.4 * np.random.random_sample(1089)` | `rng(42)`, then `0.55 + 0.4 * rand(1089, 1)` | 1037–1088 | 52 of 52 |
| F2B6 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `18 + 24 * np.random.random_sample(1150)` | `rng(42)`, then `18 + 24 * rand(1150, 1)` | 1098–1149 | 52 of 52 |
| F2B7 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `2.8 + 3 * np.random.random_sample(1211)` | `rng(42)`, then `2.8 + 3 * rand(1211, 1)` | 1159–1210 | 52 of 52 |
| F2B8 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `12 + 22 * np.random.random_sample(1272)` | `rng(42)`, then `12 + 22 * rand(1272, 1)` | 1220–1271 | 52 of 52 |
| F2B9 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `14 + 18 * np.random.random_sample(1333)` | `rng(42)`, then `14 + 18 * rand(1333, 1)` | 1281–1332 | 52 of 52 |
| F2B10 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `0.5 + 3.3 * np.random.random_sample(1394)` | `rng(42)`, then `0.5 + 3.3 * rand(1394, 1)` | 1342–1393 | 52 of 52 |
| F2B11 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `2.2 + 1.8 * np.random.random_sample(1455)` | `rng(42)`, then `2.2 + 1.8 * rand(1455, 1)` | 1403–1454 | 52 of 52 |
| F2B12 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `0.95 + 0.6 * np.random.random_sample(1516)` | `rng(42)`, then `0.95 + 0.6 * rand(1516, 1)` | 1464–1515 | 52 of 52 |
| F2B13 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `160 + 35 * np.random.random_sample(1577)` | `rng(42)`, then `160 + 35 * rand(1577, 1)` | 1525–1576 | 52 of 52 |
| F2B14 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `70 + 42 * np.random.random_sample(1638)` | `rng(42)`, then `70 + 42 * rand(1638, 1)` | 1586–1637 | 52 of 52 |
| F2B15 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `60 + 75 * np.random.random_sample(1699)` | `rng(42)`, then `60 + 75 * rand(1699, 1)` | 1647–1698 | 52 of 52 |
| F2B16 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `45 + 30 * np.random.random_sample(1760)` | `rng(42)`, then `45 + 30 * rand(1760, 1)` | 1708–1759 | 52 of 52 |
| F2B17 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `136 + 8 * np.random.random_sample(480)` | `rng(42)`, then `136 + 8 * rand(480, 1)` | 430–479 | 50 of 50 |
| F2B18 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `18 + 40 * np.random.random_sample(113)` | `rng(42)`, then `18 + 40 * rand(113, 1)` | 64–112 | 49 of 49 |
| F2B19 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `4.2 + 5.3 * np.random.random_sample(540)` | `rng(42)`, then `4.2 + 5.3 * rand(540, 1)` | 491–539 | 49 of 49 |
| F2B20 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `160 + 220 * np.random.random_sample(784)` | `rng(42)`, then `160 + 220 * rand(784, 1)` | 735–783 | 49 of 49 |
| F2B21 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `210 + 180 * np.random.random_sample(845)` | `rng(42)`, then `210 + 180 * rand(845, 1)` | 796–844 | 49 of 49 |
| F2B22 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `3.6 + 1.3 * np.random.random_sample(418)` | `rng(42)`, then `3.6 + 1.3 * rand(418, 1)` | 369–417 | 49 of 49 |
| F2B23 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `1.16 + 0.16 * np.random.random_sample(235)` | `rng(42)`, then `1.16 + 0.16 * rand(235, 1)` | 186–234 | 49 of 49 |
| F2B24 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `2.18 + 0.34 * np.random.random_sample(174)` | `rng(42)`, then `2.18 + 0.34 * rand(174, 1)` | 125–173 | 49 of 49 |
| F2B25 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `0.85 + 0.55 * np.random.random_sample(296)` | `rng(42)`, then `0.85 + 0.55 * rand(296, 1)` | 247–295 | 49 of 49 |
| F2B26 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `4.1 + 1.2 * np.random.random_sample(601)` | `rng(42)`, then `4.1 + 1.2 * rand(601, 1)` | 552–600 | 49 of 49 |
| F2B27 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `12.2 + 3.6 * np.random.random_sample(662)` | `rng(42)`, then `12.2 + 3.6 * rand(662, 1)` | 613–661 | 49 of 49 |
| F2B28 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `37 + 9.5 * np.random.random_sample(723)` | `rng(42)`, then `37 + 9.5 * rand(723, 1)` | 674–722 | 49 of 49 |
| F2B29 | antioxidants-4586737-supplementary.xlsx | `np.random.seed(42)`, then `0.78 + 0.24 * np.random.random_sample(357)` | `rng(42)`, then `0.78 + 0.24 * rand(357, 1)` | 308–356 | 49 of 49 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this description |
| `table_s2_controls.csv` | sheet `Table S2 Controls`, transcribed (OSI computed from its formula) |
| `table_s1_patients.csv` | sheet `Table S1 Patients`, transcribed (OSI computed from its formula) |
| `table_1.csv`, `table_2.csv` | the article's Tables 1 and 2, transcribed from the article XML |
| `replay.py` | regenerates the 1,522 cells with NumPy and writes `compare.csv` |
| `compare.csv` | published, generated and difference for every reproduced cell, with its sheet row, ID, column and draw |
| `checks.py` | summary statistics, significance marks, unreproduced rows, reference ranges, PHPT 6 / PHPT 0 pairs |
| `screen/` | the PHPT 6 columns screened again with `rngdetect screen`, and its output (no match) |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This research received no external funding."
