# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Bobrov et al., arXiv:1207.6486 | full_text | error | unsupported | Patched in B-02 and B-06. The review said the 60 mV peak was named as not accounted for by the two-phonon comparison; the source's exception is to the match with calculated dispersion curves. The source also says the convolution "coincides perfectly in a form" with its data; this was missing and is now stated in B-02, B-05, B-06 and I-1. No verdict changed. |

Valid: C-002 to C-011 (10 sources), and C-012 (arXiv:2109.00806, the paper's [21], added in this phase for the defence pass).

How checked: record lookup on C-001 to C-011 (9 match; C-002 and C-008 differ only as preprint against journal year). Recorded quotations of C-001 to C-005, C-008 and C-009 matched mechanically in downloaded texts. C-006 and C-007 abstracts fetched again from OpenAlex; the article number 134510 is confirmed; the C-007 quotation was lengthened so that it covers both statements attached to it. C-010 and C-011 remain abstract-only and are used only for what their abstracts and records carry. The record of C-012 was not run through the lookup script; its text was read.

What the 2012 paper shows was checked on its pages and Fig. 4: the two-phonon convolution, the "unclear to us" sentence, the dispersion alternative, the dirty distorted core, the absence of normal-state structure, the factor 3 in Eq. 21, diameters 2-3.4 nm, and the peak near 4-5 meV with a minimum near 8 meV.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | d = 3.7 nm | 3.69 nm | ρ/2R = 3.1e-9 cm; 16ρl/(3πR) = 1.34e-13 cm²; sum of term and root = 3.69e-7 cm | yes |
| A-03 | 6.33 nm without the 3 | 6.33 nm | 16ρl/(πR) = 4.01e-13 cm² | yes |
| E-04 | G(0)/G_N = 2.13 | 2.13 | 73/34.3 | yes |
| E-04 | BTK maximum 1.71 at Z = 0.237 | 1.707 | 2(1+Z²)/(1+2Z²)² | yes |
| E-04 | model R(0)/R0N = 0.73, SF 1.95 | 0.728, 1.94 | conductance-weighted BTK at 1.65 K; (1-0.470)/(1-0.728) | yes |
| C-01 | R(0)/R0N = 0.607, SF 1.02 | 0.603, 1.005 | same code, 4.2 K, independent broadening form | yes, within rounding |
| E-03 | weighted gaps 0.89 and 1.55 meV | 0.888, 1.548 | Σk·Δ | yes |
| B-02, I-1 | Fig. 3 at 45, 49, 59 meV | read at 600 dpi: about 8 against 25, 0.3 against 12, 23.5 against 2-11 Ω | figure reading | yes; the 59 meV model value restated as a range |
| E-04, D-01 | Fig. 8: R(0) 34.3 Ω, R0N 73 Ω | same | figure reading at 450 dpi | yes |

## 3. Quotations

All 38 claim texts were matched against the paper's text: 37 exact. B-07 is split in the text extraction by a page break and the Fig. 5 caption; checked by hand on p. 8. Page locations of A-03 (p. 7, not 8), D-03 and D-07 (p. 13, not 12) were corrected. Quotations from the 2012 paper used in the corrected blocks were checked against its text.

## 4. Consistency

No difference between blocks, synthesis table and claims.json was found before the changes; claims.json was rebuilt after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | The data end at twice the model cutoff, and the convolution was judged to coincide in form in [4] | partly | answered with evidence; wording on the endpoint corrected. Critical stays: the convolution misses the shape and gives no weight | — |
| C-05 | Two terms need SF above 1 and miss d²V/dI²; three terms fix both | no | verdict Unsupported to Partially Supported; severity Critical to Major | Fig. 5 and Sec. 4.2, p. 9. The narrower statement survives: this contact's curve needs a third term under a common-Z BTK model. Identification as a third gap does not follow. The counter-evidence from tunneling is c-axis, which weakens it. Experts could rate this either way |
| E-02 | The moved Δ3 (3.46 meV) matches the corrected ab Δ3 (3.44 meV) and Z1,2 match ab | no | answered; confidence High to Medium. Critical stays: the ab term is not established and the c fit is out of bounds | — |
| B-01, B-03 | [21], cited on p. 8, shows a second contact with similar structure to about 65 meV | no | answered with evidence (C-012); verdicts unchanged, since a second contact does not fix the origin | — |
| B-02 | [4] judged the agreement perfect in form | no | answered; unchanged | — |
| A-05 | The sum rule makes the shape immaterial | yes, A-05 | none | — |
| A-06 | Variations are shown in [20] and [21] | partly | answered; unchanged | — |
| B-06 | The convolution lies in the same interval | yes | none | — |
| B-07 | Offered only as "appears to be related" | yes; it is repeated in Conclusion 1 | none | — |
| B-09 | [4] argues the excess current comes from the ordered edges | no | answered (an assumption there); Zn comparison qualified | — |
| B-10 | Phonon features are accepted quality markers | yes | none | — |
| C-01 | The tunneling values are c-axis | no | answered; unchanged | — |
| D-03 | The 3.46 and 3.44 meV match | no | answered; unchanged | — |
| D-04 | It is an explanation of a fitted value, not a conclusion | no | severity Major to Minor | Abstract and Sec. 6 (p. 14) do not restate the mechanism; no conclusion rests on it, and the gap count is judged in D-03 and E-02 |
| D-05 | Same | no | severity Major to Minor | Abstract and Sec. 6 (p. 14) do not restate the mechanism; the fitted value and every conclusion stand or fall without it |
| E-01 | Anisotropy agrees with [26] | yes | none | — |
| E-03 | Δ2 alone is larger along c, Δ1 being proximity-suppressed | yes, E-03 | none: the paper's largest gap is assigned to ab | — |
| E-04 | The paper discloses SF 1.9 and says in Conclusion 3 that the question is open | yes | none: the c parameters are still used for conclusions | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Source's 60 mV exception attributed to the wrong comparison; its favourable sentence omitted | Restated; C-001 marked corrected | group_B, synthesis, ref_4, citations | B-02, B-05, B-06 | no |
| 2 | Second contact in [21] not considered | Added as C-012 | group_A, group_B, synthesis, methods, checklist, ref_21, citations | A-06, B-01, B-03 | no |
| 3 | C-05 rating did not credit the narrower statement the paper shows; c-axis nature of the tunneling comparison not said | Re-rated; I-2 moved to Major as I-3 | group_C, synthesis | C-05, C-01 | yes (C-05) |
| 4 | E-02 did not address the 3.46/3.44 meV match | Added; confidence Medium | group_D, group_E, synthesis | D-03, E-02 | confidence only |
| 5 | D-04, D-05 rated Major though no conclusion rests on them | Minor; moved to section 4 | group_D, synthesis | D-04, D-05 | severity only |
| 6 | Endpoint of the convolution called no real test | Restated as one limited consistency check | group_B | B-05 | no |
| 7 | Zn result used against necessity without saying it does not transfer directly | Qualified | group_B | B-09 | no |
| 8 | Three page locations | Corrected | group_A, group_D | A-03, D-03, D-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the erroneous attribution.

## 7. Outcome

Citation verification: all.
Sources still unverified: none. C-006, C-007, C-010 and C-011 were read as abstracts only, so statements that depend on their full text (the gap values of [25], the phonon cutoff of [15]) stay unchecked and are marked so in the review.
