# Editorial review plan

This file tracks the documentation review. It does not authorize changes to the scientific model, the archive, or the historical evidence.

The review applies the Human-Output Framework core and the ESA project layer supplied for this project. The project layer was written when the repository was called `testing1`. Its audience, tone, precision, and structure guidance still apply. Use the current repository name and the current bilingual glossary at `_data/glossary.yml`.

## Writing rules for this project

- Write for curious general readers first and developers second.
- Lead with the answer. Explain the method after the reader knows the result.
- Keep sentences plain and direct. Give each sentence one main idea.
- Keep every reported number exact. Do not round a result for style.
- Use a table when readers need to compare several headline results. Put large raw tables and downloads behind links.
- Put the main limitations in one clearly named section. State each limitation once.
- Do not use em dashes or en dashes. Do not use section symbols as a substitute for document names.
- Use one master glossary. The site tooltips and Arabic definitions must stay consistent with `_data/glossary.yml`.
- Finish the English text before translating it. Translate meaning into clear Modern Standard Arabic, then check terms, headings, links, and cross-references across the whole page group.
- Keep the tone serious and warm. Do not add jokes, forced metaphors, or academic language that makes a simple point harder to understand.

## Review queue

| Priority | Files | Editorial work | Guardrails |
|---|---|---|---|
| **P0, completed in this branch** | `README.md`, `README.ar.md` | Rebuild the English repository front page around the recovered method and exact headline scores, then provide a meaning-first Arabic version using the site's terminology. Include evidence limits, reading links, and reproducible commands. | Keep the English and Arabic versions aligned. Preserve the v2.1 results and explain the difference between the scoring sample and the full archive. |
| **P1, completed in this branch** | `RESUME.md` | Refresh the handoff with the current v2.1 scores, separate scoring sample and full archive, correct the website and collaboration status, list the live open questions, and replace obsolete next steps. | Keep the dated evidence trail. Do not make this file a replacement for `FINDINGS.md`. |
| **P1, completed in this branch** | `PLAN.md` | Mark the 2026-12-07 plan as superseded and direct readers to `RESUME.md` for current state. | Preserve the original goals, phases, and success criteria as a historical record. |
| **P1, completed in PR #8** | `AGENTS.md`, `collab/PROTOCOL.md` | Clarify the repository owner's separate maintainer/judge permissions, claimant folder boundaries, claim-card handling, Git workflow, current repository URL, and database setup instructions. | Preserve separation of duties, independent review, and the rule that claimants write only in their own folders. |
| **P1, completed in this branch** | `collab/STATE.md`, `collab/TASKS.md` | Show A2 as the only open task, close A1 against ARENA-001, reconcile the Qwen Hijri summary, and restore ARENA-012's actual 144,953-row scan denominator. | Keep each claim, score, correction, and decision traceable to its original card. Do not rewrite claimant findings as if they were written by the judge. Preserve the original claimant cards and D-020. |
| **P2, completed in this branch** | `scripts/README.md` | Correct the fresh-clone path, describe 2027 as forward validation, align script/runtime counts, and distinguish core Node requirements from task-specific Python/npm dependencies. | Preserve every cited script path, tier assignment, and technical distinction. Do not reorganize or rename scripts as part of an editorial pass. |
| **P2, completed in this branch** | `docs/cloud/README.md`, `docs/cloud/*.md`, `docs/cloud/notebooks/*.ipynb`, `docs/cloud/bootstrap.sh` | Remove obsolete branch instructions, make provider-hosted or Kaggle compute optional future choices, keep Colab supplementary, and align every setup command with the current repository. | The observations digest covers date, city key, and six prayer-time columns, not the full SQLite file or metadata. Notebooks and guides must agree. |
| **P2, completed in this branch** | `data/README.md` | Separate fresh-clone database creation from verification and post-harvest export synchronization. | Preserve the digest's stated scope. Do not describe it as a whole-database checksum. |
| **P2, completed in this branch** | `sources/README.md`, collection readmes | Correct the 2027 validation label and clarify the later archive coverage of the 2026 Facebook card. Standardize source limits and section references. | Treat source files as originals. Never rename or rewrite a source to match a project conclusion. |
| **P2, completed in this branch** | `archive/README.md` | Clarify that the archived AI drafts are historical project artefacts, not evidence about ESA, and use direct references to the canonical record. | Review factual claims before changing their wording. The archive documents earlier errors and must not quietly become a source for current conclusions. |
| **P3, completed in this branch** | `reports/README.md`, `reports/executive-summary.md`, `reports/claims.md`, `reports/qc.md`, `reports/reverse-engineering.md` | Reconcile the scan denominator and digest scope, review the report guide and section order, and correct reading-path wording without rewriting the technical derivations. | Preserve the reasoning, exact values, evidence labels, and distinctions between established and unresolved claims. The chronological research record remains outside style-only editing. |
| **P3, completed in this branch** | `index.md`, `downloads.md`, `glossary.md`, `_data/glossary.yml`, `_includes/glossary-term.html`, `_includes/nav_footer_custom.html` | Align the homepage, downloads page, master glossary, and inline tooltips; define the scoring sample, fitted and physical tiers, forward validation, and observations digest from one source; update the footer repository link. | The glossary YAML remains the single source of truth. Do not maintain separate tooltip definitions by hand. |
| **P3, source-level review completed in this branch** | `ar/index.md`, `ar/findings.md`, `ar/downloads.md`, `ar/glossary.md`, `ar/reports/*.md`, `_layouts/localized.html`, `_sass/custom/custom.scss` | Align Arabic sample and digest terminology with the master glossary; distinguish the Arabic evidence summary from the full English chronology; fix links from summaries to the full English reports; review page language, RTL metadata, navigation and layout rules. | Keep summaries clearly labelled as summaries, not full translations. The CI site build checks rendering at build time, but it does not replace visual browser review at desktop and mobile widths. |
| **P4, reviewed; no edit needed** | `assets/fonts/README.md` and small supporting guides | Checked the font-family sources, upstream project links, SIL Open Font License references, and redistribution note. The current guide is already clear and accurately identifies the unmodified font subsets. | Preserve licence text, attribution, and file provenance. |

