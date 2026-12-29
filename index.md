---
title: Home
layout: default
nav_order: 1
permalink: /
description: >-
  An evidence-led reconstruction of the Egyptian General Authority of Survey
  prayer-time method, tested against its published calendar.
lang: en
direction: ltr
translation_url: /ar/
translation_status: translated
---

# Can ESA's prayer-time method be recovered?

The Egyptian General Authority of Survey (ESA, الهيئة المصرية العامة للمساحة) publishes six daily prayer times for cities across Egypt. It publishes the times to the nearest minute, but not the calculation details behind them.

This project asks whether the method can be recovered from those published minutes, and whether the reconstructed method reproduces the Authority's results.

**The method can be recovered.** The evidence points to the standard Egyptian calculation: {% include glossary-term.html key="fajr" label="Fajr" id="fajr-intro" %} at 19.5 degrees, Isha at 17.5 degrees, standard Shafi'i Asr, a flat horizon, and solar quantities evaluated at each prayer's own instant. City coordinates are inferred separately from the published times.

The project tests that {% include glossary-term.html key="reconstruction" label="reconstruction" %} against an archive of 146,669 observations. The archive preserves what ESA published, including values that appear to be wrong.

## How closely does the method reproduce ESA?

The historical sample covers 116,149 city-day rows and 696,894 individual prayer-time values. It runs from 1 January 2022 to 9 December 2026. The 2027 comparison is shown separately from that historical sample.

| Test set | Model tier | Values compared | Exact match | Within ±1 minute |
|---|---|---:|---:|---:|
| {% include glossary-term.html key="historical-scoring-sample" label="Historical sample" id="historical-scoring-sample-home" %} | {% include glossary-term.html key="fitted-tier" label="v2.1 fitted tier" id="fitted-tier-home" %} | 696,894 | **89.249%** | **99.821%** |
| Historical sample | {% include glossary-term.html key="physical-tier" label="v2.1 physical tier" id="physical-tier-home" %} | 696,894 | **87.880%** | **99.801%** |
| 2027 {% include glossary-term.html key="clean-subset" label="clean 75-city subset" %} | {% include glossary-term.html key="forward-validation" label="Forward validation" %} | 164,250 | **96.926%** | **99.998%** |
| 2027, all 78 cities | Forward validation | 170,820 | **93.244%** | **96.613%** |

An exact match means the rounded minute is the same as ESA's. A match within one minute allows a difference of one minute in either direction. At **99.998%**, the 2027 clean-subset result means about one value in 50,000 falls outside that range.

The fitted tier uses a global latitude correction of +0.020 degrees and a fitted horizon of −0.845 degrees. The physical tier uses the standard −0.833 degree horizon and no latitude correction. Both results are reported so readers can distinguish the physical constants from the small improvement obtained by fitting two global parameters.

## What the method uses

| Part of the calculation | Recovered result |
|---|---|
| {% include glossary-term.html key="fajr" label="Fajr" id="fajr-method-table" %} and Isha | 19.5° and 17.5°, applied nationally |
| Asr | Standard Shafi'i rule: one object-height plus the shadow at solar noon |
| Solar position | Declination and equation of time evaluated at each prayer's own instant |
| Horizon | Flat, with no elevation term |
| Coordinates | Effective per-city positions inferred from the published times |
| Rounding | Nearest minute |

The project does not claim to have identified the exact software ESA runs. It shows that a standard astronomical calculation with the recovered settings reproduces the Authority's published results.

## What the archive reveals

The archive is a faithful record of what ESA served. That does not mean every published value is astronomically correct.

- **ARENA-012 found 31 physically impossible rows in a 144,953-row snapshot** of the then-tracked export, with 36 rule violations across 23 cities. The scan was not rerun on the later 146,669-row archive.
- **In part of 2023, the published times for 18 cities imply incorrect effective coordinates.** The resulting times differ by up to 16 minutes.
- Dar al-Ifta republishes ESA's values. Twenty archived snapshots match exactly, so it is not an independent calculation.
- A comparison with salatcalendar.com remains incomplete because ten of the 24 city locations were not resolved by that service.

These findings matter because copying an Authority's table also copies its errors. A reconstruction can be useful as an independent check, not just as another copy of the same values.

## Start with the result, then follow the evidence

| Read | What you will find |
|---|---|
| [Executive summary](reports/executive-summary/) | The main findings, results and limits in one place. |
| [How the method was recovered](reports/reverse-engineering/) | The astronomy, the inversion, the recovered parameters and the accuracy tests. |
| [Data quality](reports/qc/) | How the archive was collected, checked and reconciled with ESA's live output. |
| [The reports index](reports/) | A guide to each report and the evidence it contains. |
| [The ten claims](reports/claims/) | Each major claim, its evidence and what could disprove it. |
| [Downloads](downloads/) | Six annual workbooks and the source CSV export. |
| [Full evidence record](findings/) | The experiments, corrections and decisions that built the project. |
| [Glossary](glossary/) | Definitions of the technical terms used on this site. |

## Where this could be wrong

The results have clear limits.

- **The exact ESA software is unknown.** The output is consistent with a Meeus solar ephemeris to within seconds. That does not prove ESA uses that specific implementation.
- **The coordinates are estimates.** Longitude is recovered to about ±0.02 degrees and latitude to about ±0.4 degrees. The original survey points have not been identified.
- **The horizon cannot be pinned to one value.** Minute-rounded data does not separate the physical −0.833 degree horizon from the fitted −0.845 degree value. Unrounded ESA times would help resolve this.
- **A small eastward coordinate offset remains unexplained.** It is not absorbed into the model as if it were measured.
- **The archive starts in 2022.** The 2015 worked example is a single-date check, not a historical series.
- **The 2027 score is forward validation, not a blind test.** The calendar was excluded from numerical parameter fitting but consulted once during D-030 to choose the Asr convention. The next untouched calendar is 2028.

## What this project is, and what it is not

This is an independent study of the prayer times ESA publishes. It is not a religious authority, a fatwa, or a prayer-time application. It does not tell readers which timetable they should follow. It documents a method, tests it against published values, and makes the evidence available for others to inspect.

## The archive

The tracked archive contains 2,191 dates from 1 January 2022 to 31 December 2027. It holds 146,669 {% include glossary-term.html key="city-day" label="city-day rows" %} and 880,014 {% include glossary-term.html key="published-value" label="published values" %}. Each row is copied from ESA's server output. No prayer time in the archive was calculated or interpolated by this project.

The CSV export is the source for the working database and the six annual workbooks. Anyone can check the database rebuild with:

```sh
node scripts/rebuild_db.mjs --force
node scripts/rebuild_db.mjs --verify
```

The command must print `IDENTICAL`. The [repository](https://github.com/abdo2048/Prayer-Times-ESA-Research) contains the export, source material, scripts and full evidence record.
