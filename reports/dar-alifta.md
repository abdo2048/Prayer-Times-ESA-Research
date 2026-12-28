---
title: "Dar al-Ifta"
layout: default
nav_order: 6
permalink: /reports/dar-alifta/
lang: en
direction: ltr
translation_url: /ar/reports/dar-alifta/
translation_status: translated
---

# Dar al-Ifta republishes ESA's prayer times

Dar al-Ifta al-Misriyyah (دار الإفتاء المصرية), Egypt's official fatwa body, also displays daily prayer times. The key question is whether it calculates those times independently or republishes the values served by the Egyptian General Authority of Survey.

The evidence points to republication. A live comparison matched all 24 values tested. A second comparison of archived snapshots matched all 20 snapshots across sixteen months.

## How Dar al-Ifta serves the times

The prayer table comes from a small server-side endpoint:

```
GET https://www.dar-alifta.org/ar/Partial/_TimePrayer?town=<city>
```

Direct requests confirmed these behaviours:

- No session, cookie, viewstate or authentication is required. A plain GET returns the table.
- The endpoint serves the current day. A `date=` parameter is ignored.
- One city is requested at a time through the `town` parameter.
- An unknown town silently falls back to Cairo. A harvester must check the selected city rather than trusting a successful response.
- The city selector contains a value of `45792`, which appears to be a database ID rather than a place name.

A Cairo response contains six time strings, but no AM or PM markers. The spacing and leading zeroes are also inconsistent. These details matter when another application parses the fragment.

## Live comparison

On 7 December 2026, the ESA calendar and Dar al-Ifta endpoint were queried for the same four cities.

| City | Values compared | Identical | Different |
|---|---:|---:|---:|
| القاهرة (Cairo) | 6 | 6 | 0 |
| الأسكندرية (Alexandria) | 6 | 6 | 0 |
| أسوان (Aswan) | 6 | 6 | 0 |
| الأقصر (Luxor) | 6 | 6 | 0 |
| **Total** | **24** | **24** | **0** |

All 24 values were identical, not merely within one minute.

## Archived comparison

A single day cannot show whether the match persists. The project therefore retrieved the endpoint from Internet Archive snapshots and compared each result with the matching ESA archive row.

The process used `scripts/dar_wayback_discover.mjs` to find snapshots, then `scripts/dar_wayback_harvest.mjs` to retrieve and parse the six times. The comparison is stored in `data/dar_wayback.json`.

**Result: 20 snapshots from April 2025 to November 2026. All 20 matched ESA. No values differed.**

The snapshots span sixteen months, including a daylight-saving change and a leap-year boundary. That long, exact agreement supports the conclusion that Dar al-Ifta republishes ESA's values.

## Why the two sites can look different

Three display problems can make the same values appear to disagree.

1. **Dhuhr can appear with a PM marker.** The full-page display showed Cairo's Dhuhr as `11:46 م`, or 11:46 PM, where the time should be marked AM.
2. **The fragment omits AM and PM markers.** It returns strings such as `5 :5` and `2:36`. A consumer that assumes PM can shift several prayers by twelve hours.
3. **The next-prayer highlight uses the wrong Asr hour.** The page compares against a hardcoded hour of 2 in an otherwise 24-hour calculation. After noon, the highlight can point to the wrong row.

These are display and parsing problems. They do not show a difference in the underlying prayer-time calculation.

## What this comparison establishes

Dar al-Ifta is a second host for the same published numbers. Its output is useful as corroboration that ESA served those values. It is not an independent test of ESA's method because the two sites do not appear to run separate calculations.

The endpoint is also not a substitute for a historical archive. It serves the current day only, and the available Wayback coverage is sparse.

## Reproduce the comparison

From the repository's `scripts` directory:

```bash
node dar_wayback_harvest.mjs --compare
```

The live endpoint can be checked directly:

```bash
curl "https://www.dar-alifta.org/ar/Partial/_TimePrayer?town=%D8%A7%D9%84%D9%82%D8%A7%D9%87%D8%B1%D8%A9"
```

Compare the returned times with the same date and city on [ESA's prayer-times page](https://www.esa.gov.eg/praytimes.aspx).
