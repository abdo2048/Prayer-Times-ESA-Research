---
title: "Downloads"
layout: default
nav_order: 11
permalink: /downloads/
description: >-
  The prayer-time archive as files: six annual Excel workbooks generated from the
  Authority's own published calendar, and the gzipped CSV export the whole project
  is rebuilt from.
lang: en
direction: ltr
translation_url: /ar/downloads/
translation_status: translated
---

# Downloads

This page provides two forms of the archive. The annual workbooks are designed for reading, filtering and printing. The CSV export is the source data used to rebuild the database and workbooks.

**These files contain ESA's published times.** They are not a calculated timetable. Values that appear physically impossible are preserved and explained in the workbook notes.

The files are stored in the repository rather than served by the website. The links below open the files directly on GitHub.

## Where the times came from

The workbooks preserve the six times ESA published on its [daily prayer-times page](https://www.esa.gov.eg/praytimes.aspx). The archive was collected directly from that page through its ASP.NET WebForms calendar postback. The six harvest runs took place between **2026-12-07 and 2026-12-17**. Each request returned the Authority's city table for one date. The project did not calculate or interpolate the times in these files.

ESA also served its own 2027 calendar ahead of the year. Those values were harvested on **2026-12-16** and are included as published. The [data-quality report](../reports/qc/) explains how the archive was collected and checked.

---

## Annual workbooks, 2022 to 2027

There is one workbook for each year. The six files were generated from the archive on **2026-12-24** with `scripts/make_workbooks.py`. No prayer time was typed or corrected by hand. When rebuilt from the same database on the same platform, the files reproduce byte for byte. CI rebuilds all six and compares their cells, styles, notes and internal workbook parts.

| Year | File | Rows | Cities | Rows carrying a note |
|---|---|---|---|---|
| 2022 | [2022.xlsx](https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/workbooks/2022.xlsx) | 2,783 | 79 | 0. Partial year at source. See its Read Me. |
| 2023 | [2023.xlsx](https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/workbooks/2023.xlsx) | 29,565 | 81 | 42 notes, 3,877 rows filled |
| 2024 | [2024.xlsx](https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/workbooks/2024.xlsx) | 28,914 | 79 | 5 notes, 5 rows filled |
| 2025 | [2025.xlsx](https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/workbooks/2025.xlsx) | 28,469 | 78 | 0 |
| 2026 | [2026.xlsx](https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/workbooks/2026.xlsx) | 28,468 | 78 | 0 |
| 2027 | [2027.xlsx](https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/workbooks/2027.xlsx) | 28,470 | 78 | 0 |

The six workbooks together cover **146,669 city-day rows**, **2,191 dates** and **880,014 published values**. The number of cities changes from year to year because ESA's roster changed. Each workbook lists the cities that do not appear in that year's source data.

### What each workbook contains

Every file has the same four sheets:

| Sheet | What it holds |
|---|---|
| **Prayer Times** | One row per city-day. The six prayer times are real Excel time values formatted `h:mm AM/PM`, so they sort and difference correctly - there is no display-only text column anywhere in the sheet. |
| **Notes** | What must not be misread in that year, plus one row per affected date window, naming the city, the date and the size of the problem. |
| **Locations** | City key, Arabic name, English name and the number of days that city appears in that year. |
| **Read Me** | That year's coverage, the cities absent from its roster, and the caveats specific to it. |

**Colour points to a note. It does not mean that the project changed the time.** In 2023, rows are shaded from the first affected date through 31 December because the coordinate problem continued for the rest of the year. The Notes sheet gives the city, start date and measured offset. In 2024, five rows are shaded because the published times are physically impossible. No other year has shaded rows.

The Arabic city name is the source label. The English name is included to make the workbook easier to use for readers who do not read Arabic.

### Notes about 2027 and 2022

The 2027 workbook contains ESA's own published forward calendar. It was not used to fit the numerical parameters, but it was consulted once during D-030 to choose the Asr convention. The model's 2027 score is therefore forward validation, not an untouched test. The next untouched calendar is 2028.

The 2022 workbook is short because ESA served only January data for 76 of its 79 cities. This is a source limitation, not a gap created when the archive was collected. The workbook Read Me identifies the affected cities.

---

## The CSV export

The gzipped UTF-8 CSV files are the tracked source data. The database and the annual workbooks are rebuilt from these files.

| File | Size | What it is |
|---|---|---|
| [observations.csv.gz](https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/export/observations.csv.gz) | 2.85 MB | All 146,669 rows, 15 columns. |
| [days.csv.gz](https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/export/days.csv.gz) | 22 KB | The fetch ledger: one row per calendar date fetched (2,191). |
| [runs.csv.gz](https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/export/runs.csv.gz) | <1 KB | The six harvest runs and their statistics. |
| [observations.sha256](https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/export/observations.sha256) | <1 KB | {% include glossary-term.html key="observations-digest" label="Observations digest" id="observations-digest-downloads" %} for the date, city key and six prayer-time columns in every row, checked by `rebuild_db.mjs --verify`. |
| [schema.sql](https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/schema.sql) | <1 KB | Table definitions. |

On a fresh clone, create the local working database from the tracked CSV export, then verify the observation inputs:

```sh
node scripts/rebuild_db.mjs --force
node scripts/rebuild_db.mjs --verify
```

The `--force` command creates the persistent local file `data/esa.sqlite`. The `--verify` command builds a temporary database and checks the observations digest; it does not create or refresh the persistent file. `IDENTICAL` confirms that the date, city key and six prayer-time columns match. It is not a byte-for-byte checksum of the complete SQLite database, its other tables or harvesting metadata.

The `city_label` field preserves ESA's Arabic label, including tatweel characters. The `raw_times` field preserves the time strings as served, including inconsistent spacing and omitted leading zeroes. Use `city_key` when joining records because it is the normalized key.

---

## Checksums

SHA-256 of each workbook as committed. If a file you download does not match the
hash for its year, it is not the file this site describes.

```
2022.xlsx   57F6E553268AA1A090C7464FF5F359144B6BE8240F0BF08F7DA68D51632FC5AC
2023.xlsx   1FF1595A36C3E758C1FAFA32F83CB52B61E9AD5489C6811B15AB27E2F3AD54B0
2024.xlsx   5BA60021E95A2729E29E011A4539C53D3A95158BB006C9968D0EF6B45CBBDCF4
2025.xlsx   FA36619A5ABC77243C7674EBE260DB182E6C204A80741F22B353DB601DBF30EE
2026.xlsx   325AEB254C0FBBF6A07E2AD6927D39E366164EE2FFCCE0008A23334CB670221E
2027.xlsx   115DB9E60168D6F7AD4387D718B3953065853E1CEA6F483A8086E55071DF35E5
```

On Windows: `Get-FileHash 2023.xlsx -Algorithm SHA256`. On macOS or Linux:
`sha256sum 2023.xlsx`.

---

## How the files are produced

```
data/esa.sqlite  (59 MB, gitignored, rebuilt from the CSV export)
      │
      ├── scripts/make_workbooks.py --all
      │        per year: roster from the archive, notes from the measured
      │        defect windows, names from data/city_names_en.json
      │
      └── data/workbooks/2022.xlsx … 2027.xlsx   ← the files above
```

The 2023 note text is generated from `data/city_era_breakpoints.md`, the registry
of coordinate changes recovered for that year, and from arithmetic on the
published values. No note is written by hand and no note states anything the
archive does not show.

Rebuild them yourself:

```sh
python scripts/make_workbooks.py --year 2023     # one year
python scripts/make_workbooks.py --all          # all six
```

Requires Python 3.11 and openpyxl 3.1.5. The generator reads the database and
writes the workbooks, it never writes to the archive. To check the committed
files without touching the tree, run `python scripts/check_workbooks.py`: it
rebuilds all six into a scratch directory, compares them with the files above,
and prints a part- or cell-level diff if anything moved. That is the same check
the repository's `verify` workflow runs.

---

## What these files do and do not represent

- **They are not a religious authority.** They are a transcription of what the
  Authority publishes, with its errors preserved and marked.
- **The filled rows are the Authority's errors, not transcription errors.** Where
  a time is filled and noted, the published value is reproduced exactly and the
  note says why it cannot be right.
- **Nothing here is modelled or corrected.** These files show what the Authority published. The reconstruction is covered separately in the [main report](../reports/reverse-engineering/). Keeping published values and calculated values separate makes the archive easier to audit.
- **2027 is not an independent test.** See the note above.

*The method and the evidence are in the reports, the files are here so that the
claims can be checked against the same numbers they were checked against.*
