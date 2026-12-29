# The working database and the tracked archive

`data/esa.sqlite` is the local working database. It contains **146,669
city-day rows**, **2,191 dates**, **82 cities**, and **6 harvest runs**. It is
not tracked in Git because it is a generated binary and can be rebuilt from the
committed export.

## What Git tracks

| File | Size | What it contains |
|---|---:|---|
| `data/export/observations.csv.gz` | 2.9 MB | All 146,669 observation rows, 15 columns, UTF-8 CSV compressed with gzip. |
| `data/export/days.csv.gz` | 22 KB | The fetch ledger: one row per calendar date fetched (2,191). |
| `data/export/runs.csv.gz` | <1 KB | Harvest-run metadata and statistics (6 runs). |
| `data/export/observations.sha256` | <1 KB | Digest of the model inputs: date, city key, and six prayer-time columns for every observation row. |
| `data/schema.sql` | <1 KB | SQLite table definitions and indexes. |

The export is a lossless representation of the tracked observations, date
ledger, and run ledger. The digest is deliberately narrower: it covers
`date`, `city_key`, and the six prayer-time columns. It does **not** checksum
the entire SQLite file, every table, or all harvesting metadata.

## Fresh clone: create the working database

A fresh clone does not contain `data/esa.sqlite`. Create it first, then verify
the rebuilt observations against the committed digest:

```sh
node scripts/rebuild_db.mjs --force
node scripts/rebuild_db.mjs --verify
```

The verification command should finish with `IDENTICAL`. On a fresh clone it
compares the rebuilt observation digest with
`data/export/observations.sha256`. The `--verify` command builds a temporary
database; it does not create or replace `data/esa.sqlite`.

## Existing working database: verify it

When `data/esa.sqlite` already exists, run:

```sh
node scripts/rebuild_db.mjs --verify
```

The command builds a temporary database from the committed export and compares
its observation digest with the existing working database. A mismatch means
the local database and tracked export do not contain the same observation
inputs.

## After a harvest: update the tracked export

After fetching new dates into the working database, synchronize the tracked
CSV exports and then verify them:

```sh
node scripts/sync_db_export.mjs
node scripts/rebuild_db.mjs --verify
```

Do not run `sync_db_export.mjs` on a fresh clone simply to make a check pass.
It writes the tracked exports from the local database; it is intended for a
harvest or another deliberate change to the archive. The digest can be
refreshed separately with `node scripts/rebuild_db.mjs --write-digest`, but
that should only be done as part of an intentional archive update.

## If you need the raw HTML

`data/raw/` is a re-fetchable cache, not the canonical archive. It is not
tracked. The current harvest contains 2,191 dates. To fetch a specific period:

```sh
node scripts/harvest_esa.mjs --from=2024-01 --to=2024-12
```

Harvesting is resume-safe. An interrupted run resumes from the first date
missing from the fetch ledger.

## One caution

The export is a derived artefact. If you harvest new rows and commit without
running `sync_db_export.mjs`, Git will still contain the older archive. The
verification command is designed to report that mismatch rather than silently
accepting it.
