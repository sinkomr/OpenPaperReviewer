# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 (as first entered) | He et al., PNAS 111, 18501 (2014) | abstract | error | other: the recorded quotation ("single-layer FeSe/SrTiO3") supported nothing, and access was overstated as full text | quotation replaced with a sentence from the abstract, access set to abstract; status confirmed |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012, C-013, C-014 (12 sources), and C-011 after the repair.

Record lookup: 13 of 13 match. Quotations from arXiv copies were matched mechanically against the source text; abstracts for C-001, C-002, C-010 and C-012 were fetched again from OpenAlex. C-009: arXiv lists only v1 of 1712.07215; its appendix on Griffiths phases was read. C-007: the preprint prints "4 − 4/3x" where 4 − 3x fits its own x = 1.33 boundary; noted. C-014: quotation replaced by one that carries the νψ = 0.6 value now used for D-08.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06, I-1: maximum of Eq. (8) | 2.14, 2.28, 1.30, 1.67 | same | 0.73 ln(9.36/0.5); 0.79 ln(8.98/0.5); 0.82 ln(2.44/0.5); 0.86 ln(3.48/0.5). Eq. (8) read from the page image | yes |
| D-06: ratio of data to maximum | 1.6-2.6 | 1.55-2.55 | 5.46/2.14, 5.44/2.28, 3.19/1.30, 2.59/1.67 | yes |
| D-06 (added): T needed for zν = 5.46 | about 5 mK | 5.3 mK | 9.36 exp(−5.46/0.73) | yes |
| D-06 (added): least-squares T̃0, x≃1.35 ⊥ | about 9.5 K | 9.46 K | ln T0 = mean(zν/0.73 + ln T), 17 digitized points, T = 0.5 to 2.1 K (assignment assumed). The other panels give 14.3, 3.3, 3.0 K against 8.98, 2.44, 3.48; other weightings differ | yes (x≃1.35 ⊥ only) |
| D-02, I-2: points in Fig. 8(c,d) | 14, 13 | 14, 13 | counted on a 450 dpi render | yes |
| D-02: windows available | 7 (Fig. 5), 10 (Fig. 6) | same | 9 and 12 isotherms, less 2 | yes |
| D-04, D-08: νψ and excess over 0.61 | 0.70-0.86; 15-41 % | same | 0.5 × Table II ν; 0.70/0.61, 0.86/0.61 | yes |
| E-08: ρ of the films | 1.4 and 0.84 mΩ cm | same | Fig. 2(a); Table I | yes |
| A-03: lattice constant | 4.626, 4.602 Å | same | 1.5418 / sin θ for 2θ = 38.94°, 39.15° | yes |
| A-05: electrons per Zr | about 3.5 | 3.4 | 1.41e23 / (4 / (4.6e-8 cm)³) | yes |
| A-06: kFℓ, x = 1.50 | 0.31 | 0.31 | 4108 × 9.57 × (6.5e28)^(-1/3) / 3.15e-5 | yes |
| B-04: ξ⊥(0.7Tc)/d | about 1/6 | 0.17 | 18.6/√0.3 / 200 | yes |
| C-02, E-01: size of the effect | about 0.5 % | crossings 0.3-0.4 % | Fig. 5 axis values | yes for the crossings, not for "all of the analysis" (wording corrected) |

## 3. Quotations

