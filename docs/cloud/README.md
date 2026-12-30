# Optional execution environments

The repository can be read, reviewed, and edited without a cloud notebook.
Its core model uses Node.js and the committed data export; the public research
site and automated verification are maintained through GitHub.

This guide keeps three optional execution paths documented for future work.
They are not prerequisites and no current task requires a Colab or Kaggle
session.

## Choosing where to run a future task

| Environment | When it may fit | Limit to remember |
|---|---|---|
| **Agent or API provider's hosted execution environment** | A compute-heavy task is being performed by an AI agent whose service offers a compatible execution environment. Keeping the agent and its files together can avoid repeatedly transferring large inputs and outputs. | Capabilities, persistence, runtime versions, and file access depend on that service. Record them rather than assuming a session is reproducible. |
| **Kaggle Notebooks** | A long-running, interactive notebook task where the operator needs a persistent notebook output and control over the runtime. | Internet must be enabled to clone the public repository. The base image can change, so verify Node and pin the repository commit. |
| **Google Colab** | A short interactive check, demonstration, or shareable notebook. | Sessions can be reset and the VM is temporary. It is not the default for long-running work. |
| **GitHub Actions** | Repository verification and the scheduled/manual archive harvest already defined in the repository. | It is non-interactive. The existing workflow is the supported automated verification path, not a general-purpose agent workspace. |

For a future compute-heavy task, choose the execution host based on the tool
performing the work. Use the provider-hosted environment when the agent service
supports the required files and runtime; use Kaggle when a human-operated
notebook is more practical. Colab remains a supplementary short-session option.
No GPU is required for the repository's current Node-based model.

## Reproducibility checklist

Before any future run:

1. Use the current public repository:
   `https://github.com/abdo2048/Prayer-Times-ESA-Research`.
2. Record the exact commit SHA, not just the branch name.
3. Confirm Node is at least 22.5. The model uses the built-in
   `node:sqlite` module.
4. On a fresh clone, create the working database with
   `node scripts/rebuild_db.mjs --force`, then verify with
   `node scripts/rebuild_db.mjs --verify`.
5. Save the command, full standard output, runtime versions, and any generated
   result files with the commit SHA.
6. Do not commit `data/esa.sqlite` or the re-fetchable `data/raw/` cache.
   The tracked exports under `data/export/` are the source for a fresh build.

The observations digest checks date, city key, and the six prayer-time columns.
It is not a byte-for-byte checksum of the entire SQLite database or its
harvesting metadata. See [`data/README.md`](../../data/README.md).

## Common setup

The current Linux bootstrap helper is
[`bootstrap.sh`](bootstrap.sh). It installs Node 22 when the available
version is too old, clones the current `main` branch by default, creates the
working database if needed, and verifies the export.

```sh
bash docs/cloud/bootstrap.sh
```

To choose a different branch deliberately, set `BRANCH`; for reproducible
work, record the resolved commit SHA printed by the script.

## Platform guides

- [Google Colab](colab.md): optional short-session walkthrough.
- [Kaggle](kaggle.md): optional notebook walkthrough for longer interactive
  jobs.
- [GitHub Actions](github-actions.md): the repository's verification and
  harvest workflow.

The notebooks under `notebooks/` mirror the setup in the Colab and Kaggle
guides. They do not run automatically, and the model command is an explicit
optional cell.

## Node version

The built-in `node:sqlite` module requires Node **22.5.0 or newer**. The
repository workflow currently uses Node 22 and checks this minimum before
running the verification steps. The model itself needs no external npm
packages.

The optional comparison scripts in Tier 4 use `adhan` and
`mihrab-methods`. Install those dependencies only when running those
comparisons:

```sh
cd scripts
npm install
```

Python is also task-specific. The workbook generator and guard use
`openpyxl==3.1.5`; some one-off forensic utilities require additional
packages such as NumPy or Pillow. They are not needed for the Node model.

## What the repository does not require

- No GPU.
- No cloud notebook for reading the results or browsing the website.
- No database upload to Kaggle, Colab, or an agent service. Rebuild the local
  working database from the tracked export in the chosen runtime.
- No change to the model, its parameters, the source archive, or expected
  CI numbers merely to move execution to another host.
