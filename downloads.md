---
title: "Downloads"
layout: default
nav_order: 11
permalink: /downloads/
description: >-
  Six annual source workbooks, a separate research-adjusted 2027 companion, and
  the gzipped CSV export used to rebuild the archive and source workbooks.
lang: en
direction: ltr
translation_url: /ar/downloads/
translation_status: translated
---

# Downloads

This page provides the six annual source workbooks and the CSV data from which they are rebuilt. It also provides a separate research-adjusted companion for 2027.

**The annual source workbooks preserve ESA's published times.** They are not calculated timetables. Values that appear physically impossible are preserved and explained in the workbook notes. The separate 2027 companion contains research-calculated alternatives for three documented source-table defects, while retaining the original ESA values for comparison.

The files are stored in the repository rather than served by the website. The links below open the files directly on GitHub.

## Where the times came from

The workbooks preserve the six times ESA published on its [daily prayer-times page](https://www.esa.gov.eg/praytimes.aspx). The archive was collected directly from that page through its ASP.NET WebForms calendar postback. The six harvest runs took place between **2026-12-07 and 2026-12-17**. Each request returned the Authority's city table for one date. The project did not calculate or interpolate the times in these files.

ESA also served its own 2027 calendar ahead of the year. Those values were harvested on **2026-12-16** and are included as published. The [data-quality report](../reports/qc/) explains how the archive was collected and checked.

---

## Annual workbooks, 2022 to 2027

There is one source workbook for each year. The 2022–2026 files were generated from the archive on **2026-12-24**; the 2027 source workbook was regenerated on **2026-12-31** to add the newly documented source-anomaly notes. No prayer time was typed or changed in any source edition. Rebuilds from the same database on the same platform reproduce the files byte for byte. CI rebuilds all six annual source workbooks and compares their cells, styles, notes and internal workbook parts.

| Year | File | Rows | Cities | Rows carrying a note |
|---|---|---|---|---|
| 2022 | [2022.xlsx](https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/workbooks/2022.xlsx) | 2,783 | 79 | 0. Partial year at source. See its Read Me. |
| 2023 | [2023.xlsx](https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/workbooks/2023.xlsx) | 29,565 | 81 | 42 notes, 3,877 rows filled |
| 2024 | [2024.xlsx](https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/workbooks/2024.xlsx) | 28,914 | 79 | 5 notes, 5 rows filled |
| 2025 | [2025.xlsx](https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/workbooks/2025.xlsx) | 28,469 | 78 | 0 |
| 2026 | [2026.xlsx](https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/workbooks/2026.xlsx) | 28,468 | 78 | 0 |
| 2027 | [ESA as published](https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/workbooks/2027.xlsx) · [Research-adjusted edition](https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/workbooks/2027-research-adjusted.xlsx) | 28,470 | 78 | 4 notes; 1,095 daily rows shaded in the source edition |

The six annual source workbooks together cover **146,669 city-day rows**, **2,191 dates** and **880,014 published values**. The number of cities changes from year to year because ESA's roster changed. Each workbook lists the cities that do not appear in that year's source data.

### The two 2027 editions

**ESA as published** preserves every daily prayer time exactly as it appears in the harvested Authority calendar. Its Notes sheet now has four entries:

- **طابا:** the daily timetable uses the wrong longitude.
- **الحمام:** all 365 daily rows, across all six prayer columns, are digit-identical to الفيوم's timetable.
- **بلطيم:** the daily timetable is displaced and consistent with a partly swapped coordinate pair.
- **مرسى مطروح:** a separate note records the duplicate in the Ramadan 1448 imsakiyya. Its annual daily timetable is supported by the historical reference position and is not changed.

The first three defects affect 365 city-day rows each, so **1,095 rows are shaded** in the source workbook. The Matrouh Ramadan note does not shade or change its daily rows.

**The research-adjusted companion** keeps the original source values in the **ESA Published Times** sheet and provides a separate **Research-Adjusted Times** sheet. Only طابا, الحمام and بلطيم are recalculated, for 365 dates each; the other 75 city blocks remain as published. The companion also contains a **Correction Log**, a **Value-by-Value Audit** of all 6,570 recalculated prayer cells, **Method & Sources**, and a **Ramadan 1448 Comparison** sheet. The original Read Me, Notes and Locations sheets are retained.

Replacement times use the historical inferred effective positions in `data/city_fit.json` and the canonical v2.1 fitted tier: horizon −0.845°, global latitude bias +0.020°, Fajr 19.5°, Isha 17.5°, Shafi'i Asr, event-instant solar evaluation and nearest-minute rounding. No parameter fitting or sweep is performed for this companion. The inferred positions are not surveyed GPS coordinates.

**The research-adjusted edition is not an official ESA correction or publication.** It is a transparent, reproducible research alternative. It does not change the archive, the source workbook, or the tracked CSV export. The daily rows for مرسى مطروح are retained because its documented duplication is in the separate Ramadan table, not the annual daily table.

### What each workbook contains

Every file has the same four sheets:

| Sheet | What it holds |
|---|---|
| **Prayer Times** | One row per city-day. The six prayer times are real Excel time values formatted `h:mm AM/PM`, so they sort and difference correctly - there is no display-only text column anywhere in the sheet. |
| **Notes** | What must not be misread in that year, plus one row per affected date window, naming the city, the date and the size of the problem. |
| **Locations** | City key, Arabic name, English name and the number of days that city appears in that year. |
| **Read Me** | That year's coverage, the cities absent from its roster, and the caveats specific to it. |

**Colour points to a note. It does not mean that the project changed the source time.** In 2023, rows are shaded from the first affected date through 31 December because the coordinate problem continued for the rest of the year. In 2024, five rows are shaded because the published times are physically impossible. In the 2027 source edition, the three documented daily-table defects shade 1,095 city-day rows. The separate Ramadan 1448 issue for مرسى مطروح is noted without shading its annual daily rows.

The Arabic city name is the source label. The English name is included to make the workbook easier to use for readers who do not read Arabic.

### Notes about 2027 and 2022

The 2027 ESA source workbook contains the Authority's published forward calendar, with its documented city/table defects flagged but not repaired. It was not used to fit the numerical parameters, but it was consulted once during D-030 to choose the Asr convention. The model's 2027 score is therefore forward validation, not an untouched test. The next untouched calendar is 2028. The research-adjusted companion is a separate calculation and must not be confused with the published source table.

The 2022 workbook is short because ESA served only January data for 76 of its 79 cities. This is a source limitation, not a gap created when the archive was collected. The workbook Read Me identifies the affected cities.

---

## The CSV export

The gzipped UTF-8 CSV files are the tracked source data. The database and six annual source workbooks are rebuilt from these files. The separate 2027 companion is generated from the rebuilt database and the 2027 source workbook using the documented reconstruction.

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

SHA-256 of each annual source workbook and the separate 2027 research-adjusted companion as committed. If a downloaded file does not match its listed hash, it is not the file described here.

```
2022.xlsx   57F6E553268AA1A090C7464FF5F359144B6BE8240F0BF08F7DA68D51632FC5AC
2023.xlsx   1FF1595A36C3E758C1FAFA32F83CB52B61E9AD5489C6811B15AB27E2F3AD54B0
2024.xlsx   5BA60021E95A2729E29E011A4539C53D3A95158BB006C9968D0EF6B45CBBDCF4
2025.xlsx   FA36619A5ABC77243C7674EBE260DB182E6C204A80741F22B353DB601DBF30EE
2026.xlsx   325AEB254C0FBBF6A07E2AD6927D39E366164EE2FFCCE0008A23334CB670221E
2027.xlsx   DF9B1900C24B614BB44CD881FD9C51D12FB67FA523C72E868CE36C11DD0F113B
2027-research-adjusted.xlsx   985198BBC90234A762B13DCE96B21DF74441E52AC08DF57B0F7F0B6DEBAB306C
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
      ├── data/workbooks/2022.xlsx … 2027.xlsx   ← six ESA-as-published source files
      └── data/workbooks/2027-research-adjusted.xlsx   ← separate research companion
```

The 2023 note text is generated from `data/city_era_breakpoints.md`. The 2027 source workbook's four notes are generated from the documented city-table findings and their date/city scope. The research-adjusted companion is generated by `scripts/generate_2027_research_times.mjs` and `scripts/make_research_adjusted_2027.py`; it applies the existing v2.1 fitted tier to the three documented cities without fitting new parameters. Neither generator writes to the observations archive.

Rebuild them yourself:

```sh
python scripts/make_workbooks.py --year 2027     # one source year
python scripts/make_workbooks.py --all          # all six source years
python scripts/make_research_adjusted_2027.py --input data/workbooks/2027.xlsx --output data/workbooks/2027-research-adjusted.xlsx
python scripts/check_2027_workbooks.py           # focused 2027 pair check
```

Requires Python 3.11 and openpyxl 3.1.5. The generator reads the database and
writes the workbooks, it never writes to the archive. To check the committed
files without touching the tree, run `python scripts/check_workbooks.py`: it
rebuilds all six annual source files and the research-adjusted companion into a
scratch directory, compares their workbook parts/cells with the committed files,
and reports any drift. `check_2027_workbooks.py` is the focused check for the
two 2027 editions.

---

## What these files do and do not represent

- **They are not a religious authority.** They are a transcription of what the
  Authority publishes, with its errors preserved and marked.
- **The filled rows are the Authority's errors, not transcription errors.** Where
  a time is filled and noted, the published value is reproduced exactly and the
  note says why it cannot be right.
- **The six annual source editions are not modelled or corrected.** They show what the Authority published, with source defects preserved and marked.
- **The 2027 companion is different by design.** It contains the original daily table in one sheet and a separate research-calculated alternative for طابا, الحمام and بلطيم. These are not official ESA corrections. The reconstruction is covered in the [main report](../reports/reverse-engineering/), and the companion's Method & Sources sheet identifies the parameters and reference positions used.
- **2027 is not an independent test.** See the note above.

*The method and the evidence are in the reports, the files are here so that the
claims can be checked against the same numbers they were checked against.*
