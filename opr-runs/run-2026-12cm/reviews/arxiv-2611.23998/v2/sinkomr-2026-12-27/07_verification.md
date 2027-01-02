# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened at the level recorded. `citations.json` holds them all.

Valid: C-001 to C-012 (12 sources). Records looked up with `verify_citations.py`: 11 matched; C-006 was flagged only because its reference text gave no year, which was added. Quotations were matched mechanically against the copies downloaded in this run (C-003 and C-007 by eye, symbols defeating the match). The statements resting on C-001, C-002, C-003, C-004 and C-006 were checked against the text of the copies. C-005 and C-007 to C-012 are abstract-level, as recorded; no publisher full text was retried.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06, I-3 peaks | −0.026 predicted, −0.045 measured | −0.026, −0.045 | independent digitization of the native Fig. 3 image; S(t) − S(t − 0.87 ps) | yes |
| D-06, I-3 area | about −60 % of single | −58 % | integral −0.9 to 11.5 ps: −0.071 / 0.123 | yes |
| D-06 fit | b twice a | b/a = 1.7–1.9 | least squares: (0.78, 1.47) at τ = 0.87 ps; (0.93, 1.59) with τ = 0.73 ps free | approximately; restated |
| B-06 maximum | 5.3 ps | 5.3 ps | Fig. 2(e) at ε = 0 | yes |
| B-06 four valleys | 3/4 | 3/4 | out rate 3w; polarization decays at 4w | yes |
| B-06 thermal average | 1.8 ps, 1.4 ps | 1.78, 1.34 ps | rate averaged over √ε·exp(−ε/kT), 300 K, mean energy 39 meV | yes |
| E-02 delivered energy | 150 fJ/µm2 | 150 fJ/µm2 | 15e-6 J / 1e8 µm2 | yes |
| E-01 order of magnitude | 1 aJ/µm3 | 0.94 aJ/µm3 | Drude, assumed values as in the block | yes |
| E-02 carrier preparation (added) | — | 1.1 fJ/µm3 | 1e4 µm^-3 (assumed) × 0.69 eV | added |
| E-03 dot density (added) | — | 1.1e5 aJ/µm3 | 1 fJ / 9e-6 µm3 | added |
| C-03 | 0.013 | 0.0124 | 0.46 × 0.04 × 3900/5800 | yes |
| A-03 | 5.2, 19.4 | 5.16, 19.39 | mass ratios | yes |
| Topic 2 echo | 2.7 ps | 2.67 ps | 2 × 4.0 × 100 µm / c | yes |

## 3. Quotations

All 43 claim texts were compared with the paper's text by `build_claims.py`: 36 exact, 5 as words only (B-05, D-07, E-01, E-03, E-05), 2 not found by the program (A-05, B-09, broken by page breaks). All seven were checked by hand and are in the paper at the stated places.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | The sentence concerns saturation at large excess energy (within 5.3 ps); parameters are uncertain; the Monte Carlo gives longer times than the thermal estimate | no | answered with evidence: the curve stays below the 6.4 and 10.3 ps points, which lie below the thermal mean energy; estimate marked uncertain | — |
| B-07 | Theory, MIR data and the Si study make the assignment consistent | partly | answered; no Ge control in the main text | — |
| B-08 | MIR-driven electrons are hot, so 4 ps need not contradict 10 ps | no | answered: equivalence rests on equal times only; wording "thermalized carriers" corrected | — |
| C-05 | Same geometry as the THz experiment; long component dominates a DC signal; offsets subtracted | partly | answered with evidence; no zero-bias or bias-reversal control | — |
| D-06 | Equal and opposite peaks and a large reversed tail show reversal directly; a stronger second pulse is what complete reversal needs | no | answered; heading and text now say that a second pulse about twice as strong would leave the claim standing with a wrong label; verdict and severity kept because the paper gives neither that setting nor the control | — |
| E-02 | Deposited energy is what matters for heat; transmitted light heats nothing | no | answered: carrier preparation is not counted | — |
| E-03 | The paper gives the dot size, so the energies convert, and the contrast is about five orders | no | verdict raised from Unsupported to Partially Supported; severity lowered to Minor | p. 7 gives 1 fJ per bit and the 30×30×10 nm3 dot, hence 1.1e5 aJ/µm3 against 1 aJ/µm3; no abstract or conclusion statement depends on more than that |
| E-04 | A hedged outlook ("promises", "may") | no | severity lowered to Minor | p. 7, "may far exceed"; the conclusion on p. 7 rests on lifetime, readout and switching, not on this comparison |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 called the two energies incomparable although the paper's numbers convert | conversion shown; Partially Supported, Minor | group_E, synthesis | E-03 | yes |
| 2 | E-04 rated Major for a hedged outlook | Minor | group_E, synthesis | E-04 | severity only |
| 3 | D-06 did not say which way the discrepancy runs or that an unequal second pulse would leave the claim standing | restated, fit range given | group_D, synthesis | D-06 | no |
| 4 | MIR-driven electrons described as thermalized | described as pre-relaxed, then driven | group_B, synthesis | B-08, B-10 | no |
| 5 | Wafer said to transmit almost all of the light (reflection ignored) | only a very small part is absorbed | group_E | E-02 | no |
| 6 | Authors' replies and the uncertainty of the thermal estimate missing | added | group_B, C, D, E, synthesis | B-06, B-07, B-08, C-05, D-06, E-02 | no |
| 7 | Ge hole-only geometry said to be not reported, without "in the main text" | qualified | synthesis | B-07 | no |
| 8 | C-006 reference text had no year | year added | citations.json | A-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all (every cited source opened at full-text or abstract level and confirmed; C-005 and C-007 to C-012 are abstract only).
Sources still unverified and the statements that rest on them: none of the 12 entries is marked unverified, but several are abstract-level and the published full texts of [12], [30] and [56] were not opened (A-01, A-04, B-09 Cannot Evaluate; E-03 does not rest on the 1 fJ figure being in [56], only on the paper's statement of it); the spintronics references [49]–[55], the Sasaki-effect references and [23] were not opened.
