# Google Colab (optional)

Colab is documented as an optional short-session environment. It is not
required to read the research, and no current project task requires a Colab
session. For a future compute-heavy task, first consider the execution
environment provided by the AI agent or API service doing the work. Use Kaggle
when a human-operated notebook with a longer interactive session is more
practical.

This guide is for a deliberate, reproducible Colab run. The commands below
clone the current repository, record its commit, and verify the tracked
archive before any optional model command.

## 1. Install Node 22.5 or newer

Colab images can change. Check the actual runtime instead of assuming a
particular Node version.

```python
%%bash
set -euo pipefail
if ! node -e 'const [a,b]=process.versions.node.split(".").map(Number);process.exit(a>22||(a===22&&b>=5)?0:1)' 2>/dev/null; then
  base="https://nodejs.org/dist/latest-v22.x"
  tarball=$(curl -fsSL "$base/SHASUMS256.txt" | grep -o 'node-v[0-9.]*-linux-x64\.tar\.gz' | head -n1)
  test -n "$tarball"
  curl -fsSL "$base/$tarball" -o /tmp/node.tar.gz
  sudo mkdir -p /usr/local/lib/node22
  sudo tar -xzf /tmp/node.tar.gz -C /usr/local/lib/node22 --strip-components=1
  sudo ln -sf /usr/local/lib/node22/bin/node /usr/local/bin/node
  sudo ln -sf /usr/local/lib/node22/bin/npm /usr/local/bin/npm
fi
node -v
```

The version must be at least 22.5.0 because the model and data scripts use
Node's built-in `node:sqlite` module.

## 2. Clone the current repository

Use `main`. The old `judge/feedback-adjudication` branch and the old
`testing1` repository path are obsolete.

```python
%%bash
set -euo pipefail
if [ -d /content/esa/.git ]; then
  git -C /content/esa fetch --quiet origin
  git -C /content/esa checkout --quiet main
  git -C /content/esa pull --quiet --ff-only origin main
else
  git clone --quiet --branch main \
    https://github.com/abdo2048/Prayer-Times-ESA-Research.git /content/esa
fi
cd /content/esa
echo "HEAD:   $(git rev-parse HEAD)"
echo "branch: $(git branch --show-current)"
```

Save the full HEAD SHA alongside any future output. A result without its
repository commit is not reproducible.

## 3. Build and verify the working database

A fresh clone has no `data/esa.sqlite`. Create it before running the model.

```python
%%bash
set -euo pipefail
cd /content/esa
if [ -f data/esa.sqlite ]; then
  echo "Working database exists; verifying it against the tracked export."
else
  node scripts/rebuild_db.mjs --force
fi
node scripts/rebuild_db.mjs --verify | tee /tmp/esa-db-verify.txt
grep -qx 'IDENTICAL' /tmp/esa-db-verify.txt
```

`--verify` creates a temporary rebuild. It does not create the persistent
working database. On a fresh clone, run `--force` first. The digest checks
date, city key, and the six prayer-time columns. It is not a byte-for-byte
checksum of the entire SQLite file or its harvesting metadata. See
[`data/README.md`](../../data/README.md).

If verification reports `MISMATCH`, stop and investigate. Do not run
`sync_db_export.mjs` as an automatic workaround. That command writes the
tracked export from the local working database and is intended only after a
deliberate harvest or archive update.

## 4. Optional model reproduction

Only run this cell when a specific task calls for reproducing the current
model output.

```python
%%bash
set -euo pipefail
cd /content/esa
node scripts/eras_v2.mjs
```

The 2027 results are **forward validation**, not a fully blind test. Numerical
parameters were fitted without 2027 values, but D-030 consulted the 2027
calendar once to select the Asr convention. The next untouched calendar year
is 2028. Do not describe 2027 as an untouched hold-out.

The v1 baseline can be reproduced separately:

```python
%%bash
cd /content/esa
node scripts/eras.mjs
```

Do not launch parameter sweeps or change model inputs unless a separate task
has explicitly asked for that work.

## 5. Session and file handling

Colab sessions are temporary. Save the result text, runtime versions, command,
and full repository HEAD SHA to the notebook output. The SQLite working
database can be rebuilt from `data/export/`; do not include it in a result
bundle or commit it to Git.

If you use Google Drive for persistence, keep the clone there only as a
backup. Prefer running SQLite on the VM's local disk, not through a mounted
Drive filesystem. Never run two notebook sessions that write to the same
database.

## Troubleshooting

- **`ERR_UNKNOWN_BUILTIN_MODULE: node:sqlite`**: Node is below 22.5. Re-run
  Step 1 and check `node -v`.
- **`IDENTICAL` is not printed**: stop. Preserve the output and commit SHA;
  do not continue to model reproduction.
- **`Cannot find module 'adhan'`**: an optional Tier 4 comparison was run
  without installing the packages in `scripts/package.json`. The core model
  does not require them.
- **Numbers differ from the documented results**: record the full HEAD SHA and
  runtime version first. Do not change expected numbers to match a run.
