# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004 (4 sources). `verify_citations.py`: 4 of 4 records match. Each quotation was found in the arXiv copy (C-002 and C-003 after joining the two-column lines). No Major finding rests on any of them. Ref. [38] is mentioned in A-03 as not opened; no statement rests on it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, I-1 | 147 Hz; 82 Hz | 147; 82 | 1.1 × 134; 0.05 × 3 × 548 | yes |
| C-06 | 9.0, 4.8, 2.7, 1.6, 1.0% | same | 1.1 J⊥ / 3U, Table I rows | yes |
| C-06 | 5.4 U needed | 5.4 | 147 / 0.05 / 548 | yes |
| A-03 | 82 Hz = 16.4 J∥; 4 Hz | same | 82 / 5; 0.05 × 0.05 × 1644 = 4.1 | yes |
| C-04 | 22 to 147 Hz | same | 1.1 × 20; 1.1 × 134 | yes |
| B-03 | 13.5 and 10.1 J∥ | 13.5; 10.2 | Er = h × 2.03 kHz; Er/30, Er/40, over 5 Hz | yes |
| D-03 | Fig. 4(b) about twice the slope of Fig. S2(c,d) | factor 2.0 | read at 300 dpi or more. (c): area under 4(b) about 1.55 against a density rise 0.78; local slopes 0.010-0.0145 against 0.021-0.028. (d): area about 1.74 against 0.88 | yes |
| D-04 | dip about 22% | 23% | (0.0275 − 0.0212) / 0.0275 | changed to 23% |
| D-04, I-2 | isolated-rung dip about 20% at 7.9 J∥, "almost none" at 12 J∥ | 21%; none | model re-evaluated: per-site dn/dμ minimum 0.0134 against maxima 0.0170 at 7.9; a single maximum at 12 | yes; "almost none" changed to "none" |
| C-01 (new) | R over 16 rungs | 0.52-0.58 at 11 atoms; 0.34-0.64 at 6-16; central eight 0.65-0.78 at 11 | isolated rungs, U = 109.6, J⊥ = 26.8 J∥, offsets 0.6 x² J∥ about the centre, μ set by atom number, T = 7.9, 10, 12 J∥ | new |
| C-01 | Fig. 2(d) 0.52-0.70 over 6-16 atoms | 0.54-0.70 | read at 400 dpi | sentence replaced |
| B-04 | upper band 0.62, 0.57, 0.54; excursions 2-4 bars | 0.645, 0.57, 0.545; about 3, 1.7, 3 bars | (0.712 − 0.645)/0.021; (0.625 − 0.572)/0.032; (0.648 − 0.544)/0.036 | no, corrected |
| C-09 | 1.33 and 1.24 J⊥ | same | 65/49; 99.5/80 | yes |

Figure readings behind C-04, D-04, D-05 (Figs. 3(b), 4(b)) agree with a fresh reading within the stated uncertainties.

## 3. Quotations

All 31 claim texts were matched by `build_claims.py`: 29 exact, 1 as words only (A-02; checked by hand, correct), 1 not found (B-01; checked by hand: verbatim, split by a figure between pp. 2 and 3). Source quotations: see section 1.

## 4. Consistency

No differences after the repairs. `claims.json` was rebuilt from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Major) | The baseline is low because R is averaged over all 16 rungs with 6-16 atoms | only as an alternative | verdict raised to Supported; severity removed; confidence Medium | p. 2 (R is the mean over the N rungs of a ladder) and Fig. 3 caption (6-16 atoms "on the 16 rungs"); the review's estimate shows 0.47 is then expected without leaving the RMI, so the resonance measurement stands. Region and reference remain as notes |
| D-04 (Major) | The claim says "reduced", not "incompressible", and the dip at half filling is plain | no; the review's supported statement repeated the claim | verdict raised to Supported; severity removed | p. 4, Fig. 4(b) upper panel and Fig. S2(c): dip several error bars deep at n = 0.5; only "µloc ≃ 0" is loose |
| B-03 (Major) | Both temperatures are below the gap; the value is openly the band centre | partly | severity lowered to Minor | p. 3: "This temperature is smaller than the gap energy", which holds for 7.9 and 12 J∥; a corrected range leaves every conclusion standing |
| A-03 (Major) | Δ is a supplement estimate that no conclusion uses | no | severity lowered to Minor; verdict unchanged | p. 4 and Sec. B II 2 model the spectra with their own ε_B range, not Δ; Sec. A IV imbalance below 0.1 bounds a run-averaged bias. The large bias is carried by C-04 and C-06 |
| C-04 (Major) | Positioning errors can give about 1.15 J⊥ (Fig. S1 caption), origin stated in Sec. B II 2 | no | answered with evidence; unchanged | — |
| C-05 (Major) | Same as C-04; the modelling includes driving and offsets | partly | none | — |
| C-06 (Major) | Both figures carry "∼"; Fig. S1 caption supports a bias of this size | no | answered with evidence; unchanged (9% exceeds the paper's own "at maximum 5%" leakage, and the upper bias underlies C-05) | — |
| D-05 (Major) | "Further evidence" is modest; finite temperature is stated | yes, in I-2 | none: the Mott side never reaches an incompressible regime | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Low baseline read as not showing the RMI | Averaging over 16 rungs accounts for it | group_C, 05, 06 | C-01 | yes: Partially Supported (Major) to Supported |
| 2 | Loose position treated as a narrowing | Supported with a caveat | group_D, 06 | D-04 | yes: Partially Supported (Major) to Supported |
| 3 | Severity above the rubric's test | Major to Minor | group_A, group_B, 06 | A-03, B-03 | no |
| 4 | Band edges and excursions in B-04 | Corrected values | group_B, 06 | B-04 | no |
| 5 | Fig. S1 caption's bias statement and imbalance bound not addressed | Added | group_C, group_A, 06 | A-03, C-04, C-06 | no |
| 6 | C-04 strongest reading was garbled; it contrasted T = 0 with the 0.47 baseline | Rewritten | group_C | C-04 | no |
| 7 | Synthesis Major findings, summary, open questions and tables | Now two Major findings (I-1: C-04, C-05, C-06; I-2: D-05) | 06 | as above | — |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions of the four sources were not opened; arXiv copies were read.
