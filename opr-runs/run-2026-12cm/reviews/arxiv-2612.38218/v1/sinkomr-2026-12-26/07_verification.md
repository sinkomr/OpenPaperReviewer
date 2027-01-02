# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records were looked up with `verify_citations.py` (12 of 12 match). Downloaded preprint texts were used to check quotations and the statements attached to them.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Zhang C. et al., Natl. Sci. Rev. 9, nwab208 (ref 4) | full_text | error | unsupported: the review said the source favours or reads the nonlinearity as freeze-out. It reads the longitudinal nonlinearity as a density wave and invokes freeze-out for the high-field Hall nonlinearity and insulating state | description corrected; A-03 kept at Partially Supported (other compound; contrary ZrTe5 work omitted) |
| C-014 | Yafet, Keyes and Adams (ref 20) | none | could not open | — | stays unverified; the reference note had a wrong DOI (…90019-3, corrected to …90020-8) |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources). All were read as arXiv preprints.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06 | 0.19–0.63 meV at 9 T; 0.007–0.025 meV at 1 T; factor 4–50 | same; 4.2–47 | E_onset (181 and 7 V/m, re-read from Fig. 2e) × 1.06 and 3.5 µm; gaps 2.67 and 0.33 meV | yes |
| C-06 | hydrogenic binding 0.5–1.7 µeV | 0.51–1.70 µeV | 13.6 eV × 0.006 or 0.02 / 400² | yes |
| C-06 | variational 0.015–0.07 meV | 0.015–0.069 meV | reviewer's script rerun | yes |
| B-08 | onset-to-gap ratio about 0.2 to 0.68 | 0.22 to 0.68 | values re-read from Fig. 2e | yes |
| E-05 | −45 % and +33 % | −45 %, +33 % | 2.38→1.30; 1.46→1.94 (Fig. 4b) | yes |
| E-04 | curves miss 28 K points by factors of 4–5 | about 4 to 5.4 | B2 0.025/0.0046; B3 0.014/0.0033 (Fig. 4a) | yes |
| D-06 | extrema periodic in neither 1/B nor B | yes | 1/B steps 1.22, 0.14, 0.042; B steps 4.1, 9.2, 20 | yes |
| D-06 | positions move by up to about four between 2 and 24 K | 3.7 (B2) | 11.7/3.2 (Fig. 3e); nearly constant 3.4–10 K, which the review did not say | yes, incomplete |
| C-05 | 1.06 and 3.53 µm | same | 0.0529 nm × 400 / 0.02, 0.006 | yes |
| C-03 | crossing field about 4 T | 3.8 T | 6 meV / (27 × 0.0579 meV/T) | yes |
| B-05 | 2.4 K (9 T), 3.9 K (3 T) at 20 µW | 2.4 K, 3.9 K | script rerun on the figures | yes |
| E-01 | masses 0.07, 0.19, 0.45 | 0.068, 0.189, 0.451 | script rerun | yes |
| F-03, synthesis §4 | resistance at most tens of ohms | about 130 Ω | Fig. 3a, 55 T, 2 K | no; corrected |

## 3. Quotations

All 43 claim texts were matched against the paper text: 34 exact, 3 as words only (B-07, D-02, D-04), 6 not found (A-03, B-03, C-05, E-03, E-08, F-02). With symbols, line breaks and page numbers removed, A-03, B-03, E-08 and F-02 match. C-05 and E-03 differ only in typeset symbols that the extraction loses. D-02 joins two parts of one sentence with an ellipsis. Source quotations for C-001 and C-009 are not found mechanically because the preprints are two-column; both were read in the extracted text.

## 4. Consistency

