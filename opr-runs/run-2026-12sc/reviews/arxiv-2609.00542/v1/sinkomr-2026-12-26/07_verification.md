# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Sun et al., Nature 2023 (Ref. 2) | full_text | error | unsupported | narrow the statement (F-04, synthesis, ref_2); verdict kept |
| C-008 | Kasahara et al., Nature 2012 (Ref. 36) | full_text | error | other (quotation was another work's title from the reference list) | replace the quotation; statement unchanged |
| C-009 | Jiao et al., Physica C 2024 (Ref. 50) | metadata | could not open | none | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-010, C-011 (8 sources). C-010 and C-011 were added in this phase to check F-04. The record lookup matched all nine original records, and found the records of C-010 and C-011 by identifier.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-06, I-1 | Ni = +3 − δ | 3 − δ | 2(3) + 2 + 2n = 2(7 − δ), n = 3 − δ | yes |
| F-01 | 41% Sr on the rock-salt site | 41.2% | Table 1, Sr2 = 0.412 | yes |
| E-02 | ratio 0.49 to 0.52 | 0.49 to 0.52 | 0.92/1.86; 0.92/1.78 | yes |
| B-02 | Ni–O 1.915, 1.953, 1.99 Å; 175.8° | same | c = 19.9908: 0.09771c; 0.09969c; offset 0.00351c = 0.070 with a/2 = 1.913; 180 − 2 atan(0.070/1.913) | yes |
| A-04 | La + Sr = 3.00; La:Sr = 1.63 | same | 1.86 + 1.14; 1.86/1.14 | yes |
| B-07 | Sr 2.000, La 4.000 per cell | same | 2(0.176) + 4(0.412); 2(0.824) + 4(0.588) | yes |
| C-03 | 5.6% and 29% | same | 0.22/3.95; 0.205/0.705 | yes |
| C-06 | 1.047 μB | 1.047 | sqrt(8 × 0.137) | yes |
| B-05 | c = 19.96 and 20.39 Å | 19.98 and 20.41 Å | λ/(2 sin θ) × 10 with λ = 1.54184 Å (Methods) | no; corrected |

## 3. Quotations

All 41 claim texts were matched against the plain-text extraction: 37 exact, 2 as words only (A-03, E-01), 2 not found (C-03, C-06). The four were compared by hand with the layout text and are verbatim apart from subscripts and line breaks. Many page numbers were wrong (later pages were cited one to four pages too high); they were checked page by page against the PDF and corrected.

## 4. Consistency

The claim check found no difference between the scrutiny blocks and `claims.json`. `claims.json` was rebuilt after the changes. The synthesis header row for citation verification was malformed and was fixed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | SrO2 supplied oxygen (p.9), O occupancies are 1 (Table 1), O7−δ is nominal (p.4), and reduced S3 is insulating unlike the as-grown crystal | partly | answered with evidence in A-06 and I-1: none bounds δ; La3Ni2O7−δ near Ni 2.5+ can also be metallic (C-001). Cannot Evaluate, Major kept | — |
| F-01 | The wording is an attribution; the calculated filling is far from La3Ni2O7; films lose superconductivity on over-doping; S3 to S5 varied oxygen | yes, in F-01, D-04 and I-2 (reduction is confounded with apical vacancies, as the paper says on p.7) | none; Partially Supported, Major kept | — |
| F-02 | Pp.7-8 argue that lower dz2 filling weakens J⊥ even if the hopping grows, citing Ref. 40 | yes, in F-02 and I-2 | none; the argument computes no exchange or pairing strength for this compound. Unsupported, Major kept | — |
| F-03 | The sentence is hedged ("This finding suggests", p.8), and a large calculated γ pocket without superconductivity shows presence alone need not suffice | yes, in F-03 and I-2 | none; the hedge does not supply evidence that position is crucial, and the closing generalisation must be reworded. Unsupported, Major kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 2 was said to match a statement about a tetragonal structure; it reports orthorhombic Fmmm | statement narrowed; Refs. 26 and 27 opened and added; caveat in Section 4 | group_F, synthesis, ref_2, citations | F-04 | no |
| 2 | C-008 quotation came from the source's reference list | replaced | citations | F-05 | no |
| 3 | C-003 quotation did not show the x = 0.2 content | replaced | citations | A-03 | no |
| 4 | A rigid-band inference was attributed to Luo et al. | marked as the review's own expectation | group_E | E-03 | no |
| 5 | c values computed with a slightly different wavelength | 19.98 and 20.41 Å | group_B | B-05 | no |
| 6 | Wrong page numbers | corrected | extraction, checklist, registry, scrutiny, methods, ref_61 | many | no |
| 7 | I-1 and A-06 did not answer the obvious reply on δ | reply added and answered | group_A, synthesis | A-06 | no |
| 8 | Malformed header row | fixed | synthesis | none | no |

No severity changed. Final sweep: after corrections, a search of the phase files found no remaining use of a source for the statement it was marked wrong for.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-009 (Ref. 50), only the paper's own report that oxygen-annealed polycrystals take x < 0.1; no verdict or finding rests on it.
