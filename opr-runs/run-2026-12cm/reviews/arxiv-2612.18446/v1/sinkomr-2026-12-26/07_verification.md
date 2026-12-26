# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

Valid: C-001, C-003, C-004, C-005, C-006 (5 sources). Records for all six entries match (verify_citations.py). C-001 was re-fetched as passages through a page-fetch tool, so its access stays at abstract. C-005 was opened; C-003, C-004 and C-006 were checked against the recorded quotations. C-002 remains unverified, as recorded in Phase 4 (no Critical or Major finding rests on it). Two literature sentences said more than their source (C-04 block and Methods Topic 4, both attributing a requirement to a source) and were reworded.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07, C-07, I-1 | marker (e) and B3 at −40 mT, m_z ≈ −0.94 | same | read again from Figs. 2a, 4a at 600 dpi | yes |
| C-07, C-05 | −30 mT, m_z ≈ −0.37 | same | Fig. 4a | yes |
| B-05 | plateau 0.060 | ≈ 0.06 | pixel position against the axis | yes |
| C-08 | 1.5 mT | 1.5 | 71.5 − 70 | yes |
| B-02 | 46 mT; 0.30 T | 45.8 mT; 0.302 T | 2 × 1.1e4 / 4.8e5; 4π×1e-7 × 4.8e5 / 2 | yes |
| B-01 | l_ex = 9.1 nm | 9.1 nm | sqrt(2 × 1.2e-11 / (4π×1e-7 × (4.8e5)²)) | yes |
| C-10 | 5–8 nm | 5.4–8.1 nm | 2–3 × 2.7 | yes |
| C-11 | 0.94 B, 0.34 B | same | sin 70°, cos 70° | yes |
| C-02 | printed signs reversed | reversed | ∂φ/∂y = −(e/ħ)∫∂_y A_z = −(e/ħ)∫B_x; ∂φ/∂x = +(e/ħ)∫B_y | yes |
| Methods, Topic 3 | ≈ 650 and ≈ 830 nm | ≈ 650, ≈ 830 nm | length in pixels against each scale bar | yes |
| B-03 | black loop has no step wider than "a few mT" | up to about 10 mT | shelf near m_z = 0.65 in Fig. 2a | no, corrected |

## 3. Quotations

All 36 claim texts were matched mechanically: 30 exact, 4 as words only (A-03, A-04, B-01, D-05), 2 not found (C-02, C-11). C-02 (equations) and C-11 (subscripts split by extraction) were compared by eye with pp. 14 and 5 and agree. Two quoted phrases in the synthesis heading of I-5 were not verbatim and were corrected.

## 4. Consistency

No differences between blocks and claims.json before the changes below. claims.json was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | Same synthesis batch isolates the geometry (p. 8) | yes | none | — |
| B-09 | Coupling was shown for the idealized model [30]; stray fields act across the gap (p. 5) | yes | none | — |
| B-10 | The reconstructed particle has an open gap (Figs. 1d, 2b) | no | answered in the block; severity kept | — |
| C-04 | Arrows and caption state the halves' directions; reversal is "localized" (p. 8) | yes | none | — |
| C-05 | The difference image is meant only to show change (p. 8) | yes | none | — |
| C-07 | "State 3" labels the third field; the particle differs from the twin | partly | answered with evidence | — |
| C-08 | Only the order is claimed, and localized reversal is admitted (p. 8) | yes | none | — |
| D-01 | The claim is hedged ("may"); both loops show the sequence (Fig. 2a) and the twin shows localized reversal (Figs. 2c–i) | no | verdict lowered from Unsupported to Partially Supported; severity Major kept | p. 8 and Figs. 2a, 2c–i: the sequence and localized-reversal parts hold; the overestimate is still unshown |
| D-02 | The partial reversal after −30 mT fits the twin, not the idealized model (Figs. 2a, 4c) | no | answered in the block and I-5; severity Major (headline rule) | — |
| D-04 | A closing outlook for a "potential" application; no result depends on it | no | severity lowered from Major to Minor | p. 8, "particularly relevant to potential biomedical applications": the abstract and the structural and magnetic conclusions do not use it, so they stand with a caveat on this sentence |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 judged Contradicted, but the map's reference direction is undefined, and with z along the beam the colours are consistent with [011] along the long axis | Partially Supported (Minor, Medium) | group_A, synthesis | A-04 | yes: Contradicted to Partially Supported |
| 2 | D-01 bundled parts that hold with one that is not shown | Partially Supported | group_D, synthesis | D-01 | yes: Unsupported to Partially Supported |
| 3 | D-04 severity too high for an outlook sentence | Minor; I-6 moved to minor points | group_D, synthesis | D-04 | severity only |
| 4 | "The one field where the models differ observably" omitted −30 mT | both fields stated | group_D, synthesis | D-02 | no |
| 5 | Descending-branch step width understated | "about 10 mT" | group_B | B-03 | no |
| 6 | Source wording stronger than C-005; [30] main-text dimensions not mentioned | reworded | group_B, group_C, 05_methods, ref_30 | B-04, C-04 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 ([51]), the source the paper cites for M_s; no verdict depends on the review having checked it. The [30] statements rest on passages returned by a page-fetch tool, not on a reading of the full text or SI. The K1 value and some textbook statements are recollection.