No claim differed between its scrutiny block, the synthesis table and `claims.json` after `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | The claim says "suggests" and "candidate"; nonlinearity plus a field-dependent gap is the usual transport evidence | yes, in C-04 (nothing favours it over freeze-out) | none | — |
| F-01 | Only a candidate phase is claimed | yes, in F-01 | none | — |
| D-07 | Fig. 3d shows the 20 K pattern replaced by a different one on cooling | yes: a change of pattern identifies neither an excitonic phase nor a new mechanism; the bare directional difference is D-06 | none | — |
| E-07 | The amplitude falls in activated fashion, as ref 32 predicts well below the gap; Fig. 4b gives gaps of the same order | partly; the review misstated ref 32 on this | answered with evidence and corrected; verdict kept (no periodicity in 1/B, no model, E-05 and E-06 fail) | — |
| B-03 | Fig. S2 gives more detail | yes | none | — |
| B-08 | "Coincident field dependence" means both rise together, not proportionality | yes, but rated above its effect | severity lowered, Major to Minor | p. 5 and Fig. 2e: both quantities rise monotonically from 0.5 to 9 T; that is all the link between nonlinearity and gap uses, with the shared temperature range of Fig. 2f. The energy-scale argument is judged separately in C-06 |
| C-06 | The paper calls it a rough estimate, the exciton being anisotropic in field (p. 6) | now stated in I-4 | none: the shortfall is still at least a factor of 4, and confinement in field would reduce e E a further | — |
| D-04 | "Sudden" describes the steady-field data of Fig. 3d and the rapid growth below 20 K | yes (3d supports part) | none: Fig. 4a shows smooth growth from 28 K | — |
| D-05 | Fig. 3d already reproduces the pulsed data in another crystal | no | severity lowered, Major to Minor | Fig. 3d and its caption (p. 17): W079 in steady field shows extrema near those of W111 (Fig. 3e) at 7–10 K, so reproducibility of the features stands without Fig. S7. The low-temperature amplitude fall is judged in E-02 |
| D-06 | Raw curves (Fig. 3a, b) show the difference without any analysis | yes | none: the difference is accepted; "quantum oscillations" is what is narrowed | — |
| E-02 | The fall on cooling is plain in Fig. 4a and activated curves follow it | partly; heating was wrongly offered as a cause of the fall | answered and corrected; verdict and severity kept (one sample, competing spin-split form not tested) | — |
| E-05 | "Comparable" means the same order of magnitude, which holds | yes | none: "same origin" does not follow from opposite field trends | — |
| E-06 | Fig. 4c sketches only B3, B4 and above, where the gap has a maximum near B3 and a minimum not far from B4 | yes | none: the text names B2 to B4 and the gap has no feature at B2 | — |
| F-02 | "Further evidence" is modest wording | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref 4 misdescribed as favouring freeze-out | density wave and freeze-out both stated | group_A, group_B, group_C, ref_4, synthesis | A-03, B-05, C-04 | no |
| 2 | Excitation heating listed as a possible cause of the amplitude downturn; a monotonic temperature offset cannot create non-monotonicity | removed as a cause; kept as a possible bias on fitted gaps | group_E, methods, synthesis I-5 | E-02 | no |
| 3 | Ref 32 said to allow suppression only near T comparable to the gap; its low-temperature asymptote is activated suppression well below the gap | restated, noting it favours the authors on the trend | group_E | E-07 | no |
| 4 | Resistance said to be at most tens of ohms | about 130 Ω (Fig. 3a) | group_F, synthesis | F-03 | no |
| 5 | Marker drift in Fig. 3e described without saying positions are nearly fixed from 3.4 to 10 K; "present above 20 K" without saying flat at 28 K | qualified | group_D, synthesis | D-04, D-06 | no |
| 6 | Severity of B-08 and D-05 too high | Major to Minor | group_B, group_D, synthesis (I-4, I-5, §4, Appendix A) | B-08, D-05 | severity only |
| 7 | Wrong DOI for ref 20 | corrected | ref_20, citations.json | C-05 | no |
| 8 | Galeski result not said to be on other crystals | qualified | synthesis I-1 | C-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its erroneous sense.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (ref 20), only the remark that the reviewer's variational estimate treats the same problem; no verdict or number rests on it. Refs 27 and 28 and the correction notices on refs 17 and 26 were not opened; no statement about their content is made.