## Records that must not receive a style-only rewrite

Some files are evidence, not ordinary documentation. Their original wording and chronology matter.

- `FINDINGS.md` is the chronological research record. Change it only to correct or extend the evidence, with a dated entry that explains what changed.
- `collab/judge/DECISIONS.md` records decisions. Add decisions or corrections without rewriting the old reasoning.
- `collab/arena/findings/` and `collab/qwen/findings/` contain independent claim cards. Preserve their original claims and wording.
- `data/export/`, generated data files, workbooks, and database schemas are research outputs. They are outside this editorial pass.
- `sources/` contains source material. Keep originals unchanged.
- Scripts, model parameters, CI checks, and expected numerical outputs are not editorial targets.

A factual correction to one of these records is a research change, not a style edit. It needs the project's normal evidence and review process.

## Order of work

1. The bilingual repository README is complete; keep the editorial roadmap current.
2. The agent-role and collaboration protocol pass is complete in PR #8.
3. The collaboration state and task board are reconciled in this branch; A2 remains open.
4. The script, cloud, data, source, archive, and notebook guides are corrected in this branch.
5. The English report guide and Arabic guide now distinguish the full English evidence chronology from its Arabic summary. Broken relative links from Arabic summaries to full English reports have been corrected.
6. The English and Arabic glossary pages, inline tooltips, homepage tables, and downloads explanations use the shared glossary data for the scoring sample, comparison tiers, forward validation, and observations digest.
7. The Arabic pages have passed a source-level language and RTL review. A separate visual check in real desktop and mobile browsers remains necessary; the site-build CI alone cannot certify visual layout.
8. Run repository verification, check notebook JSON and links, and inspect page rendering before merging this batch.
