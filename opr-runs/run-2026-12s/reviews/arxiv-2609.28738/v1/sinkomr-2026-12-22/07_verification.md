# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the paper, not the reasoning behind them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Holbrook et al., arXiv:2412.02813 | full text | error (the statement attached to it was wrong) | unsupported | The main text does combine STM maps with DFT Wannier functions. A-06 re-judged; Ref. 15 deep-dive rewritten |
| C-006 | Xu et al., arXiv:2111.02433 | abstract | error (cited in the checklist for another paper's content) | misattributed | P-24 and P-26 benchmarks changed to C-005 |
| C-007 | Su, Schrieffer, Heeger 1979 | metadata | could not open (not opened; record only) | — | Added to the table; no verdict rests on it |
| C-008 | Author correction to ref. 2 | metadata | could not open (not opened; record only) | — | Added to the table; no finding rests on it |

Valid: C-001, C-002, C-004, C-005 (4 sources). Records of all eight entries match on identifier lookup. Quotations for C-001 to C-004 and C-006 were matched against the fetched pages or texts; the C-005 quotation was matched in a plain-text extraction of the preprint, which was also searched for the driven COMSOL study, the single-cavity spectra and the phase-resolved compact states the review attributes to it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 | lower gap edge 5.699 kHz, 3 Hz below peak | 5.699; 3 Hz | 5.782 - 0.083; 5.702 - 5.699 | yes |
| D-02 | 6 % compression, up to 130 Hz | 6.2 %, 128 Hz | (5.782-3.864)/(5.780-3.736) = 0.938; 3.864-3.736. Tick positions and white-point rows re-measured | yes |
| D-08, D-03 | outer near-source markers 0.6-0.7 of inner maximum | 0.58-0.68 in diameter; about 0.45-0.65 in \|p\| by the legend | 7.0-8.3 pt against 12.3 pt; legend diameters 1.28, 2.17, 3.42, 4.83 pt for 0, 1/3, 2/3, 1, rescaled from panel c | yes in diameter; the area reading (0.35-0.5) is not borne out by the legend |
| D-05 | largest inner marker not clearly opposite the source | it is opposite | diameters 12.3 (opposite), 12.1, 11.9, 11.3, 10.0 pt; the script had merged the opposite marker with the lobe outline | no, corrected |
| Topic 2, D-01, D-03 | resonance 0.12 kHz wide, larger than the gap | flat-band ridge about 60 Hz at half amplitude | colour-scale profile of Fig. 4d above 5.785 kHz at five wavevectors | no, corrected: the 0.12 kHz belongs to an averaged corner peak |
| B-05 | chain 1 interior mean about 98 pt² | 106 | mean of 54, 78, 92, 133, 183, 76, 83, 146 | no, corrected (verdict unchanged) |
| B-04, B-03 | end/interior 2.5-3.5; spread 1.8 and 2.3 | same | 139/55, 191/55; (16.6/12.4)², (15.4/10.2)² | yes |
| C-03, A-07 | gap 0.088; about 0.007 at εI = 0 | 0.0883; 0.0069 | tight-binding script rerun | yes |
| E-02, E-04 | corner state 0.025 above band top, 98 % in corner cell | 0.025, 98 % | 1.883 - 1.858; flake scripts rerun | yes |
| E-05 | 32 of 35 signs agree | 32 of 35 | marker-matching script rerun | yes |
| D-03 | driven ring 0.6-0.7 at 60 Hz half-width | 0.59-0.71; 0.82-0.87 at 30 Hz | point-drive script rerun with added width | yes |

## 3. Quotations

All 39 claim texts were matched against a plain-text extraction: 33 exactly, 2 ignoring symbols (C-03, E-02), 4 not found by the program (A-06, C-05, D-11, F-03). The last four were checked by hand and are verbatim apart from line-break hyphenation and symbols. The synthesis quotation "same cavities" was not verbatim and is now "the same pz resonant cavities". Other quotations in the Major findings were checked against pp. 3-5.

## 4. Consistency

No difference was found between the scrutiny blocks and the synthesis table before the corrections. `claims.json` was built from the registry and the blocks after them, and the synthesis table and group counts were updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (was Major) | Flat band and gap, the features the paper builds on, agree without any scaling; lower bands differ by a few percent at most | no | severity lowered to Minor | p. 3: fsim = 5.780 kHz and ∆sim = 72 Hz (Fig. 3e) against fmeas = 5.782 kHz and ∆meas = 83 Hz (Fig. 4d). No later claim uses the lower bands, so every conclusion stands once the scaling is stated |
| D-03 | The five measured lobes alternate and centre on the void; the sixth is the source; leakage is on the source side | partly | none. The image holds in that narrower form, and the outer response is large | — |
| D-08 | "Near zero" refers to sites away from the source and to other cells; the map localizes to one unit cell | yes | none. The sentence says beyond the inner hexagon, and four such sites are large | — |
| E-02 | 5.702 is above 5.699, the peak is new, and tight binding predicts a gap state | yes, but the width used was wrong | width corrected; verdict and severity kept, since 3 Hz is far below even the 60 Hz ridge | — |
| E-07 | The abstract says "predicted boundary states", and new peak plus sign pattern show them | partly | none; marked blocked by E-02, because the predicted corner state is an in-gap state (Fig. 5 caption) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Largest inner marker said not to be opposite the source | It is | 00, group D, synthesis | D-05 | Partially Supported (Minor) → Supported |
| 2 | Ref. 15's method judged from its abstract | Main text read | group A, ref_15, citations, synthesis | A-06 | Partially Supported (Minor) → Supported |
| 3 | A claim lowered for a misprinted colour bar that affects no conclusion | Claim stands; misprint listed as cosmetic | group E, synthesis | E-01 | Partially Supported (Minor) → Supported |
| 4 | Overlay finding rated Major | Defence pass | group D, synthesis (I-3 moved to minor points) | D-02 | verdict kept; Major → Minor |
| 5 | 0.12 kHz corner-peak width used as the resonance width, said to exceed the gap | Fig. 4d ridge is about 60 Hz; leakage cause stated as not identified | 00, groups D and E, methods, synthesis | D-01, D-03, D-08, E-02 | no |
| 6 | Marker-to-amplitude reading for Fig. 4c left open | Legend reading added | group D, synthesis | D-08 | no |
| 7 | Arithmetic: interior mean 98 | 106 | group B | B-05 | no |
| 8 | A-01 rated High on an abstract | Medium | group A, synthesis | A-01 | confidence only |
| 9 | C-006 cited for C-005's content | Fixed | checklist, citations, synthesis | — | no |
| 10 | Two outside sources missing from the table | C-007, C-008 added | citations, synthesis | B-05 | no |
| 11 | E-07 did not record its dependence | Blocked by E-02 | group E | E-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of C-003 or C-006 for the statements that were in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (mentioned under B-05 as not opened; the verdict rests on the paper's figure) and C-008 (existence of a correction to ref. 2; no finding depends on it). The journal texts of refs. 15 and 16 were not opened; A-04 and A-06 rest on their preprints. The priority searches behind A-05 and F-01 were not repeated here; both stay at Low confidence.
