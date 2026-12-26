# Verification log

Done in a fresh context: yes
Web access: yes (sources were checked against the arXiv copies downloaded in this run; records were looked up with `verify_citations.py`)

## 1. Sources

No source had result error or could not open.

Valid: C-001 to C-012 (12 sources). The record lookup matched all 12 (first author, year; titles that the script could not compare contain mathematical markup in the record). Every recorded quotation was found verbatim in the version read (C-001: in v1; v2 words the same result differently). The record lists notices for C-002 (Author Correction, text not retrieved) and C-004 (correction adding a funding acknowledgment), both already noted. All sources were read as arXiv versions; published versions were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 | Δω = 7.1 meV at 0.29, ±2.5 | 7.1; ±2.5 | 57.0 − 49.9; √(2.0² + 1.5²) | yes |
| D-07, I-4 | 300 K − 30 K "3-7 meV, not concentrated" | 2.9-7.1 over 0.22-0.35; 4.8-7.1 over 0.23-0.31, maximum at 0.29 | rerun of the digitization of Fig. 2(e) | range yes; wording corrected (correction 4) |
| D-05 | 49.9 at 0.29, 54.1 at 0.25 | same | same rerun | yes |
| D-09, I-4 | O K energies; dip "2-4 meV" | 53.3, 53.3, 53.3, 51.3, 49.4, 49.4, 51.3, 45.4, 45.4, 47.4, 47.4, 49.4; minimum 4-8 meV below 0.18-0.24 and 0.29 | marker positions in Fig. 3(a), 17.47 pt per 20 meV | dip no (correction 3) |
| D-10 | 0.28 at 0.18, 0.55 at 0.25, 0.67 at 0.27 | same | rerun, Fig. 3(b) upper | yes |
| D-09, I-4 | phonon width about 37 meV | 37.5 | 23.9 pt × 50 meV / 31.9 pt | yes |
| A-02 | elastic 43 meV (Cu), 34-38 meV (O) | 43; 34-38 | rerun, Figs. S2(a), S3 | yes |
| B-02, Topic 1 | ξ 13.6-17.1 Å | 13.6-17.1 Å | eight refits of Fig. 2(f); 1/(0.045 × 1.632 Å⁻¹) = 13.6 Å | yes |
| B-04 | O K HWHM 0.013-0.14; 0.040-0.049 from 0.13 | same | rerun of the O K refits | yes |
| D-02 | about 22 meV in Bi2212 | 22 | 58 − 36 [C-002] | yes |
| C-06 | averages 19% and 17% | 19.3, 16.7 | (2×26 + 6)/3; (2×22 + 6)/3 | yes |
| Fig. 2(e) note | 30 K energies 67-95 meV at small momentum | 72-95 meV below abs(H) = 0.18; 59-67 meV at 0.18-0.21 | same rerun | no (correction 5) |

## 3. Quotations

All 33 claim texts were matched with `build_claims.py` against the plain-text extraction: 29 exact, 2 as words only (D-04, D-09), 2 not found (A-01, B-06). All four were checked by hand and are verbatim; line, column and page breaks defeat the match. Locations were checked against the page images and text for the claims behind the findings.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. All 33 rows of Appendix A agree with it in tier, verdict, severity and confidence after correction.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | An underdoped inner plane with its own order would show its own wavevector (about 0.3); only 0.25 appears, so the layers are locked; interlayer hopping is shown by the plasmon gap; "coherent" means one periodicity | partly | answered with evidence; stays Unsupported, Critical | — (no detection limit; an inner plane with no order gives the same result; outer overdoped planes alone would give 0.25, C-003) |
| C-02 | Both edges show one peak, energy-resolved, with no bump at 0.33; the wording is "indicating" | yes | none | — |
| C-04 | The wording is "suggest", and hopping within the trilayer exists | yes | none; hopping is not evidence of locking | — |
| C-05 | p. 4 rests the expectation on the Bi2212 doping trend [21] | no: the review said no basis was given | verdict raised from Unsupported to Partially Supported; severity Major to Minor | p. 4, "the wavevector and the shorter correlation length ... is analogous to ... Bi2212 [21]". The conditional expectation holds by analogy; what it cannot do (show locking) is carried by C-03 |
| D-03 | Intensity is visible in both maps; superconductivity suppresses the continuum (p. 3); the Cu fit has a background for a weak continuum | partly | block and I-3 now mention the background; stays Major | — |
| D-04 | The two maps visibly differ, and the same contrast is reported in LSCO | yes | none | — |
| D-06 | "approximately"; the map shows brightening near 0.29 | yes | none | — |
| D-07 | The difference is largest at 0.29; the mechanism is established in Bi2212 | partly | wording of the 300 K comparison corrected; stays Major | — |
| D-08 | The phonon peaks at each H are plotted in Fig. S2(b) | yes (no intensity against H, no reference curve) | none | — |
| D-09 | The fitted minimum is 4-8 meV below most neighbours, well above the plotted errors | no: the review understated the dip | severity Major to Minor; verdict unchanged | Fig. 3(a), Fig. S3: the fitted minimum at 0.25-0.26 and its contrast with 0.29 stand as written; the single-peak model and energy grid call for a caveat |
| D-10 | The O K weight more than doubles, and 0.27 is "near" qCDW | yes; the Cu L3 side of the contrast is still not plotted | none | — |
| D-11 | Fitted minima and raw maps differ | yes (Partially Supported) | none | — |
| E-01 | The paper says the "detailed nature" is unexplored; the earlier work is an unreviewed preprint without energy resolution or phonons | no | verdict Contradicted to Partially Supported; severity Major to Minor | p. 1, "detailed nature", and pp. 1-2, the energy-resolved fluctuation and phonon study. No conclusion of the paper claims priority for the wavevector; the disagreement with 0.33 bears on C-02, where it is already counted |
| E-03 | LSCO, Bi2201 and Bi2223 all show edge differences | yes | none; three families do not show universality | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said no reason or reference supports the correlation-length expectation; the paper rests it on [21] | Block and I-1 rewritten | 03_scrutiny/group_C.md, 06_synthesis.md, ref_21.md | C-05 | yes: Partially Supported, Minor |
| 2 | E-01 "Contradicted" ignored the qualifier "detailed" | Verdict and severity lowered; I-7 moved to Section 4 | group_E.md, 06_synthesis.md, ref_uncited_Smit.md | E-01 | yes: Partially Supported, Minor |
| 3 | O K dip given as 2-4 meV | 4-8 meV below most neighbours; block, summary and I-4 rewritten | group_D.md, 06_synthesis.md | D-09 | severity Major to Minor |
| 4 | 300 K − 30 K difference described as not peaked | States the 7.1 meV maximum at 0.29 and that it is within errors of its neighbours | group_D.md, 06_synthesis.md | D-07 | no |
| 5 | "67-95 meV" and "above abs(H) = 0.18" | 72-95 meV below abs(H) = 0.18 | 00_extraction.md, 05_methods.md, 06_synthesis.md | none | no |
| 6 | Fit model described without the Cu L3 continuum background | Background mentioned | group_D.md, 05_methods.md, 06_synthesis.md | D-03 | no |
| 7 | E-02 leaned on recollection and on a search result not opened | Replaced by what C-001 says about Hg1223 | group_E.md, citations.json | E-02 | no |
| 8 | A calibration standard named without a citation entry; "et al. et al." in Appendix B | Removed | 01_checklist_and_references.md, 06_synthesis.md | none | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining use of the corrected statements outside this log.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the listed sources. The text of the Author Correction to C-002 was not retrieved. The paper's reference list was only partly record-checked (see Appendix C of the synthesis).
