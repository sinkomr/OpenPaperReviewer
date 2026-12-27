# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Chen et al. 2022 | abstract | error | unsupported | cited for intra-cell O-site inequivalence; narrowed to what it reports (4-unit-cell nematic pair-density state); C-009 added for O-site inequivalence |
| C-006 | O'Mahony et al. 2022 | abstract | error | unsupported | described as intra-cell imaging; wording narrowed |

Valid: C-001, C-002, C-003, C-004, C-007, C-008, C-009 (7 sources). Journal records of C-001, C-002, C-004, C-005, C-006 and C-009 were confirmed by DOI (Crossref). The two year mismatches of the record script (C-004, C-006) are preprint year against journal year.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-1: Ox, Oy from Fig. 2b | 8.2, 4.45 nS; ratio 1.76-1.86 | 7.7, 4.0 nS; ratio 1.8-2.1; local peaks 8.8/5.0 = 1.75 | own template registration, red-sphere grid, colour-bar inversion | yes within digitization; range widened |
| D-04: Cu, plaquette | 2.6, 3.05 nS | 2.7, 3.2 nS | same | yes |
| I-1: profile maxima | 7.6, 5.1 nS | 7.6, 5.05 (ratio 1.5) | (6.9+8.0+5.6+9.9)/4; (4.4+6.4+5.8+3.6)/4 | yes; ratio now stated |
| D-04: topography Ox, Oy | 0.56, 0.58 | 0.40, 0.41 (grey level, different scale) | same sites on embedded topograph | yes, no asymmetry |
| D-05: measured amplitude ratio | 0.64 | 0.64 | sqrt(2.6/6.3) | yes |
| D-05, topic 4: toy model | s 0.94-1.74, \|d\| 0.99-1.76, ext s 0.54-1.46, d 0 | identical with both bands summed | own code, 200x200 k, widths 0.45/0.6/0.8 | yes; bonding-only coupling gives ext s down to 0.17 |
| D-03: LDOS Cu/O | 0.4-1.7 | 0.68-1.73 (3-30 meV) | own code | lower end not reproduced; restated with broadenings |
| B-02: Fig. 1d | exponent 1.79, slope 1.56, a 1.25, b 1.29 | 1.77-1.82, 1.55, 1.28, 1.13 | circles extracted by colour | yes; residual range restated 8-28 %, linear part 3-4 nS |
| B-03: E_J per nA | 2.07 µeV | 2.05 µeV | hbar x 1 nA / 2e | corrected |
| C-01: distance axes | 3.6-4.0 Å | 3.5-4.0 Å | spacings in Figs. 2c, 2d | corrected |

## 3. Quotations

All 25 claim texts were matched by script: 23 exact, 2 (D-01, E-02) as words only; both checked by hand against the text and found correct. The p. 4 sentence on amplitudes varying between the two paths was added as a quotation and checked.

## 4. Consistency

No claim differed in verdict, severity or confidence between blocks, synthesis table and claims.json (rebuilt by script).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 (Major) | The claim is about the pattern (O maxima, Cu and diagonal minima), and the paper says amplitudes vary between paths (p. 4). | no: the review said the paper did not mention it | answered with evidence; the false statement removed. The abstract and model comparison ignore the variation, and the weaker O sublattice is only about 1.5 times the Cu value, so Major stands | — |
| D-05 (Major) | d-wave is taken as established (pp. 1-2), the claim is how it shows up, and the p. 5 symmetry argument gives the diagonal zeros from the sign change. | partly | answered with evidence: symmetry zeros do not show other gaps give large values; measured diagonal signal is finite; an extended s gap can mimic the pattern in the toy model. Severity kept (headline claim holding in a narrower form). A judgement call; confidence stays Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "The paper does not mention" the sublattice difference | p. 4 sentence on path amplitudes quoted | 03 C, D; 06 | C-02, C-05, D-04 | no |
| 2 | Ratio "about 1.8" without the smaller profile ratio | stated as 1.5 (profiles) to 1.75-2.1 (map) | 03 D; 05; 06 | D-04 | no |
| 3 | C-005 did not support intra-cell O inequivalence | narrowed; C-009 added | 01; 03 D, E; 05; 06; citations | D-04, E-01 | no |
| 4 | C-006 described as intra-cell | wording narrowed | 01; 03 E; 06 | E-01 | no |
| 5 | Crystal-axis statement from memory | now sourced to C-006 | 03 D | D-04 | no |
| 6 | Toy model omitted bonding-only coupling | ranges added; "never suppressed" softened | 03 D; 05; 06 | D-05, D-06 | no |
| 7 | LDOS range, E_J per nA, distance-axis range, Fig. 1d residual range | restated | 00; 03 B, C, D; 05; 06 | B-02, B-03, C-01, D-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it did not support.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the review's citations. The paper's refs. [33], [35], [42], [45] were not opened and no verdict rests on them.
