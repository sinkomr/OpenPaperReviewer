# Verification log

Done in a fresh context: yes
Web access: yes

Sources already downloaded in this run were re-read for the statements attached to them; record lookups were repeated with `verify_citations.py`. No new source was searched for.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Taylanov, arXiv:1111.1416 | full_text | error | unsupported | narrowed: the source says flux-jump instability is "probably" the origin in low-Tc superconductors such as Nb; C-02 reworded |
| C-009 | Lee et al. (2024), ref. 43 | metadata | could not open | — | stays unverified (Minor claim E-03); search-summary value removed from the block |
| C-012 | dos Santos et al. (2003), ref. 15 | metadata | could not open | — | stays unverified |
| C-015 | Volodin et al. (2002), ref. 6 | metadata | could not open | — | stays unverified |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-010, C-011, C-013 (10 sources). C-010, C-011 and C-013 at abstract level, on the recorded quotations. The record lookup flagged the year for C-002, C-004 and C-005 because the reference text gave none; years added. No source was found uncited in the table (no C-014 exists or is used).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06 | 9 T onset 9.3 ± 0.2 K; Hc2(0) ≈ 19 T | 9.35 K; 18.9 T | read from Fig. 1d at 0.90 Rn (1.76 Ω, above the plateau near 1.3–1.4 Ω); 0.693 × 13.96 × 9/(13.96 − 9.35) | yes |
| B-06 | 5 T onset about 11.4 K; 19 T | 11.35 K; 18.5 T | 0.693 × 13.96 × 5/(13.96 − 11.35) | yes |
| B-06 | 9.13 T matches zero resistance (9.2 T) | 9.25 T; 9.1–10 T along the map's low-R edge | 0.693 × 13.96 × 9/(13.96 − 4.55); Fig. 1c colour scale | yes |
| B-06 | 9.13 T allows about 4 T at 9.3 K | 4.1 T | dirty-limit WHH solved with the digamma form; the curve through (9.35 K, 9 T) has Hc2(0) = 20 T | yes |
| B-07 | 17.5 and 19 T for 7 mTorr | 17.4 and 19.0 T | onsets 9.05 K (9 T), 11.55 K (5 T), Tc 14.13 K | yes |
| A-02 | (111) offset 0.3 ± 0.1°; d = 2.50 and 2.48 Å | 35.8° and 36.1°; 2.51 and 2.48 Å | Bragg, Cu Kα; substrate lines coincide | yes, one spacing corrected |
| D-02 | 10 % random replacement: sixfold 0.41, spread 1.8 ε0 | reproduced, but see section 6 | `jitter.py` and a minimum-spacing variant | changed |
| C-09 | components 0.06 and 0.92 at h = 0.55 | 0.060, 0.915 | printed fit | yes |
| C-10 | ν = 1.5, 1.7; free 1.27 ± 0.22, 1.53 ± 0.14 | 1.52, 1.71; 1.28 ± 0.22, 1.53 ± 0.14 | log–log fit of Fig. 2f points | yes |
| E-01 | 2Lc = 21, 18 nm | 21.2, 17.7 nm | Lc² = 2dξ/(3√3 ln(d/ξ)), read from the page image | yes |
| E-02 | relative spread ratio 1.5–3.3 | 1.53–3.30 | `jitter.py`, λ × 0.5–2 | yes |

## 3. Quotations

Claim texts were matched mechanically: 39 of 42 found. C-05, D-06 and E-01 are not matched because an equation, a line break or a hyphen interrupts the extracted text; D-06 was checked against a raw extraction of p. 6 and is verbatim; C-05 and E-01 read as verbatim around the interruption. Source quotations for C-005 and C-001 were checked against the source text.

## 4. Consistency

`claims.json` was rebuilt from the blocks with `build_claims.py --write`, and the synthesis table updated for the five claims changed. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Transport establishes the coupling regimes (stated, p. 3) | yes | none | — |
| A-02 | Same target and gas flows (Methods) | yes | none | — |
| B-02 | The field-grown plateau is what weak links give | yes | none | — |
| B-06, B-08 | Another criterion or a shallow slope near Tc | partly | answered with evidence: the stated 0.90 criterion lies above the plateau; low-field onsets give about 2 T/K; full WHH gives 20 T | — |
| B-09 | Jc differs clearly | yes | none | — |
| C-02 | Cited avalanches occur at mT fields, not tesla | no | block and I-4 state it; wording weakened from "signature of" to "not excluded"; severity kept, as the paper does not address the lower Jc on cooling | — |
| C-03 | The higher current to high field is measured, and the paper disclaims a unique origin | no | verdict raised to Partially Supported; severity Major to Minor | Fig. 2c,d and p. 4 ("do not identify a unique microscopic origin"): the current-carrying conclusion stands; only the tie to the second maximum lacks support |
| C-12 | Worded as "consistent with"; both exponents reported | yes | none | — |
| D-01 | Extraction is described in the Supporting Information | no | Unsupported to Cannot Evaluate; severity kept | p. 9, Supporting Information list |
| D-02, D-08 | Random replacement creates vortex pairs no peak finder would report; Fig. 5c varies smoothly | no | test redone (section 6); verdicts and severity kept (one field of view, no error estimate) | — |
| D-05 | The sentence reports the plotted fractions | no | verdict raised to Supported | Fig. 4f: the quoted fractions are those plotted; the image-quality question stays under D-02 and D-08 |
| E-05 | "Consistent with"; the paper says the maps do not image boundaries | partly | severity Major to Minor | p. 8–9: "not, however, a direct map of individual GBs"; a stated limitation |
| F-01, F-02 | The two films differ in all three kinds of measurement | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Position-error test placed random points arbitrarily close to others, inflating the energy spread; "covering the 5 mTorr values" overstated | displacement errors and minimum-spacing replacement reported; sixfold and ψ6 differences reproduced, energy spread only partly; large-scale variation in Fig. 5c noted | group_D, group_E, 05_methods, synthesis | D-02, E-04, E-05 | no |
| 2 | "Signature of flux-jump instability" without noting that cited avalanches end at mT to tens of mT | scale mismatch stated; wording weakened; field shift no longer counted as evidence | group_C, 01, synthesis, citations | C-02 | no |
| 3 | C-005 overstated | narrowed | group_C, citations | C-02 | no |
| 4 | D-01 called the extraction undescribed although the supplement lists it | Cannot Evaluate | group_D, 05_methods, synthesis | D-01 | yes |
| 5 | D-05 judged on interpretation rather than the stated numbers | Supported | group_D, synthesis | D-05 | yes |
| 6 | C-03 judged more harshly than its wording | Partially Supported, Minor | group_C, synthesis | C-03 | yes |
| 7 | C-09 Unsupported although half of it (fp maximum) holds | Partially Supported | group_C, synthesis | C-09 | yes |
| 8 | E-05 rated Major for a stated limitation | Minor; blocked-by removed (also on D-08, which does not fail only through D-01) | group_D, group_E, synthesis | E-05, D-08 | severity only |
| 9 | 5 mTorr spacing 2.50 Å; years missing in three references | corrected | group_A, citations | A-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error beyond the narrowed C-005 statement.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-009 (ref. 43: whether λ(0) = 310 nm follows from it, E-03); C-012 (ref. 15: support for the two-step signature, B-03); C-015 (ref. 6: boundary pinning, E-05). No Contradicted verdict and no Critical rating rests on them.

Not checked: the Supporting Information; full texts of C-010, C-011 and C-013; vortex positions in Fig. 5 were taken from the reviewer's digitization script, not independently re-extracted; the position-error tests use 80 Oe and the 7 mTorr film only.
