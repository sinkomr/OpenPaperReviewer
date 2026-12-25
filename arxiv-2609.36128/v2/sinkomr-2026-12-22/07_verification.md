# Verification log

Done in a fresh context: yes. Phase 7 was run by a separate agent that had the phase files and the review files, not the reasoning that produced them.
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Elliott et al. 1968, as used for the lineshape procedure (C-03, methods) | abstract | error | unsupported | statement about matrix-element weighting no longer attributed to it; marked as the review's own judgement. The source stays in use, and confirmed, for sidebands in RbMnF3 (E-01) |
| C-011 | Tanabe et al. 1965 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-012 | Eremenko et al. 1986 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-013 | Sell 1968 | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-003 to C-010 (9 sources), and C-002 for its remaining use.

Records: `verify_citations.py` matched 11 of 13 entries on the first run. C-004 "mismatch" was the preprint year (2012) against the journal year (2013); the identifier is now the journal DOI, confirmed on Crossref. C-011 failed with HTTP 429 and was confirmed by a direct Crossref query and on the re-run (where C-013, matched on the first run, hit the same rate limit). Titles it could not compare (C-005, C-006, C-007, C-010, MathML in the record) agree by hand. Crossref lists a correction notice dated 2025-02-25 for C-006; its content was not seen, and the review had said no notice was found.

Text checks: C-001 (scanned preprint, sidebands in MnF2, KMnF3, RbMnF3) and C-004 and C-008 against the downloaded text; C-003, C-002, C-005, C-006, C-007, C-009, C-010 against abstracts re-fetched in this phase.

## 2. Numbers

Values from plots were re-measured from the panel crops by pixel tracing.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-07 | 0.17 eV; 0.38 and 0.18 eV; 70 meV | same | 1.56-1.39; 1.77-1.39; 1.74-1.56; 1.46-1.39 | yes |
| B-05 | 1.56 eV | 1.56 eV | (1.46+1.66)/2 | yes |
| B-08 | difference zero near +135 meV; mirrored PL about 0.5 at +155, past +250 | +137; 0.5 to 0.9; 0.1 to 0.15 at +250 | Fig. 3c trace | yes |
| C-03 | at -150 meV data 0.5, model 0.15 | 0.50, 0.18 | Fig. 3c trace | yes |
| C-03 | at -120 meV model about 0.6 | about 0.45 (data about 0.9) | Fig. 3c trace | no, corrected |
| C-03 | misfit roughly a third | 0.30 to 0.34 | area of data above model / area of data, without and with a 0.05 baseline | yes |
| D-03 | data/line 0.74/0.88, 0.56/0.78, 0.46/0.66 | line 0.87, 0.76, 0.62 (±0.05) | Fig. 4b trace | within reading error; restated as 0.1 to 0.2 |
| D-03 | M(70 K)/M(0) = 0.93; fourth power 0.74 | 0.929; 0.744 | S = 5/2 Brillouin self-consistency, t = 70/166 | yes |
| D-01 | maximum 1.44 to 1.50 eV | 1.440 to 1.497 eV; weighted mean 1.427 to 1.492; standard deviation 0.064 to 0.080 eV | Fig. 4a trace, 15 K envelope and 300 K curve | yes (approximate) |
| D-06 | 0.81 meV, 0.5% | 0.81 meV, 0.54% | 2 x 57.9 ueV/T x 7 T; /150 meV | yes |
| D-08 | 4.8e3 W/cm2 | 4.8e3 | 150 uW / (pi x (1 um)^2) | yes |
| A-06 | 0.63 eV | 0.63 eV | 2.02-1.39 | yes |
| C-04, C-05 | 280 meV; 135 meV | same | 1.74-1.46; 3 x 45 | yes |

## 3. Quotations

