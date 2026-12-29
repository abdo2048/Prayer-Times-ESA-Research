---
title: "Executive summary"
layout: default
nav_order: 3
permalink: /reports/executive-summary/
lang: en
direction: ltr
translation_url: /ar/reports/executive-summary/
translation_status: translated
---

# Executive summary

This project reconstructs the prayer-time method used by the Egyptian General Authority of Survey (ESA). It works from the times ESA publishes, rather than from access to the Authority's calculation software or internal database.

The main result is clear: the method can be recovered from the published minutes. The reconstructed method follows the standard Egyptian convention and reproduces 89.249% of the {% include glossary-term.html key="historical-scoring-sample" label="historical scoring sample" id="historical-scoring-sample-intro" %} exactly. It comes within one minute for 99.821% of the values.

## The archive

The archive contains **146,669 {% include glossary-term.html key="city-day" label="city-day rows" %}** across **2,191 dates**, from 1 January 2022 to 31 December 2027. Every row is ESA server output. The project did not calculate, interpolate or fill missing prayer times in this archive.

The archive was checked against several independent records:

- A live re-fetch of 1,944 rows found no differing cells.
- All 174 values read from an ESA printed Ramadan sheet match the archive.
- Twenty archived Dar al-Ifta snapshots match ESA's values.
- Rebuilding from the tracked CSV export reproduces the {% include glossary-term.html key="observations-digest" label="observations digest" id="observations-digest-archive" %}: the date, city key and all six prayer-time columns match. It does not cover the other SQLite tables or harvesting metadata.

The archive also has limits. ESA omitted three city-days. The roster of cities changed over time. The 334 rows served for Menouf from February to December 2022 cannot be used as a national sample. The archive's Hijri column is not a reliable date key.

## The recovered method

| Part of the calculation | Result |
|---|---|
| {% include glossary-term.html key="fajr" label="Fajr" %} angle | **19.5°** |
| Isha angle | **17.5°** |
| Asr | **Standard Shafi'i rule**: one object-height plus the shadow at noon |
| {% include glossary-term.html key="solar-declination" label="Solar declination" %} | Evaluated at each prayer's own instant |
| {% include glossary-term.html key="equation-of-time" label="Equation of time" %} | Evaluated at each prayer's own instant |
| Horizon | **−0.833°** physical, **−0.845°** fitted |
| Elevation | No elevation term |
| Coordinates | Effective city positions inferred from the published times |
| Rounding | Nearest minute |

The Fajr and Isha angles are the same across the cities in the tested sample. The coordinates vary by city and, in some cases, by time period. Those positions are inferred from the prayer times. They are not a direct copy of ESA's internal coordinate records.

The standard Shafi'i Asr rule fits the data. The project does not find evidence that ESA uses a different shadow rule.

## How well does the reconstruction perform?

The sample contains **116,149 rows and 696,894 values**. It is frozen at 9 December 2026 and excludes 334 Menouf-only rows that cannot be assigned a national time zone.

| Test set | Tier | Values | Exact match | Within ±1 minute |
|---|---|---:|---:|---:|
| Historical sample | {% include glossary-term.html key="fitted-tier" label="v2.1 fitted tier" id="fitted-tier-historical" %} | 696,894 | **89.249%** | **99.821%** |
| Historical sample | {% include glossary-term.html key="physical-tier" label="v2.1 physical tier" id="physical-tier-historical" %} | 696,894 | **87.880%** | **99.801%** |
| 2027 clean 75-city subset | {% include glossary-term.html key="forward-validation" label="Forward validation" %} | 164,250 | **96.926%** | **99.998%** |
| 2027 all 78 cities | Forward validation | 170,820 | **93.244%** | **96.613%** |

An exact match means the rounded minute is identical to ESA's. At **89.249%**, roughly one in nine historical values differs from the printed minute. At **99.821%** within one minute, about two values in every 1,000 fall outside that range. The 2027 clean-subset result of **99.998%** means about one value in 50,000 falls outside the one-minute range.

The fitted tier uses a global latitude correction of +0.020 degrees and a fitted horizon of −0.845 degrees. The physical tier uses the conventional −0.833 degree horizon and no fitted latitude correction. Both are reported because they answer different questions.

The earlier v1 model scored 80.240% exact and 99.667% within one minute on the historical sample. It evaluated the Sun's declination once at noon and reused it for the other prayers. Evaluating the solar quantities at each event time raised exactness without adding a free parameter. The v2.1 Asr correction then improved the Asr result further.

## What the archive shows about ESA's published output

The reconstruction does not reproduce every published value. Some disagreements come from errors in ESA's own table.

- **ARENA-012 found 31 physically impossible rows in a 144,953-row snapshot** of the then-tracked export (0.021%). They include noon values at or before sunrise, inverted twilight times and times in the wrong order. The scan recorded 36 rule violations across 23 cities. It was not rerun on the later 146,669-row export, so this is not a full-archive scan.
- **During part of 2023, the published times for 18 cities imply incorrect effective coordinates.** Their prayer times differ by up to 16 minutes.
- **Dar al-Ifta republishes ESA's times.** Twenty archived snapshots match exactly. This confirms the data was republished by a second host, but it does not independently confirm the calculation method.
- **The salatcalendar.com comparison is incomplete.** Ten of the 24 locations could not be resolved by the service and were compared against a fallback location. Those ten results are void. The remaining fourteen cities show exact-match rates from 21% to 64%.

The distinction matters. A faithful copy of published data can preserve an error. An independent reconstruction can help identify where that has happened.

## Where this could be wrong

These limits define what the project can and cannot establish.

- **The exact software used by ESA is not identified.** A Meeus ephemeris reproduces the solar positions to the required precision, but other high-quality ephemerides would produce comparable results.
- **The coordinates are not survey-grade measurements.** Longitude is recovered to about ±0.02 degrees and latitude to about ±0.4 degrees. The original survey-station identities remain unknown.
- **The fitted and physical horizon values cannot be separated with minute-only data.** The physical value is −0.833 degrees. The fitted value is −0.845 degrees. Unrounded times from ESA would help distinguish them.
- **A small eastward coordinate offset remains unexplained.** It is visible in the comparison but is not treated as a recovered parameter.
- **The archive begins in 2022.** The 2015 worked example is one date, not a continuous earlier record.
- **The 2027 result is forward validation, not a blind test.** ESA's 2027 calendar was excluded from numerical parameter fitting but consulted once during D-030 to choose the Asr convention. The next untouched calendar is 2028.

## Why the work matters

The method is no longer an undocumented set of assumptions. It is a reconstruction that can be checked against the same published values, with its sample, exclusions and limits stated.

The archive also gives other researchers and developers a reproducible way to test Egyptian prayer-time calculations. They can compare a method against the Authority's output without confusing a copied timetable with an independent calculation.

## Read next

| Question | Report |
|---|---|
| How was the method recovered? | [How ESA computes the prayer times](../reverse-engineering/) |
| Can the archive be trusted? | [Data quality](../qc/) |
| Does Dar al-Ifta calculate independently? | [Dar al-Ifta](../dar-alifta/) |
| What happened in the salatcalendar comparison? | [salatcalendar.com vs ESA](../salatcalendar-vs-esa/) |
| What are the ten main claims and how could they be disproved? | [The claims](../claims/) |
| Which outside sources were not used? | [Sources registry](../sources-registry/) |
| Where is the full experiment record? | [FINDINGS.md](../../findings/) |
