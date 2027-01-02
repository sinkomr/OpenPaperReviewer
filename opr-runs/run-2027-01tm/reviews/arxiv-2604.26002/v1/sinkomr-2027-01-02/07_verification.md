# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-009 (9 sources). Records: C-001 to C-006, C-008 and C-009 matched on the registry lookup. C-007 first gave a year mismatch, because its identifier was the arXiv preprint (2023) and the reference the journal article (2024); the journal DOI (10.1038/s41467-024-52847-9) was found on Crossref, which lists the same title, volume 15, article 8526, 2024, and the identifier was replaced. The recorded quotations of C-001 to C-008 were found in the text copies read by the review (arXiv versions). C-001, C-002, C-003 and C-004 were reopened at the passages that carry A-01, A-02, E-03, E-09, F-01 and F-03. The C-009 quotation rests on the abstract only and was not re-fetched.

## 2. Numbers

Fig. 2b and 2c were checked from the figure's vector paths in the PDF (page 3), with axis values taken from the tick positions, and against renderings at 400 to 1200 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-2: data minus curve near +0.7 mV | +8 | +7 to +12 | vector points minus interpolated curve | yes |
| C-03, I-2: near −0.7 mV | −3 | −1 to −2.5 | same | roughly; now "2 to 3" |
| C-03, I-2: at 0 mV | −7 | minima 177.8 and 184.0; −9 to −14 at ±0.05 mV | same | no; now "6 to 14 below within 0.1 mV" |
| C-04, I-2: F* at +0.5 mV | 1.31 ± 0.05, bars ±0.15 | mean 1.29 (1.24 to 1.35), bars ±0.14 | 4 points, 0.4 to 0.6 mV | yes |
| C-04, I-2: F* at −0.5 mV | 0.95 ± 0.03, bars ±0.1 | mean 0.94 (0.91 to 0.95), bars ±0.11 | 4 points | yes |
| C-02: linewidth | about 1 µeV | 1.02 µeV | Γ = G·4kT/(π·2e²/h) = 1.45·4·43.1/(π·77.5), T0 = 1 | yes |
| E-02: current at ±0.5 mV | 0.12 nA | 0.12 nA | half of peak area, 1.45 µS × 4kT/e (0.17 mV) / 2 | yes |
| E-02, I-2: current offset | about 15 pA, F* ≈ 1.06 | about 20 pA, F* ≈ 1.1 | see below | no; corrected |
| E-09: F* = 2 − T0 | 1.04 (ratio 1.5), 1.25 (ratio 3) | 1.04, 1.25 | Lorentzian T(E) with peak T0: F* = 2(1 − ∫T²/∫T) = 2 − T0; T0 = 0.96, 0.75 | yes |

Current offset. The earlier estimate took the 0 mV value of the curve as the zero-current level at ±0.5 mV. The dynamical resistance at 0 mV is very different, so that level does not apply there. The level B follows from Fig. 2b and 2c together, (data − curve) = (F* − 1)(curve − B): with residuals of about +7.6 and −2.2 and F* of 1.29 and 0.94, B ≈ 199 on both sides. Data minus B is then about 34 (+) and 30 (−), and curve minus B about 26 and 32. From 34/(26+x) = 30/(32−x), x ≈ 4.7, F* ≈ 1.09, x/mean = 16%, and 0.16 × 0.12 nA ≈ 19 pA. The estimate assumes equal circuit gain at the two polarities and a current zero that is not fixed independently.

## 3. Quotations

All 30 claim texts were matched against `paper_raw.txt`: 25 exactly, 4 as words only (A-02, D-03, D-04, E-05) and 1 not found (C-02). The five were checked by hand and are verbatim apart from symbols, line-break hyphenation and the marked ellipsis in E-05. The quotations in I-1 and A-01 were also checked.

## 4. Consistency

No difference in verdict, severity or confidence between blocks, synthesis table and `claims.json` after the corrections; `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The Introduction itself says thermal mixing may give F* = 1 for trivial states and treats this as the open question; "uniquely" refers to long-lived states. | partly | answered with evidence (A-01, I-1): the criterion and Conclusions are not restricted to match | — |
| A-02 | The sentence is a premise about states as in Ref. [48], and the paper then tests it near zero energy. | yes | none; the premise is written for trivial states in general | — |
| C-03 | The claim is only that the F* = 1 curve fails inside the gap; the positive side shows it, position #2 agrees at 0 mV, and p. 3 already calls the negative side small. | partly | severity lowered, Major to Minor | p. 3: "Although at the negative polarity the deviation in absolute numbers is relatively small, the enhancement at the positive polarity is much larger"; Fig. 2c, 2e. The claim stands on the positive side; the 0 mV residual calls for an explanation, not a change of conclusion |
| E-01 | Two positions on #A, three junction resistances on #B, more in the Supplement. | yes | none (headline claim, narrowed) | — |
| E-02 | Conductance already shows the splitting, position #2 and defect #B agree, and the current is zeroed. | partly; the paper does not state the zeroing | answered with evidence; estimate corrected | — |
| E-03 | The reversal at #B is a strong control. | yes, D-03 and E-03 | none | — |
| E-05 | The data are in Supplement Sec. VII. | partly | severity lowered, Major to Minor | p. 4: "see Supplemental Material [50], Sec VII, for additional measurements". What is shown for #A and #B does not depend on these data; the gap is in the material reviewed |
| E-06 | A fixed instrumental bias cannot reverse sign at #B, and calibration gives F* = 1 outside the gap. | yes, E-06 | none; a systematic at #A is not excluded | — |
| F-01 | The claim is about flagging impostors, where only F* ≠ 1 is needed. | yes, F-01 | none | — |
| F-03 | "Ruling out" is already one-sided. | yes: trivial states with F* = 1 would pass, and error and linewidth conditions are not stated | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Current-offset estimate used the wrong zero-current level | about 20 pA, F* ≈ 1.1, assumptions restated | 03_scrutiny/group_E.md, 05_methods.md, 06_synthesis.md | E-02 | no |
| 2 | Residuals near 0 mV and −0.7 mV read too coarsely | new values | group_C.md, 06_synthesis.md | C-03 | no |
| 3 | C-03 rated Major | Minor | group_C.md, 06_synthesis.md | C-03 | no (severity) |
| 4 | E-05 rated Major | Minor; I-3 rests on E-01 and E-06 | group_E.md, 06_synthesis.md | E-05 | no (severity) |
| 5 | E-02 listed as blocked by C-03 although it does not fail only through it | line removed | group_E.md | E-02 | no |
| 6 | Paper's own caveat on thermal mixing not mentioned | added | group_A.md, 06_synthesis.md | A-01 | no |
| 7 | C-007 identifier was the preprint's for a journal reference | journal DOI | citations.json | B-02, D-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened; the sources were read as arXiv versions, and C-009 as an abstract.
