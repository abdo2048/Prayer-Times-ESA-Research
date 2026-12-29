# AGENTS.md: read this first

This repository reverse-engineers how the **Egyptian General Authority of Survey** (ESA, الهيئة المصرية العامة للمساحة) computes the prayer times it publishes, and tests the reconstruction against the Authority's own output.

## Find your role

| Role | Your workspace | Read next |
|---|---|---|
| **Arena AI** | collab/arena/ | collab/arena/BRIEF.md |
| **Qwen AI** | collab/qwen/ | collab/qwen/BRIEF.md |
| **Repository owner / originator / judge** | Repository root and owner-maintained paths outside the claimant folders | RESUME.md, then the protocol and current collaboration records |

The repository owner performs the dataset-maintainer and judge roles. Arena and Qwen are claimant agents; they do not inherit the owner's write permissions.

## Reading order

For a claimant agent:

1. **collab/PROTOCOL.md:** the collaboration rules.
2. **collab/TASKS.md:** check the live board before taking or proposing work.
3. **Your own brief:** collab/arena/BRIEF.md or collab/qwen/BRIEF.md.

Open RESUME.md, FINDINGS.md, reports, source files, or datasets only when your brief or assigned task calls for them. Respect any independence restriction in your brief until the task board or judge explicitly releases it.

For the repository owner, use RESUME.md for current project status, collab/STATE.md for adjudicated collaboration state, and collab/TASKS.md for assignments. Use FINDINGS.md and the reports when a decision or public statement needs its evidence checked.

## Write permissions

- **Arena AI:** write only inside collab/arena/. All other paths, including Qwen's folder and the canonical research record, are read-only.
- **Qwen AI:** write only inside collab/qwen/. All other paths, including Arena's folder and the canonical research record, are read-only.
- **Repository owner / judge:** may maintain owner-managed repository paths, but must not write in either claimant folder or alter a claimant's submitted card. See Section 1 of collab/PROTOCOL.md for the principal owner-managed areas.

Do not interpret the judge's role-specific permissions as permission for a claimant to edit outside its own folder. Do not interpret the claimant rule as preventing the owner from maintaining the canonical record and other repository documentation.

## The claimant rule

**A claimant writes only inside its own folder.** A result that should enter the shared research record is submitted as a claim card in that folder. The judge evaluates it and records the adjudication; the claimant does not edit FINDINGS.md, another agent's files, or the judge's records.

This boundary protects the independence of the three research directions and prevents agents from overwriting each other's work. The detailed rules for evidence, review, and Git are in collab/PROTOCOL.md.