All 35 claim texts were run through `build_claims.py` against the non-layout text: 23 exact, 3 matching as words only, 9 not found. The 12 inexact ones were compared word by word; the differences come from ligatures, symbols (kFℓ, subscripts) and line or page breaks. No claim text was changed. The paper passages quoted in the defence pass (III.B p.6 and p.7, III.C, IV) were read in the extracted text.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated for C-05, D-06, E-04, E-05 and E-08. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | One example is shown, as is usual; Fig. 8 rests on many windows and Fig. 6 excludes d = 3 | in part (C-04 credits the d = 3 test) | none: the other windows are not shown anywhere | — |
| D-02 | The text says zν "appears to diverge" | yes, after adding it to the block | answered with evidence; severity kept because the point set and uncertainties are undocumented | — |
| D-06 | The T̃0 values do come from least-squares fits; Eq. (8) is asymptotic | no | verdict changed from Contradicted to Partially Supported: the values are of least-squares size; the misfit, largest at low T, stands | III.B, p.7 (Eq. 7 valid near T → 0) does not cover the low-temperature misses |
| D-07 | The paper limits the collapse to the vicinity of B* and low T and names temperature corrections | yes, after adding it | answered with evidence | — |
| D-08 | The excess over 0.61 is acceptable, the fixed-0.60 curves fit, and 3D films with a 2D-type law exist [25] | no | answered with evidence (C-014 added); severity kept: no σ(νψ), no 3D activated fit | — |
| E-01 | Moving crossings and rising zν are the usual basis of QGS claims | yes | none | — |
| E-02 | Such defects are unavoidable in these films | yes | none; headline claim that survives in narrower form is Major | — |
| E-04 | The paper presents the 2D rare regions as a possibility | no | severity lowered Major → Minor | III.C, last sentence (direct observation "remains an open challenge"); IV (rare regions "are suggested to be 2D"). The observational claims do not rest on it |
| E-05 | [53] allows Griffiths-like behaviour over an intermediate range; other theory [42, 44, 45] is cited | yes, after adding it | none; confidence High → Medium (preprint v1 only) | — |
| E-06 | The evidence covers four films and two field orientations | yes | none | — |
| E-08 | All claims are stated for x ≳ 1.30, and the other representative film is consistent | no | severity lowered Major → Minor; moved from the issues to §4 | Abstract ("For each film with x ≳ 1.30"); III.B, p.4 (four films similar); Figs. 5(b,d), 6(c,d), 8(c,d) for x≃1.50, matching Fig. 2(a). Conclusions stand whichever of x≃1.30 or 1.35 was measured |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 treated the fit statement as contradicted | Partially Supported, Medium; text rewritten | group_D, synthesis, claims.json | D-06, D-07 (blocked-by removed: it has grounds of its own) | yes (D-06) |
| 2 | C-05 was Contradicted on a short-range boson result that need not apply to charged superconductors (the Coulomb argument is recollection, so marked as such) | Unsupported, Medium | group_C, ref_2, synthesis, claims.json | C-05 | yes |
| 3 | E-04 rated Major although the paper states the limitation | Minor | group_E, synthesis, claims.json | E-04 | severity only |
| 4 | E-08 rated Major although every conclusion stands after a correction | Minor | group_E, synthesis, claims.json | E-08 | severity only |
| 5 | E-05 confidence High on a preprint; "grows with" for "grows at most with" | Medium; wording fixed | group_E, ref_53, synthesis | E-05 | no |
| 6 | "Points lie below every crossing in Fig. 5(b)" followed from the plot window only | removed; replaced by the window-count arithmetic | group_D, synthesis | D-02 | no |
| 7 | "All of the analysis" concerns features within 0.5 % | restricted to the crossings | group_C, group_E, synthesis | C-02, E-01 | no |
| 8 | D-08 omitted the paper's reply and the 3D precedent in Ref. [25] | added | group_D, ref_25, citations, synthesis | D-08 | no |
| 9 | A-05: cited formula and comparison stated without the source's misprint or measured value | added | group_A, ref_28, citations | A-05 | no |
| 10 | C-011 quotation and access level | fixed (section 1); A-08 text now states what the abstract says | citations, group_A, synthesis | A-08 | no |
| 11 | Appendix C said [32] and [1] had been read as abstracts, with no record of it | restated as record checks at most | synthesis | — | no |
| 12 | Overlay labels ran over the figure's own text | redrawn from a new render; same four values | figures/fig8_eq8_overlay.png | D-06 | no |
| 13 | Ref. [53] author initial misprinted in the paper, not listed | added to §4 | synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits: several sources were read as preprints or abstracts only (synthesis, Appendix C).
