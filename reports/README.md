---
title: "The reports"
layout: default
nav_order: 2
permalink: /reports/
lang: en
direction: ltr
translation_url: /ar/reports/
translation_status: translated
---

# Read the research

The reports answer different questions. You do not need to read them all in order. Start with the executive summary for the findings, or go directly to the question you want to check.

## How to read the evidence labels

The reports use four labels. They describe the strength of the evidence behind a claim, not the confidence of the person writing it.

| Label | Meaning |
|---|---|
| **Established** | Measured directly and reproducible from the tracked archive. |
| **Strongly supported** | Measured, with a competing explanation tested and ruled out. A stated uncertainty may remain. |
| **Plausible, unresolved** | Consistent with the evidence, but not separated from another possible explanation. |
| **Rejected or superseded** | Once proposed, but withdrawn after later evidence. It remains in the record so readers can see what changed. |

A report may contain claims with different labels. The label belongs to the claim, not automatically to the whole document.

## The main reports

| Report | Question it answers | What it contains |
|---|---|---|
| [Executive summary](executive-summary/) | What did the project find? | The recovered method, the accuracy results, the archive findings and the limits. |
| [How ESA computes the prayer times](reverse-engineering/) | Can the method be recovered from the published minutes? | The astronomy, the parameter recovery, the model comparison and the remaining uncertainties. |
| [Data quality](qc/) | Is the archive a faithful copy of what ESA published? | Coverage, collection method, cross-checks, missing city-days and impossible rows. |
| [Dar al-Ifta](dar-alifta/) | Is Dar al-Ifta a second calculation? | A comparison of live values and archived snapshots. |
| [salatcalendar.com vs ESA](salatcalendar-vs-esa/) | Why does another calculator still differ? | A comparison by city and prayer. Ten city results are void because the service returned unresolved locations. |

## Reference files

| File | Use it when |
|---|---|
| [The ten claims](claims/) | You want each main claim, its status, the number behind it and what could disprove it. |
| [Sources registry](sources-registry/) | You want to know which outside sources were considered but not used, and why. |
| [Full evidence record](../findings/) | You want the experiments, corrections and decisions in chronological order. |
| [Technical glossary](../glossary/) | You want the meaning of terms used across the site. |
| [Downloads](../downloads/) | You want the annual workbooks or the tracked CSV archive. |

## Where this could be wrong

The reports do not identify ESA's exact software. They do not recover the original survey-station coordinates to survey precision. The tracked archive begins in 2022, so the reports do not establish how the method performed in earlier years.

The 2027 result is labelled forward validation. The calendar was excluded from numerical parameter fitting but consulted once during Asr method selection. It is not an untouched test set. The next genuinely untouched calendar is 2028.

The archived values are what ESA published. Some of those values are demonstrably inconsistent with the solar events they are meant to describe. The reports distinguish faithful transcription from physical accuracy throughout.
