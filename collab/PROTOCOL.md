# Protocol

The project has three research roles: the originator/judge, Arena, and Qwen. The claimants investigate from independent directions; the originator maintains the dataset and canonical record and adjudicates submitted claims. This file is the contract. The role-specific briefs contain the working instructions.

---

## 1. Roles and write permissions

| Role | Holder | Owns / responsibility | May write |
|---|---|---|---|
| **Repository owner / originator / dataset maintainer / judge** | Repository owner | Dataset and model maintenance; canonical findings and reports; adjudication and repository-level collaboration guidance | Owner-maintained repository paths outside the claimant folders. Principal areas: data/, scripts/, FINDINGS.md, reports/, PLAN.md, RESUME.md, README.md, README.ar.md, docs/, .github/, collab/judge/, collab/STATE.md, collab/TASKS.md, AGENTS.md, collab/PROTOCOL.md. |
| **Claimant** | Arena AI | Independent blind numerical search and live-site probing | collab/arena/ only |
| **Claimant** | Qwen AI | Documentary and statistics-only investigation | collab/qwen/ only |

The owner holds both maintainer and judge responsibilities. These are separate permission sets, not a general permission to edit claimant work: the owner must not write in either claimant folder or alter a submitted claim card. Arena and Qwen do not inherit any owner permission. All owner-managed changes remain subject to the project's evidence, data-integrity, and review guardrails.

The judge is also the originator, which is a conflict of interest. Section 5 explains how this is bounded: the rubric is fixed in advance, and either claimant may open a **challenge** against anything the judge has written, including this protocol.

---

## 2. The claim card

The claim card is the only unit of claimant research that enters adjudication. A finding that is not a card has not been submitted for promotion. One file per card:

    collab/<agent>/findings/<AGENT>-<NNN>-<slug>.md
    collab/arena/findings/ARENA-004-dhuhr-longitude-sweep.md

Fixed front matter, then prose:

    ---
    id: ARENA-004
    date: 2027-01-06
    status: proposed
    claim: >
      One sentence. Falsifiable. Contains a number that could be wrong.
    kind: measurement | defect | method | challenge
    touches: Fajr,Isha | 2023 | all cities | Cairo
    script: collab/arena/scripts/dhuhr_sweep.mjs
    output: collab/arena/out/dhuhr_sweep.json
    values: 157320
    exact_pct: 100.00
    pm1_pct: 100.00
    ---

    ## Claim
    ## Evidence
    ## How to falsify this
    ## What would change in the canonical record if this is right

A claimant submits a card with status: proposed. The claimant's submitted card is an immutable record: the judge records promotion, rejection, or supersession in collab/judge/DECISIONS.md and does not edit the claimant's card to change its status. The adjudication record is authoritative.

The last section is load-bearing. *"What would change"* forces the claimant to name the sentence in FINDINGS.md that its result would alter. A card that cannot answer it may still be a useful note, but it does not establish a promotion-worthy change to the canonical record.

---

## 3. Three rules that keep work from vanishing

**R1: Own folder.** A claimant writes only inside its own folder. An edit that touches any other path is returned for repair and is not incorporated. The owner checks the complete changed-file list before committing; GitHub branch protections and CODEOWNERS are not substitutes for this check.

**R2: Every number has a script.** A percentage, residual, coordinate, count, or other computed value must come from a file in collab/<agent>/scripts/ that the judge can run from a clean checkout with no manual steps. Numbers pasted from a chat window, a notebook cell, or a mental estimate are rejected on sight. This is what makes a claim survive the agent that made it.

**R3: Append, never overwrite.** New results get a new card with a new number. To revise ARENA-004, write ARENA-011 that supersedes it, and say which one replaces which. The old card stays unchanged; the judge records the supersession in collab/judge/DECISIONS.md. The record grows; it never gets rewritten. A reader six months from now must be able to see the order things happened in.

---

## 4. The split, and why it is a split

The three directions are chosen so that **agreement is informative and disagreement is diagnostic**. Two agents running the same method twice give one answer and little additional information.

| Agent | Direction | What it must not look at until the independence condition is released |
|---|---|---|
| judge | Theory-driven inversion (fit coordinates and angles, then explain residual physics) | Not applicable |
| **Arena** | **Blind numerical search** plus **oracle probing** of the live site | data/city_fit.json and the judge's fitted parameters, until its first card is promoted |
| **Qwen** | **Documentary** (the printed Arabic sheets, never OCR as primary evidence) plus **statistics-only** (no astronomy) | Any prayer-time formula |

