# Kaggle Notebooks (optional)

Kaggle is an optional environment for future long-running, human-operated
notebook tasks. It is not part of the required research workflow, and no
calculation is being requested by this guide. For a future AI-agent task,
consider using the execution environment provided by that agent or API
service first. Use Kaggle when an interactive notebook and saved notebook
outputs are more useful.

The instructions below use the current `main` branch. They do not use the
obsolete `judge/feedback-adjudication` branch or the former `testing1`
repository path.

## 1. Create a notebook

1. Open [Kaggle Code](https://www.kaggle.com/code) and create a notebook.
2. In Session options, turn **Internet** on so Git can clone the public repo.
3. Set **Accelerator** to **None**. The current model is CPU-based.
4. Use the default notebook output persistence setting that suits the task.

## 2. Check Node 22.5 or newer

Kaggle images change. Test the runtime before using `node:sqlite`.

```python
%%bash
set -euo pipefail
if node -e 'const [a,b]=process.versions.node.split(".").map(Number);process.exit(a>22||(a===22&&b>=5)?0:1)' 2>/dev/null; then
  echo "Node $(node -v) is new enough."
else
  base="https://nodejs.org/dist/latest-v22.x"
  tarball=$(curl -fsSL "$base/SHASUMS256.txt" | grep -o 'node-v[0-9.]*-linux-x64\.tar\.gz' | head -n1)
  test -n "$tarball"
  curl -fsSL "$base/$tarball" -o /tmp/node.tar.gz
  mkdir -p "$HOME/.local/node"
  tar -xzf /tmp/node.tar.gz -C "$HOME/.local/node" --strip-components=1
  grep -q '.local/node/bin' "$HOME/.bashrc" 2>/dev/null || \
    printf '\nexport PATH="$HOME/.local/node/bin:$PATH"\n' >> "$HOME/.bashrc"
  export PATH="$HOME/.local/node/bin:$PATH"
fi
node -v
```

Node must be at least 22.5.0.

## 3. Clone the current repository and record the commit

```python
%%bash
set -euo pipefail
cd /kaggle/working
if [ -d esa/.git ]; then
  git -C esa fetch --quiet origin
  git -C esa checkout --quiet main
  git -C esa pull --quiet --ff-only origin main
else
  git clone --quiet --branch main \
    https://github.com/abdo2048/Prayer-Times-ESA-Research.git esa
fi
cd esa
echo "HEAD:   $(git rev-parse HEAD)"
echo "branch: $(git branch --show-current)"
```

Copy the full HEAD SHA into the notebook title or task record. Always attach
generated results to the exact commit that produced them.

## 4. Build and verify the database

A fresh clone has no persistent `data/esa.sqlite`. Build it first, then run
the verification check:

```python
%%bash
set -euo pipefail
cd /kaggle/working/esa
if [ -f data/esa.sqlite ]; then
  echo "Working database exists; verifying it."
else
  node scripts/rebuild_db.mjs --force
fi
node scripts/rebuild_db.mjs --verify | tee /kaggle/working/esa-db-verify.txt
grep -qx 'IDENTICAL' /kaggle/working/esa-db-verify.txt
```

The `--verify` option creates a temporary database and compares the
observations digest. It does not create `data/esa.sqlite`. The digest covers
date, city key, and six prayer-time columns, not the complete SQLite file or
the `days` and `runs` metadata tables. See
[`data/README.md`](../../data/README.md).

If this check fails, stop and preserve the log and HEAD SHA. Do not run
`sync_db_export.mjs` unless the task deliberately harvested new source data
and the owner intends to update the tracked archive.

## 5. Optional model reproduction

When a future task explicitly calls for reproducing the canonical model:

```python
%%bash
set -euo pipefail
cd /kaggle/working/esa
node scripts/eras_v2.mjs | tee /kaggle/working/eras-v2.txt
node scripts/eras.mjs | tee /kaggle/working/eras-v1.txt
git rev-parse HEAD > /kaggle/working/HEAD.txt
```

The 2027 result is **forward validation**. The numerical parameters were not
fitted on 2027 values, but D-030 consulted that calendar once to select the
Asr convention. The next untouched calendar year is 2028.

This guide intentionally does not include an automatic parameter sweep. A
sweep is a separate research task and must specify its question, fixed input
commit, expected output, and stop conditions before it is run.

## 6. Save the useful outputs

Keep the text output, verification log, and HEAD SHA. The generated SQLite
file is reproducible from the tracked export and is usually unnecessary in a
notebook output bundle:

```python
%%bash
set -euo pipefail
cd /kaggle/working
rm -f esa/data/esa.sqlite esa/data/esa.sqlite-wal esa/data/esa.sqlite-shm
for f in eras-v2.txt eras-v1.txt HEAD.txt esa-db-verify.txt; do
  if [ -f "$f" ]; then ls -lh "$f"; fi
done
```

Only remove the working database after all commands that need it have
finished. Never commit it to the repository.

## Troubleshooting

- **`Could not resolve host: github.com`**: enable Internet in Session
  options, then restart the session.
- **`node: command not found` in a later cell**: run Step 2 again. The Node
  path is appended to `.bashrc`; the current cell also exports it.
- **`ERR_UNKNOWN_BUILTIN_MODULE: node:sqlite`**: the active Node binary is
  below 22.5. Check `which -a node` and `node -v`.
- **`IDENTICAL` is not printed**: stop. Keep the log and HEAD SHA; do not
  continue to model reproduction.
- **A recorded score differs**: do not alter the expectation. Check the exact
  commit and runtime, then investigate under a separate research task.
