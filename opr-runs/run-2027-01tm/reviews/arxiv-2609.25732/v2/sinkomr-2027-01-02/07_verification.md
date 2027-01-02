# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has a result of error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources).

Records: `verify_citations.py` reported 10 matches. For C-003, C-007 and C-009 it could not match the title by program (markup in the Crossref title; for C-007 also the differing preprint title already noted); authors and year agree. Recorded quotations were matched against the downloaded copies read in Phase 4 (line breaks and two-column layout removed). C-001, C-002, C-005, C-006, C-009 and C-010, on which Critical or Major findings rest or rested, were opened again and say what the review attributes to them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-1 | Vy alone: 10 meV at 17.94 and 41.4 nm | 10.0 at 17.94, 20.7 and 41.4 nm | new code from Eqs. (1)–(8) read off the page image, uniform Vy = 5 meV, no supercell | yes |
| D-05, I-1 | Vx alone leaves central levels unchanged | no central gap; gaps at ±(19.2 to 24.2) meV | new code, 13 sites across | yes |
| D-05, I-1 | σx⊗τx odd under iσy K; h0, tx, ty even | same | U V* U† = −V with U = iσy⊗1; iσy⊗τz fails for tx and ty | yes |
| D-03 | finite-size gap 19.5, 1.6, 0.1 meV at 5.52, 11.04, 17.94 nm | 19.48, 1.56, 0.10 | same code, V = 0; paper quotes about 0.3 at 17.94 nm | yes; difference from paper now noted |
| D-05 | coupling at 23 nm of order 10⁻⁵ meV | 7×10⁻⁶ meV | exp(−23/1.4) = 7.3×10⁻⁸, × 100 meV | yes |
| D-06, I-2 | π/0.4 nm = 7.9 nm⁻¹ vs 0.79 nm⁻¹ | 7.85, 0.785 | π/a | yes |
| C-02, I-5 | P2 splitting 5.9 … 21.7 meV at 1–8 T | 5.9, 10.0, 12.1, 15.2, 16.5, 19.6, 20.1, 21.7 | Fig. 3c redigitized at 400 dpi, 14.0 px/meV | yes (within ±0.3) |
| C-02 | free-intercept slope 2.2 meV/T, intercept 5.3 meV | 2.20, 5.24 | least squares, 1–8 T | yes |
| C-02 | Fig. 3e at 4 T 10.9 vs 15.1 in 3c; Fig. 3d 8.9 vs 6.0 | 11.0 vs 15.2; 8.9 vs 6.1 | read from figure | yes |
| C-02 | P1 through-origin slope about 1.8 meV/T | 1.81 | Σ B·δ / Σ B² = 369/204 | yes |
| C-03 | g = 35 and 52; 49% difference, about 11 standard errors | 35.1, 52.2; 48.7%; 10.7 | slope/0.057884; 0.990/√(0.065² + 0.066²) | yes |

## 3. Quotations

`build_claims.py` matched 34 of 35 claim texts exactly against the paper's plain text. Not matched: A-02, because the text layer joins the hyphenated "van-der-Waals" across a line break; checked by hand on p. 4. The quotation from ref. [54] matches the preprint.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for the four claims changed below. `04_references/ref_54.md` gave D-07 as Contradicted; the block and table say Unsupported.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Z2 = 1 is calculated and edge states are seen on both sides | yes | none | — |
| B-06 | Fig. 2e and the maps show fixed energies along the edge | yes, window too short | none | — |
| C-01 | Fig. 3b shows splitting of several peaks | yes, P3–P5 not marked or fitted | none | — |
| C-02 | Figs. 3d,e themselves are linear | partly: 3d,e do not follow from 3c, which the caption names as their source | none | — |
| C-04 | the paper claims only consistency with helical states | no | verdict Partially Supported → Supported, severity Major → none | Abstract (p. 2) and p. 3 say "consistent with"; splitting is compatible with helical states, so the sentence stands. The stronger p. 10 wording stays judged in C-05 |
| C-05 | splitting shows a spin degree of freedom | yes | none | — |
| D-05 | the paper says the 10 meV at 23 nm is not purely interedge | yes; the enhancement itself comes from the symmetry-breaking uniform term | none | — |
| D-06 | the reconstruction or the edge supplies a period | yes for the reconstruction; no edge period is reported. Added: time-reversal-even potentials open no reduced-zone gap | evidence added | — |
| D-07 | the model is phenomenological and the data show gaps | yes | none | — |
| D-08 | p. 12 claims only comparable scales | yes | none | — |
| D-10 | model gaps at 0 and ±22 meV lie near dips at −20, 0, +21 mV, and p. 13 disclaims quantitative agreement | no; the review said positions do not line up | verdict Contradicted → Partially Supported, severity Major → Minor | p. 13, "The effective model is not intended to quantitatively reproduce…", and p. 12 "qualitatively resembling"; the failure of the mechanism is carried by D-05 and D-06 |
| D-11 | no order is seen in the Fourier analysis | yes; interaction anomalies need no order | none | — |
| E-01 | a route can be proposed from a model | yes | none | — |
| E-02 | p. 14 says only "in principle" | partly | verdict Unsupported → Partially Supported, severity Major → Minor | p. 14 "in principle" and p. 8 "gap-like … rather than ideal hard gaps": no switching is claimed as shown |

The two adversarial checks on the Critical findings held. Time-reversal parity: no choice of basis consistent with the hopping matrices of Eq. (8) makes σx⊗τx even under the antiunitary operation that squares to −1. Direction: Figs. 2a–c and 2f put the edges and stripes along a, with 4.0 Å along them and 27.3 Å across; the model's x (a_x = 0.4 nm) is the edge direction and its y (a_y = 1.38 nm, Ly the ribbon width) is across.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-10 and I-6 said the model's gaps do not line up with the measured dips; three lie close | rewritten; moved to minor points | group_D, synthesis, claims.json | D-10 | yes |
| 2 | C-04 rated as if it claimed discrimination | Supported | group_C, synthesis, claims.json | C-04 | yes |
| 3 | E-02 ignored the hedge "in principle" | Partially Supported, Minor; issue I-8 moved to minor points | group_E, synthesis, claims.json | E-02 | yes |
| 4 | D-06 implied a 4 nm period alone would give mini-gaps | they also need broken time-reversal symmetry | group_D, methods, synthesis, claims.json | D-06 | no |
| 5 | I-1 said the model contradicts the p. 11 statement | reworded: the model does not preserve the symmetry that statement assumes | synthesis | D-05 | no |
| 6 | D-03 did not note the paper's 0.3 meV at 17.94 nm | noted | group_D | D-03 | no |
| 7 | ref_54 gave the wrong verdict for D-07 | fixed | ref_54 | D-07 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
