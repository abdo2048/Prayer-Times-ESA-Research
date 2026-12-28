---
title: "Sources registry"
layout: default
nav_order: 8
permalink: /reports/sources-registry/
lang: en
direction: ltr
translation_url: /ar/reports/sources-registry/
translation_status: pending
---

# Sources considered but not used

The `sources/` folder contains material that the reports cite as evidence. This registry records other material that the project examined and deliberately left out.

These entries do not support any result or percentage in the reports. Each entry explains what the material contains, why it was not used, and what it must not be used to claim. A source can be useful for one question and unsuitable for another.

---

## Sources used as evidence

Stated once here so the contrast is explicit: see `sources/README.md` for the
full description of each.

| Collection | What it is | Cited for |
|---|---|---|
| `esa-2027-table/` | ESA's own 2027 calendar, PDF and XLSX | Forward-validation data; consulted once for D-030 Asr method selection, so not an untouched blind test (section 12) |
| `accurate-times-5.7/` | Eight screenshots of Accurate Times settings | The only parameters we can *read* rather than infer (section 20.6) |
| `esa-facebook/` | Two prayer cards published by ESA | Two out-of-sample checks (section 17) |
| `esa-press-pages/` | Three HTML captures of the print sector | Printing and calculation are different sectors (section 13.4.1) |
| `literature/` | Peer-reviewed and traditional material, plus OCR | The documentary trail (section 15, section 16, section 20) |

---

## Sources examined and set aside

### Geographic boundary and place data

These were examined while trying to recover ESA's per-city coordinates. **None
of them appears in any number in this repository.** The coordinate recovery in
`reports/reverse-engineering.md` section 8 comes from the archive itself: times fitted
against a Meeus ephemeris: not from any of these.

| Source | Publisher / origin | What it contains | Why it is not incorporated | What it must not be used for |
|---|---|---|---|---|
| **Open Admin Data Egypt** | Open Admin Data community dataset, derived from administrative sources | Administrative hierarchy and boundaries, bilingual names, and WGS84 `geo.lat` / `geo.lon` fields for administrative units | Coordinate fields are present, but their point semantics and provenance have not yet been established. They have not been systematically compared with ESA-inferred points. | Treating a supplied coordinate as an ESA calculation input, survey-station location or independently validated city centre |
| **OCHA COD-AB (Egypt)** | UN OCHA, Common Operational Datasets: Administrative Boundaries | Harmonised administrative polygons, P-codes, Arabic and English names | Same objection as above, plus: it is a humanitarian dataset, not an Egyptian survey product. | Treating its gazetteer spellings as ESA's city roster |
| **Geofabrik / OpenStreetMap extract (Egypt)** | Geofabrik, derived from OSM | `place=city/town` nodes and their centroids | OSM centroids are contributor-placed and are *not* survey control points. A match to an OSM centroid would prove nothing about ESA. | Claiming an OSM centroid "is" the missing coordinate, or validating a fit against it |
| **GeoNames (Egypt dump)** | GeoNames | Named places with latitude/longitude, population, feature codes | Same class of data as OSM, different provenance. Useful for name reconciliation only. | Coordinate recovery, or any claim that ESA uses GeoNames |
| **`egydata`** | Community R/Python package of Egyptian reference data | Governorate and city reference tables | Convenience packaging of the above; no independent measurement behind it. | Citing as a source when it is a repackaging of other sources |

**The one honest thing these could do**, recorded so the option is not lost: they
could test whether ESA's *fitted* offsets cluster near a distinctive landmark —
a mosque, a survey benchmark: rather than a city centroid. That test has not
been run. Until it is, section 8's phrasing stands: the offsets **point to** a survey
control-table, inferentially, and nothing more.

### Commercial and commercial-adjacent geocoders

| Source | Publisher / origin | What it contains | Why it is not incorporated | What it must not be used for |
|---|---|---|---|---|
| **Swypex** | Egyptian fintech / address-data company | Address and location resolution for Egyptian districts | Proprietary, licence-restricted, and address resolution is a different problem from prayer-time computation. | Any published claim; redistribute its output |
| **Tech Labs** | Egyptian geospatial / IT vendor | Geospatial products and maps for Egypt | Commercial licence, and the underlying coordinate provenance is unpublished. | Validating the fitted coordinates, or implying a data partnership |

Both are recorded because they were surfaced during the coordinate work and
someone will find them again. Neither is a source we can cite.

---

## Material this registry does not attempt to list

This file is for sources we **know of and rejected**. It is not an inventory of
everything outside the repository.

- **Harvested ESA pages.** Those are a cache, not a source: `data/raw/`,
  gitignored, re-fetchable with `harvest_esa.mjs --from X --to Y`. They are the
  data, and the data is tracked separately as `data/export/`.
- **Derived tables.** `data/` holds our own output. A derived table is not a
  source, however carefully built.
- **Prayer-time calculators we have not tested.** `salatcalendar.com` is in
  `reports/salatcalendar-vs-esa.md` because it *was* tested and partly failed.
  A calculator that has not run against the archive belongs in a future entry
  here, not in that report.
- **Urban legends and unsourced claims about ESA.** They belong in
  `FINDINGS.md` where they can be tested and marked rejected, not in a register
  of material things.

---

## How to add an entry

The rule that keeps this file honest: **an entry is added when a source is
considered and set aside, in that order.**

1. Add the row at the moment you decide not to use it, not later. The reason is
   the part that decays fastest.
2. Fill all five columns. If you cannot say what it **must not** be used for, you
   have not understood why you rejected it.
3. If a source moves from here into `sources/`, delete the row and add the
   collection instead. Two places claiming the same source is how a registry
   starts lying.
4. Never soften a rejection into "not yet used" unless someone has actually
   planned the work. "Deferred" and "abandoned" are different words and this
   file must not blur them.

---

*Written 2026-12-24. Nothing in this file changes any number in `reports/`.
If a row here contradicts a row in `sources/README.md`, the collection's own
`README.md` wins and this file is wrong.*
