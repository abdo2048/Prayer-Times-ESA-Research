# ESA Facebook prayer cards

Two prayer-time cards published by the Authority on its own Facebook page, saved
as screenshots. Neither is derived from `685.pdf`; they are independent
publications. The 2024 card is an in-archive control. The 2026 card was evaluated
before the archive harvest later reached its date.

| File | Published | Why it matters |
|---|---|---|
| `2024-12-31-esa-facebook.jpg` | 2024-12-31 | Inside the archive span. Scores **30/30 identical** — the card is a true positive control, not a test. |
| `2026-12-14-esa-facebook.jpg` | 2026-12-14 | It was first checked before harvest run 6 reached that date: 27/30 model predictions exact and 30/30 within ±1 min. This remains a historical out-of-sample prediction, even though the later archive now includes 2026-12-14. |

## What it cannot support

- **One card is one day.** FINDINGS.md Section 17 uses these to show the model generalises forward
  in time, not to fit anything. They are not in any scoring sample.
- **The dates on the card are not dates of calculation.** The card is a
  page-timestamped artefact; its Hijri companion line prints *today's* Hijri
  rather than the row's, which is the same defect that makes the archive's
  `hijri` column unusable (FINDINGS FINDINGS.md Section 17).
- **Do not crop the source.** `scripts/fb_card_crop.py` writes crops to a temp
  folder for reading; the tracked JPEGs are the original captures.

## Positioning

`scripts/fb_card_check.mjs` reads these against the reconstruction. The crops are
read by eye — the OCR is not trusted for two-line cards.