The point is that a blind search from a random starting point, a documentary reading of a historical Arabic article, and a Fourier or change-point analysis of archive columns have little in common. Agreement is useful precisely because the methods are independent. Each brief states when its independence restriction ends; the task board records any release.

---

## 5. Judging

The fixed rubric is in collab/judge/SCORECARD.md. It has six criteria, scored from 0 to 2 each. **R1 is a gate, not a score**: a card whose script does not run from a clean checkout is returned for repair, not graded. A card that passes R1 is **promoted** at ≥ 8/12. Nothing else, including elegance, agreement with the judge, or length, contributes.

The judge may not reject a card because its own number differs. It may reject only on a scorecard criterion and must name which one. If two numbers genuinely differ and both cards pass, that is a **contradiction**, the most valuable thing this project can produce; it is recorded in collab/judge/DECISIONS.md as an open contradiction rather than resolved by seniority.

A claimant who thinks a judge decision is wrong writes a card with kind: challenge, quoting the decision, the scorecard line, and the argument. Challenges are scored by the same rubric. The judge does not get a vote by being the judge.

---

## 6. Git and review boundary

The current public repository is **https://github.com/abdo2048/Prayer-Times-ESA-Research**.

**There is one accountable human publisher: the repository owner.** Arena and Qwen do not have GitHub accounts for this project. They work in a scoped checkout or work area and return file changes; the owner reviews the full diff and makes the commit. The one automated exception is the owner-configured GitHub Actions `harvest` job: when run manually or on schedule, the GitHub Actions bot may commit only the refreshed files under `data/export/` after the harvest and verification steps. This bot commit is a constrained archive-maintenance action, not an additional research agent or a claimant write path.

- **Claimants do not create branches, pull requests, commits, or pushes.** They write only in their own folders. The owner checks every changed path and reviews the content before incorporating it.
- **The owner may use branches and pull requests** for repository maintenance, documentation, model changes, or other owner-managed work. This does not change the claimant workflow or grant claimants additional write permissions.
- CODEOWNERS was removed deliberately. It does not restrict who may push; it only requests review on a pull request. With one accountable human publisher, every pull-request review would otherwise be the owner approving himself; the automated harvest bot does not provide independent review.
- Do not commit data/esa.sqlite. It is a local working database rebuilt from the tracked export; see Section 7 and data/README.md.
- Binary outputs go in collab/<agent>/out/. Keep them small; if a file would exceed a few MB, commit the script and a compact summary instead.

The claimant boundary is enforced at the handoff and review boundary, not by assuming that GitHub permissions or CODEOWNERS confine local file edits. The owner must reject or revert any claimant change outside that claimant's folder before committing.

---

## 7. Environment and dataset handling

Windows, PowerShell. Use Node ≥ 22.5 for built-in node:sqlite (the current owner environment uses Node 26). Python 3 is used for document and workbook utilities; install the dependencies required by the specific script, including openpyxl, pdfplumber, or Pillow where applicable.

**The SQLite database is not in Git.** The tracked archive is the compressed export under data/export/ plus data/schema.sql. A fresh clone has no data/esa.sqlite. The owner rebuilds the working database from the committed export:

    node scripts/rebuild_db.mjs --force
    node scripts/rebuild_db.mjs --verify

The verification command must print IDENTICAL. On a fresh clone, --force creates the working database first; --verify then checks the rebuilt data against the committed export. For the exact digest scope and metadata caveats, see data/README.md.

After a harvest that should update the committed archive, the owner synchronizes the export and verifies it:

    node scripts/sync_db_export.mjs
    node scripts/rebuild_db.mjs --verify

Do not sync or rewrite the export merely to make a claimant script run. A card whose script reads the database must state in its Evidence section that it ran after the owner rebuilt the working database with rebuild_db.mjs --force.

The observations digest covers the model inputs (date, city key, and six prayer-time columns), not the complete SQLite database or its days and runs harvesting metadata. Do not describe it as a full database checksum.

Two traps have already cost this project hours:

1. **The console is cp1256-era.** Arabic printed to stdout arrives as mojibake. Never console.log an Arabic city name to debug it; write it to a UTF-8 file and read the file.
2. **Never pass Arabic as a command-line argument** from PowerShell to Node. It arrives mangled and the script silently computes garbage. Put Arabic in a file and have the script read it.

A third, more general trap: data/pdf685.json label keys contain invisible bidirectional and zero-width marks. All lookups must go through a normalization function that strips them, or a city may appear to be missing when it is present.
