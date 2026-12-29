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
| **P1** | `RESUME.md` | Make the opening handoff useful on its own. Put current model status, exact scores, archive scope, open questions, and next actions first. Move long historical detail behind clearly named sections. | Preserve dated decisions and superseded results. Do not turn the handoff into a replacement for `FINDINGS.md`. |
| **P1** | `PLAN.md` | Correct the misleading `active` status. Identify it as the original project plan and point readers to `RESUME.md` for the current state. | Keep the original goals and completed phases as project history. Do not maintain a second live plan. |
| **P1** | `AGENTS.md`, `collab/PROTOCOL.md` | Make roles, write permissions, reading order, and the claim-card process easy to follow. Clarify how the general agent rule relates to the role-specific permissions in the protocol. | Preserve separation of duties, independent review, and the rule that claimants write only in their own folders. |
| **P1** | `collab/STATE.md`, `collab/TASKS.md` | Separate open tasks from completed work. Make the last-updated date and current status easy to find. Reduce repeated explanations in the task board. | Keep each claim, score, correction, and decision traceable to its original card. Do not rewrite claimant findings as if they were written by the judge. |
| **P2** | `scripts/README.md` | Improve the script map and make the core run path obvious. Check command examples, runtime versions, and references to the canonical v2.1 model. Remove section-symbol shorthand from prose. | Preserve every cited script path, tier assignment, and technical distinction. Do not reorganize or rename scripts as part of an editorial pass. |
| **P2** | `docs/cloud/README.md`, `docs/cloud/*.md` | Simplify the setup choices and make each platform's limits clear. Recheck all copy-paste commands against the current scripts. | Correct the statement that the observation digest proves the full SQLite file is byte-for-byte identical. The digest covers the six prayer-time columns and their date and city keys, not all tables or metadata. |
| **P2** | `data/README.md` | Keep the explanation of the tracked CSV export and generated SQLite database short and exact. Make the first-clone and existing-database workflows distinct. | Preserve the digest's stated scope. Do not describe it as a whole-database checksum. |
| **P2** | `sources/README.md`, collection readmes | Make source provenance, capture dates, allowed uses, and limits easy to scan. | Treat source files as originals. Never rename or rewrite a source to match a project conclusion. |
| **P2** | `archive/README.md` | Explain what the archived drafts are, why they remain, and why they are not evidence. | Review factual claims before changing their wording. The archive documents earlier errors and must not quietly become a source for current conclusions. |
| **P3** | `reports/README.md`, `reports/executive-summary.md`, `reports/*.md` | Read the reports as one set. Check the reading order, opening summaries, term use, limitations, and cross-links. Simplify dense passages where that helps a non-specialist. | Preserve the underlying reasoning, exact values, evidence labels, and distinctions between established and unresolved claims. |
| **P3** | `index.md`, `downloads.md`, `glossary.md`, `_data/glossary.yml` | Check that the website navigation, download explanations, master glossary, and inline tooltips use the same terms and point to the right pages. | The glossary data is the single source of truth. Do not maintain separate tooltip definitions by hand. |
| **P3** | `ar/` pages | Review the Arabic site after the English wording is stable. Check Modern Standard Arabic, terminology, right-to-left layout, labels, and cross-page consistency. | Keep summaries clearly labelled as summaries. Do not present an Arabic summary as a full translation of a technical report. |
| **P4** | `assets/fonts/README.md` and small supporting guides | Make minor wording and link improvements where they help readers. | Preserve licence text, attribution, and file provenance. |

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

1. Complete the repository README and keep this review queue beside it.
2. Review `RESUME.md` and `PLAN.md` so the current state has one clear home.
3. Clarify the agent instructions and collaboration workflow.
4. Review script, cloud, data, source, and archive guides. Check commands and claims while editing.
5. Review the reader-facing reports and the website as one English-language set.
6. Update the Arabic pages from the finished English text. Recheck the master glossary, tooltips, navigation, and RTL layout.
7. Run repository verification and check links and page rendering before merging each group of changes.
