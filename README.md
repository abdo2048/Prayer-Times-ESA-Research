# Reconstructing Egypt's official prayer times

[Read this page in Arabic](README.ar.md).

This project investigates how the Egyptian General Authority of Survey (ESA) calculates the prayer times it publishes.

We recovered a method that closely reproduces those published times. It follows the standard Egyptian convention: Fajr at 19.5°, Isha at 17.5°, Shafi'i Asr, a flat horizon, solar noon for Dhuhr, and rounding to the nearest minute. The model evaluates the Sun's declination and the equation of time at each prayer's own instant. For Asr, it uses the noon declination to set the shadow target.

The method was reconstructed from ESA's published times. We did not inspect the Authority's source code or internal calculation system.

## Main results

The historical results use two parameter sets. The fitted tier uses a horizon of −0.845° and a global latitude correction of +0.020°. The physical tier uses the standard −0.833° horizon and zero global latitude correction. Both tiers infer city coordinates from ESA's own output.

| Test set | Exact agreement | Within ±1 minute | Scope |
|---|---:|---:|---|
| Historical, fitted tier | 89.249% (621,974 / 696,894) | 99.821% (695,648 / 696,894) | 116,149 city-day rows, 2022 to 2026 |
| Historical, physical tier | 87.880% (612,430 / 696,894) | 99.801% (695,506 / 696,894) | Same 696,894 values |
| 2027 forward validation, 75-city clean subset | 96.926% (159,201 / 164,250) | 99.998% | 164,250 values |
| 2027 forward validation, all 78 cities | 93.244% | 96.613% | 170,820 values |

The fitted model matches the published minute exactly for 621,974 of the 696,894 historical values. That means about one value in nine differs from the published minute. Only 1,246 values fall outside the one-minute window. On the clean 2027 subset, 99.998% within one minute means roughly one value in 50,000 falls outside that range.

The fitted tier is the canonical v2.1 model. The earlier v1 model, which evaluates the Sun at noon, remains in the repository as a comparison. It scores 80.240% exact and 99.667% within one minute on the same historical sample.

## Other findings

- ESA's 2027 annual table matches the Authority's live calendar on 157,314 of 157,320 values. All 157,320 are within one minute.
- Dar al-Ifta's archived prayer pages matched ESA in all 20 Wayback snapshots tested. It is not an independent calculation source for those dates.
- During eight months in 2023, 18 cities published times belonging to another location. A live re-fetch of the same 1,944 rows found no differences.
- ARENA-012's invariant scan found 31 failing rows and 36 physical-invariant violations across 23 cities in the then-tracked 144,953-row snapshot. It was not rerun on the expanded 146,669-row archive.

## How the model works

The reconstruction uses the Meeus solar ephemeris. It calculates declination and the equation of time at each prayer's own event instant, rather than using one noon value for the whole day.

The Asr calculation uses the noon declination for the shadow target. It solves the hour angle using the Sun's declination at the Asr event. The resulting model is v2.1 and is implemented in `scripts/eras_v2.mjs`.

The repository also contains an independent implementation of the NREL Solar Position Algorithm. It checks the solar calculations against a second ephemeris. It is a verification tool, not the engine used for the reported reconstruction.

## Where this could be wrong

The historical score is based on 696,894 values from 116,149 city-day rows. This is a deliberate scoring sample, not the full archive. It uses Cairo's 1,470-date calendar. The 334 Menouf-only rows outside that date set are not included.

The full archive contains 146,669 city-day rows, 2,191 dates, 82 cities, and 880,014 prayer-time values from 2022-01-01 to 2027-12-31.

The 2027 calendar was not used to fit numerical parameters. It was consulted once during D-030 to choose the Asr convention. The 2027 scores are therefore forward validation, not a blind test. The clean 75-city subset excludes three city blocks whose labels do not match the coordinates of their published times. The next untouched annual calendar is 2028.

The reconstructed coordinates are effective reference points inferred from prayer times. They are not confirmed identities or survey-grade positions of ESA stations. The calculation also does not identify the software ESA uses.

The largest residuals have been classified across all 304 values more than five minutes from the model. A total of 285 values (93.75%) have high-confidence source-data anomaly signatures, 2 (0.66%) are likely anomalies, and 17 (5.59%) remain unresolved. Values between one and five minutes from the model are counted, but they have not each been explained.

The archive preserves what ESA published. It does not assume that every published value is physically correct. The archive starts on 2022-01-01, so the project makes no continuous claim about earlier years.

## Read the research

The [executive summary](https://abdo2048.github.io/Prayer-Times-ESA-Research/reports/executive-summary/) gives the main findings. The [Arabic edition](https://abdo2048.github.io/Prayer-Times-ESA-Research/ar/) is also available.

For more detail:

- [How ESA calculates the prayer times](https://abdo2048.github.io/Prayer-Times-ESA-Research/reports/reverse-engineering/)
- [Archive quality and known defects](https://abdo2048.github.io/Prayer-Times-ESA-Research/reports/qc/)
- [The claims and their evidence status](https://abdo2048.github.io/Prayer-Times-ESA-Research/reports/claims/)
- [Dar al-Ifta comparison](https://abdo2048.github.io/Prayer-Times-ESA-Research/reports/dar-alifta/)
- [Sources registry](https://abdo2048.github.io/Prayer-Times-ESA-Research/reports/sources-registry/)
- [Download the annual workbooks and archive](https://abdo2048.github.io/Prayer-Times-ESA-Research/downloads/)
- [Full evidence record](FINDINGS.md)

## Where files live

- `reports/` contains the reader-facing reports and reference pages.
- `FINDINGS.md` is the full chronological evidence record.
- `RESUME.md` is the current project handoff.
- `data/export/` contains the tracked archive in compressed CSV files.
- `data/esa.sqlite` is the local working database. It is rebuilt from the tracked export and is not committed.
- `scripts/` contains the model, database tools, and research probes. See [the script guide](scripts/README.md).
- `sources/` contains material collected from outside the repository.
- `collab/` contains agent briefs, claim cards, reviews, and decisions.
- `docs/cloud/` explains how to run the project in Colab, Kaggle, or GitHub Actions.
- `archive/` contains superseded drafts that are kept for provenance, not as evidence.

The editorial review queue is in [docs/editorial/README.md](docs/editorial/README.md).

## Reproduce the main result

Run these commands from the repository root. The core model requires Node.js 22.5 or later.

```sh
node scripts/rebuild_db.mjs --force
node scripts/rebuild_db.mjs --verify
node scripts/eras_v2.mjs
```

The first command builds the local SQLite database from the tracked CSV archive. The second checks that the archive reproduces the prayer-time inputs. The third runs the canonical v2.1 model and prints the physical and fitted results.

The core reconstruction needs no API key or service account. Harvesting new dates makes requests to the Authority's website. Some supporting analyses use Python 3.11 or optional Node packages. Their requirements are listed in [scripts/README.md](scripts/README.md).
