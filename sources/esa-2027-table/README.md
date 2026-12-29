# ESA's own 2027 calendar

The Authority's published 2027 prayer table, captured in December 2026.

| File | What it is |
|---|---|
| `685.pdf` | The table as issued. Creator `Microsoft Excel 2019`, author `shimaa`, produced 2026-12-08 14:42:42 Egypt Standard Time, passed through iLovePDF. It contains the daily calendar and additional Ramadan/Eid pages. |
| `prayer_times_2027_egypt.xlsx` | The corresponding workbook. |

## How the calendar is used in this research

This is the **2027 forward-validation source set**. The numerical parameters
were fitted on 2022-01-01 through 2026-12-09, without using 2027 values in the
parameter fit. However, D-030 consulted the 2027 calendar once to select the
Asr convention used in v2.1. The 2027 result must therefore be described as
forward validation, not as a fully blind or untouched test.

The v2.1 fitted tier scores **96.926% exact / 99.998% within ±1 minute** on the
clean 75-city subset (164,250 values). The physical tier scores
**94.645% / 99.998%** on the same clean subset. The all-city results are also
reported separately because the Authority's 2027 calendar contains known
label/row defects.

The 2027 calendar is not used as a source for the model's fitted horizon or
latitude correction. The next untouched calendar year is 2028.

## What it cannot support

- **Not ground truth about the sky.** It records what the Authority published,
  including defects. The 2027 validation excludes the three mislabelled cities
  from the clean 75-city score and also reports the full 78-city result.
- **Not a wholly blind test.** D-030 used the calendar once to select the Asr
  convention. Keep the term *forward validation*.
- **Not evidence of an annual rule.** It is one calendar year. Agreement with
  earlier years is evidence against annual retuning, not proof of a separate
  2027 parameter set.
- **Its Hijri companion column is not a reliable harvest date key.** See the
  archive audit in FINDINGS.md Section 17.5.

## Reproducing the extraction

```sh
python scripts/pdf685_extract2.py
```

The script writes `data/pdf685.json` and diagnostic text files. It reads the
PDF text layer rather than running OCR. Its `SRC` points to a local
pre-extracted page dump outside the repository. If that file is unavailable,
recreate it from the tracked original PDF with:

```sh
pdftotext -layout sources/esa-2027-table/685.pdf
```