All 41 claim texts were matched against `paper_raw.txt`: 40 exact, 1 (D-03) as words only. D-03 was checked by hand; a page number and line break split "equal-time", and the text is verbatim. The quoted phrases "cannot be excluded" (p.14) and the E-03 passage (p.3) were checked by hand.

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` agreed on the first run of `build_claims.py`. After the changes below `claims.json` was rebuilt from the blocks. Appendix B of the synthesis had garbled short references ("et al. or as listed"); rewritten.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | The rule is for an inversion-symmetric ion pair, or for band excitons only; comparison with other antiferromagnets is in Supplementary Section 8 | partly | answered: the sentence on p.3 and p.8 is general, and sidebands in RbMnF3 (C-001, C-002) stand against it. The PT symmetry of the cubic G-type perovskite is the review's own reasoning; inversion at the F site exchanges the sublattices | — |
| E-02 (Critical) | The dark state here is dark because of the altermagnetic spin splitting, unlike other antiferromagnets | yes | none: spin-forbidden Mn2+ excitons and their sidebands occur without altermagnetism, and the spin character is calculated, not observed | — |
| E-06 (Critical) | Exciton-magnon spectroscopy can still study altermagnets | yes | none: the claim is identification, which the counter-examples defeat | — |
| B-05 (Critical) | Mirror construction is a usual way to place a parent level; calculation predicts a dark state | yes | none: the pairing is what needs proof, and the calculated level is at 1.39 eV | — |
| B-07 (Critical) | Weight moves below the peak with the high edge unchanged; p.14 already allows a tail contribution | partly | answered: the caveat is stated on p.14, but the abstract and conclusions ignore it, so it is not capped at Minor | — |
| B-08 (Critical) | Above about +135 meV the difference spectrum is masked by the loss of the bright peak, so a mismatch there proves nothing; the rising sides overlap | no | verdict lowered, Contradicted to Unsupported; severity stays Critical (no narrower form establishes a mirror pair) | p.9, Fig. 3b: the difference turns negative into the bright-exciton loss, so the paper's data do not contradict the mirror shape; they cannot test it |
| B-09 (Critical) | Large shift, slope change at TN, unlike the 2.05 eV band | partly | answered: added to the block; these link intensity to magnetism, not to a radiative process | — |
| D-12 (Critical) | No saturation disfavours defects; the 2.05 eV band behaves differently | partly | answered: only a dilute saturable defect is disfavoured; Franck-Condon and dense defects remain | — |
| D-03 (Critical) | Spin-wave theory is valid at low T; curve and data both fall steeply and meet near 60-70 K; slope change at TN; neutron estimate in the supplement | no | verdict lowered, Contradicted to Partially Supported; severity lowered, Critical to Major; confidence High to Medium | Fig. 4b and inset: a common fall on heating is shown, so the claim survives in qualitative form |
| D-06 (Major) | p.11-12 already say higher fields are needed | no | severity lowered, Major to Minor | p.11-12: the limitation is stated; no other conclusion needs the field null to discriminate |
| D-11 (Major) | The sentence is a general account of Franck-Condon emission with references, not an exclusion test | no | verdict changed, Unsupported to Cannot Evaluate (references 52, 53 unread); severity lowered to Minor; Blocked-by removed | p.8-9: the sentence describes the F-C mechanism; the exclusion of F-C is judged separately in D-12, which stays Critical |
| A-07 (Major) | GW-BSE errors of 0.1-0.2 eV are normal; theory gives a dark state below the bright one | partly | verdict lowered, Contradicted to Partially Supported; severity stays Major; confidence High to Medium | p.6-7: calculated spin-forbidden exciton below the bright one, so agreement in kind holds |
| A-01 (Major) | The claim credits optics combined with calculations | yes | none: the dark exciton still rests on calculation alone, so "reveal" narrows to "predict" | — |
| C-03 (Major) | p.10 assigns extra features to higher-order magnons | no | severity kept: the text and caption still call the agreement excellent and quantitative | — |
| C-04 (Major) | Three-magnon energies match the shift | yes | none | — |
| D-01 (Major) | Fringes and overlapping humps move the maximum, not the band | no | kept, answered with evidence: the weighted mean also moves, by about 65 meV | — |
| D-09 (Major) | The paper's criterion for defects is an exponent much below 1 with saturation; neither is seen | partly | none: dense defects need not saturate | — |
| E-05 (Major) | The slope change at TN, absent in the 2.05 eV band, shows coupling | yes | none: a temperature correlation, not a direct or controllable coupling | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Mirror shapes called contradictory although the upper side is masked | Unsupported | group_B, synthesis | B-08 | yes |
| 2 | Temperature-law failure rated Contradicted and Critical although a narrower form stands | Partially Supported, Major | group_D, synthesis | D-03 | yes |
| 3 | Stated field limitation rated Major | Minor | group_D, synthesis | D-06 | no |
| 4 | General F-C statement judged as an exclusion test | Cannot Evaluate, Minor | group_D, synthesis | D-11 | yes |
| 5 | Qualitative theory agreement called Contradicted | Partially Supported | group_A, synthesis | A-07 | yes |
| 6 | Lineshape statement attributed to C-002 beyond its abstract | attribution removed | group_C, 05_methods, citations | C-03 | no |
| 7 | C-004 cited for magnon creation on the high-energy side; its wording says the reverse for annihilation and creation | cite it only for the cold sideband; creation follows from energy conservation | group_B, citations | B-07 | no |
| 8 | Model value at -120 meV | 0.6 to 0.45 | group_C | C-03 | no |
| 9 | D-03 line values | re-measured | group_D, synthesis | D-03 | no |
| 10 | Correction notice on C-006 missed | noted | ref_42, 01, citations, synthesis | — | no |
| 11 | Group counts and garbled source list | updated | group files, synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it did not support.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (Tanabe 1965; only that the paper cites it for the PT rule), C-012 (Eremenko 1986) and C-013 (Sell 1968) (only that the paper cites them for mirror symmetry, thermal growth and the intensity law). No verdict rests on any of them.
