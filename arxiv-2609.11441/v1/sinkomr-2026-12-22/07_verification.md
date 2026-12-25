# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the finished draft, not the reasoning that produced it)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

None. Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources).

Notes. Records: `verify_citations.py` matched C-001, C-002, C-003, C-005, C-006 (C-003 and C-005 titles compared by hand, as the lookup returns markup). The arXiv lookup for C-004 timed out, then returned HTTP 429; title and authors were confirmed on the arXiv abstract page. C-005 had been read only as an abstract and marked "Could not access" for the statement the paper attributes to it; the full text on PMC was opened here and does report the tetragonal-to-hexagonal change, so ref. 43's citation verdict is now Supports. C-007 (paper ref. 11, seen in triage) was missing from the table and was added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, Fig. 3a readings | χab 1.23, χc 1.59 (10⁻²) at 250 K | 1.235, 1.592 | pixel read of 600 dpi render | yes |
| C-04, predicted χ per f.u. | 0.80×10⁻² | 0.80, 0.80 | 0.68·4.53²/8/218; 0.68·4.49²/8/213 | yes, but only per f.u.; per mole Fe gives 1.18, 1.18 |
| C-04, molar unit | per f.u., matches Fig. 3b | c 0.072 µB at 1 T | χZFC(2 K)·10⁴ Oe/5585 = 0.0725 | yes (shows χ and M share a unit) |
| C-04, free fit gives negative θ for both | −20 K, −55 K (200-250 K) | ab +25 K, c −24 K (250-300 K, the paper's window) | linear fit of 1/χ at 250-297 K; 200-297 K: ab 0, c −39 K | no for ab: corrected |
| D-03, ρ ratio | 1.23 | 1.23 | 0.643/0.521 | yes |
| D-03, carrier density at 2 K, 300 K | 5×10²¹, 1.1×10²² cm⁻³ | 5.1×10²¹, 1.08×10²² | 1/(RH·e), RH 1.22 and 0.58×10⁻⁹ m³/C | yes |
| D-03, holes per f.u. | 0.26 | 0.255 | 5.1×10²¹ × 49.9×10⁻²⁴ | yes |
| D-02, Ea from slopes | 8.5, 2.9 meV | 8.5, 3.0 | 2kB × 49 K, 2kB × 17.4 K | yes |
| D-02, kBT in windows | 28-34, 18-24 meV | 28.2-34.5, 17.9-23.5 | 327-400 K, 208-273 K | yes |
| D-09 units | 1000× | 1.23×10⁻⁶ against 1.22×10⁻⁹ m³/C | 0.86 mΩ cm / 7 T | yes |
| B-04, B-06 geometry | 3a = 11.82 Å; 7/9 | 11.81; 14/18 | 3 × 3.936 | yes |
| A-04 | 1.029, 1.027 | same | 3.936/3.825; 6.441/6.27 | yes |

Figure readings rechecked on 600 dpi renders: Fig. 3a, 3b, 3c (peak positions, values at 70 K), 4a with inset (values, kinks, fit windows), 4b (MR at 7 T), 4c inset; Fig. 2c spot positions and Fig. 2g sublattices.

## 3. Quotations

All 37 claim texts were matched mechanically (`build_claims.py`, then a symbol-insensitive match on a second text extraction). A-04, B-08, C-04, C-06 did not match the layout text, and B-05 matched only as words; each was compared by hand with the paper and is verbatim and correctly located. Short quotations from the paper in the synthesis ("possibly also a bad metal") were found.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` after rebuilding.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 (Critical) | Vacancies dope a narrow-gap semiconductor into a degenerate state; the text says "likely" and "possibly also a bad metal" (p. 12) | partly | answered with evidence: transport then cannot fix a gap, and no spectroscopy or calculation is shown. The abstract ignores the hedge. The surviving sign of dρ/dT is claim D-01, not a narrower form of a gap below 10 meV; Critical kept | — |
| B-03 | The assignment is openly an assumption (p. 7); more images in Fig. S2 | yes | none: abstract and conclusion drop the assumption | — |
| B-04 | The image has zigzags at the Pd-Pd spacing that a single Fe net cannot give (p. 9) | no | verdict lowered (Contradicted to Unsupported), severity kept Major, confidence Medium | Fig. 2d and p. 9 (zigzags): the data are not inconsistent with the conclusion; the distance argument still fails to exclude Fe plus Te contrast (Fig. 2g) |
| B-05 | Satellites are shown; refinement limits and possible Fe order are stated (pp. 9-10) | yes, I-2 | none | — |
| C-01 | ZFC/FC split; "cluster spin-glass" (p. 12) | yes, I-3 | none | — |
| C-03 | Curves may be offset for clarity | yes (no offset stated) | wording of the frequency ordering narrowed for the noisy 1 Hz curve | — |
| C-04 | An unstated χ0, or a different molar normalization | partly | answered with evidence: c values fail under either normalization; ab close if per-f.u. moments were labelled per Fe. Claims about a free fit corrected | — |
| C-05 | Claims only absence of uniform order (p. 12), which Bragg scans test | partly | answered in the block; the short-range-cluster half remains unshown; Major kept | — |
| C-08 | Sharper drop for H∥ab; magnetic intensity on (001) but not (H00) (p. 12) | neutron point only as "unavailable data" | answered with evidence: weak signal, no order parameter, not shown; paramagnetic χ and M(H) favour c | — |
| D-02 | Fits are of quasi-linear windows and the gap is only "likely" (p. 12) | yes | none | — |
| D-08 | RH does fall with temperature (Fig. 4c) | yes | none: it is offered as support for the semiconductor claim | — |

Severity was re-rated for each; no severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 predictions assumed χ per f.u. without saying so; "a free fit gives negative θ" is false for H∥ab over the paper's own window | both normalizations and the 250-300 K fit given | group_C.md, 06_synthesis.md, 05_methods.md | C-04, C-06, C-07 | no |
| 2 | "Contradicted" for B-04 went further than the evidence | Unsupported, confidence Medium; reply added; "is wrong" softened | group_B.md, 06_synthesis.md, 05_methods.md | B-04 | yes |
| 3 | χ′ said to rise with frequency at every temperature | 1 Hz scatter allowed for | group_C.md, 06_synthesis.md | C-03 | no |
| 4 | Ref. 43 read only as abstract and judged not to settle the statement | full text read; supports | ref_43.md, citations.json, 06_synthesis.md | E-01 | no |
| 5 | Replies on doping (D-03), uniform order (C-05) and neutron anisotropy (C-08) not addressed | added | group_C.md, group_D.md, 06_synthesis.md | D-03, C-05, C-08 | no |
| 6 | χc > χab stated from 65 K | about 75 K | group_C.md | C-08 | no |
| 7 | Ref. 11 missing from the citations table | added as C-007 | citations.json, 06_synthesis.md | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The hk0 extinction condition (B-02) and the spin-only moment (C-06) are standard knowledge not tied to an opened source; neither verdict rests on them alone.
