# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review files, not the reasoning that produced them)
Web access: yes

Method note. Mechanical checks first: `verify_citations.py` on `citations.json` (20 records match, 1 has no identifier: Boyd's book; for C-001, C-004 and C-005 the DOI is the identifier, because the arXiv record carries the preprint year, 2018 or 2024, and mismatches the published year), then `build_claims.py` with the paper text (28 of 28 claim texts found exactly, 0 problems). The sources were then opened (copies of the arXiv texts of Refs 11, 14, 16, 19 and the open-access page of Ref. 4). The numbers were recomputed with my own code (stray field of a thin magnetized layer by direct summation of point dipoles over the layer, checked against the analytic on-axis field of a uniform disc, 2.2097e-6 T from both for 1 mT, d = 0.5 um, z = 40 um; Fig. S9.1 re-digitized from the 300 dpi crop with a pixel centroid search, axes calibrated from the tick marks; Fig. 4b re-measured from the crop).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Juraschek and Spaldin, Phys. Rev. Mater. 3, 064405 (2019) (arXiv:1812.05379 read) | full_text | valid, with corrections to how it is quoted | other | Two phrases quoted from it were not verbatim ("of the order 10-4 microB", now "in the order of 10−4 µB per unit cell"; "of the order 10-3", now "to reach the order of 10−3 µB per unit cell"); 2.9 mu_N is 1.6e-3 microB, not 1.5e-3. Patched in place; no verdict depends on it. Status corrected. |
| C-002 | Basini et al., Nature 628, 534 (2024) | full_text | valid, with a correction | other | 04_references/ref_4.md gave Ref. 4 a "20 % displacement", taken from Ref. 11's table, which lists 21 % for the 1.7 THz soft mode of low-temperature tetragonal SrTiO3; Ref. 4 states no percentage (it works at 2.7 THz, 300 K). Statement removed. Status corrected. |

Valid: C-003, C-004, C-005 (3 sources; each supports the possibility or the method it is cited for, and not a magnitude in 6H-SiC; abstracts read, quotations taken from the abstracts; the passages of Ref. 14 and Ref. 16 that the review quotes in 03_scrutiny/group_C.md ("hidden to the outside world", "the much larger non-Maxwellian field", "challenged the conventional understanding", "orders of magnitude larger than theoretical expectations") were found verbatim in the arXiv texts).

Checked against the source in Phase 7, with these results:
- Ref. 11 Table I, wurtzite SiC: nu0 = 23.7 THz, Z = 1.3, d/d0 = 6 %, N = 20, mu_ph = 0.15 mu_N, M = 2.9 mu_N: as the review states. Table II, SrTiO3 1.7 THz: Z = 2.5, 21 %, N = 74, M = 7.2 mu_N: as stated. Excitation model: E0 = 15 MV/cm at 20 THz, scaled with the square of the frequency, pulse of 2.5 periods: as stated (21 MV/cm and 105 fs at 23.7 THz).
- Ref. 4: "approximately four orders of magnitude larger than the theoretical one, 10−1 μB versus 10−2 μN per unit cell"; Verdet constant measured in transmission, Kerr rotation in reflection, B = mu0 M: as stated.
- Ref. 19 (C-004): the preprint reports 75 um GaP, wedge of about 1.5 degrees, a ~0.2 mT step, time resolution better than ~1 ps "at the expense of a smaller signal": as stated. Not shown: sensitivity at the microtesla level.

Unverified (cited in the review, not opened): C-006 to C-021 (the paper's Refs 1-3, 5-10, 12, 13, 15, 17, 18, 20, 21), records only; Ref. 17 (Boyd) not even located. The review relies on them for C-05 and for the passing mentions in B-04, F-01 (Ref. 6) and F-06 (Ref. 18), none of which carries a Critical or Major finding or the Contradicted verdict. The Ref. 6 and Ref. 18 mentions were added to the table; before this phase no outside source beyond C-001 to C-005 had an entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, E-01 (Gaussian) | 0.47 microtesla per mT | 0.46 | Thin-layer dipole sum, layer d = 0.5 um at the pumped face; detector averaged over 60 um starting 35 + 5 = 40 um above the layer; probe a Gaussian spot of 1/e2 diameter 40 um on axis; M(r) = M0 exp(-2 r^2/w^2), w = 40 um | yes |
| I-1, E-01 (uniform disc) | 0.87 | 0.86 | same, M uniform for r < 40 um | yes |
| E-01 (reading of S8) | not given | 0.92 | same, w = 80 um (the reading "width equal to the pump beam diameter" as a 1/e2 radius): above the uniform disc | new: the factor 1.9 between Fig. 5b (0.78 per mT: 1 mT at 0.8 microtesla; 300 mT at about 230 microtesla in Fig. S8.3) and S8.2 (0.8 microtesla at 2 mT, 0.4 per mT) is reproduced by profile (0.86 vs 0.46) but not uniquely; S8.2 also contains retardation (peak delayed 0.5 ps, negative lobe). E-01 text amended: the bound of 1 mT holds only if Fig. 5b is the detector response. |
| E-02 | 1.7 mT (Gaussian), 0.9 mT (uniform) | 0.8/0.46 = 1.7 mT; 0.8/0.86 = 0.93 mT; Fig. 5b: 0.8/0.78 = 1.03 mT | band / sensitivity | yes |
| D-02 gaps | 0.93, 0.66, 0.48, 0.27 microtesla at 2 mT, gaps 5, 15, 25, 45 um | 0.92, 0.65, 0.47, 0.27 | Gaussian w = 40 um, gap + 35 um to the layer | yes |
| E-02 range | 1 to 4 mT | 0.8/(0.47/2) = 3.4 mT (gap 25 um, Gaussian); 5.9 mT at 45 um | band / sensitivity | yes; the upper end needs a gap of 25 um or more |
| D-02, A-03 GaP length | 44 um per pass | 10.5 nrad/uT / (120 rad/T/m x 1 uT) = 87.5 um double pass = 43.75 um per pass; nominal 120 x 2 x 60 um = 14.4 nrad/uT | | yes |
| A-03 slope | 10.5 nrad/uT | 115 urad / 11 mT = 10.45 nrad/uT (Fig. S7.1 page image, last point about 115 urad) | | yes |
| A-03 "agrees with the Fig. 4b axis" | agrees | no | In the 300 dpi crop of Fig. 4b the logarithmic part of the right axis sits 14.2 to 14.5 times the left axis (10^3 nrad tick 14 px above 10^2 uT; 10^2 nrad tick 14.5 px above 10^1 uT; decade 92 px) = 14.4 nrad/uT, the nominal value, not 10.5 | **no**: corrected in A-03, D-01, E-02, synthesis (an unexplained 37 % between the figure's scale and the calibration) |
| D-01 band in rotation | "about 11 nrad at 10.5 nrad per microtesla" | 0.8 x 10.5 = 8.4 nrad (11 to 12 at 14.4) | | **no**: corrected |
| D-01 / A-04 error bars | +/-0.4 microtesla, 4 to 5 nrad | +/-0.25 to 0.3 microtesla, 3 to 4 nrad | Error-bar half-length 30.7 px (16 bars, all 30.5 to 31 except one overlapped by the frame); axis zero at 622 px, band edge at 519.5 px (102.5 px), 10^0 tick at 510.5 px (111.5 px): bars 0.27 to 0.30 of the band edge, i.e. the band is about 3.3 sigma; scatter of the 16 points 0.26 microtesla rms (28.7 px); right axis linear part 9 px/nrad: bars 3.4 nrad | **no**: corrected (band is 2 to 3 sigma, not 2); the symlog mapping is not stated, so the reading carries an uncertainty of about 20 % |
| D-01 largest point | +0.55 microtesla, 1.3 sigma | +0.52 to 0.60 microtesla (y = 555 px), about 2 sigma of its own bar | | partly: corrected |
| A-04 shot noise | 2.3e-9 rad, 3.3e-9 rad | 1/(2 sqrt(7e8 x 2000 x 32400)) = 2.35e-9; x sqrt 2 = 3.32e-9 | | yes (equals the paper's 2.35e-9 and 3.3e-9) |
| B-06 F_sat | 23 mJ/cm2 (15 to 35), rms 0.24; at 6.17 rms 0.56, A = 3.7 | Best fit A F/(F + F_sat) to my 11 digitized points: F_sat = 26 mJ/cm2, A = 5.3 urad, rms 0.29 urad; F_sat within 20 % of the best rms: 16 to 43; at 6.17: A = 3.67 urad, rms 0.65 urad. Points (F, urad): (3.2, 0.19), (5.4, 0.57), (9.9, 1.29), (17.7, 2.61), (26.3, 2.89), (35.7, 3.0), (44, 3.48), (53.2, 3.34), (70.8, 3.48), (79.6, 4.34), (88.8, 4.02) | The fitted result agrees; the review's reading of the drawn curve did not: the grey curve extracted pixel by pixel fits a saturation law with F_sat = 24 mJ/cm2, A = 5.2 urad (rms 0.03), passing through 0.9 at 5, 1.5 at 10 and 2.2 at 18 mJ/cm2 (the 2.6 at 18 is a data point). At 6.17 the curve would be off by rms 0.47 urad | partly: F_sat range changed to about 25 (16 to 43); the 2.6 urad "on the curve" corrected; "half of the high-fluence value" at 10 mJ/cm2 corrected to about a third (1.3 to 1.5 of 4 to 5). The Contradicted verdict stands |
| B-06 (alternative reading) | not considered | at 10 mJ/cm2 the curve is 1.5 urad against a linear extrapolation of 5.2/24 x 10 = 2.2: 30 % below | If "saturation fluence threshold" means the onset of sublinear growth, the caption holds; the paper defines F_sat as the parameter of its law (S9). Noted in B-06; verdict kept (confidence Medium) | |
| F-04 conversion | 2.9 mu_N per cell = 353 A/m = 0.44 mT | 2.9 x 5.0508e-27 J/T / 4.15e-29 m3 = 352.9 A/m; mu0 M = 4 pi e-7 x 352.9 = 0.4435 mT | volume of the wurtzite cell (4 atoms) = (sqrt 3 / 2) a^2 c = 0.866 x 3.08^2 x 5.05 = 41.5 A^3 | yes |
| F-04 | 1e-4 microB per cell = 9 microtesla | 9.4 microtesla for the 6H cell (124 A^3); 28 microtesla for the 4-atom wurtzite cell (41.5 A^3) | | partly: the review used the 6H volume for this one and the wurtzite volume for 2.9 mu_N; both now given, ratio to the bound 35 to 400 |
| F-04 / F-05 | 2.9 mu_N = 1.5e-3 microB | 2.9 x 5.446e-4 = 1.58e-3 microB | mu_N/mu_B = m_e/m_p = 1/1836 | no: 1.6e-3, corrected |
| F-04 scaling | between about 0.01 and 1 mT at this drive | M proportional to N proportional to (E tau)^2: 0.443 mT x (3.76/21.06)^2 = 0.014 mT; x (7.52/21.06)^2 = 0.056 mT at the same pulse length; x 25 for the 500 fs against 100 fs pulse (amplitude proportional to duration, undamped) = 0.35 to 1.4 mT | | yes (0.014 to 1.4 mT; the range is a bounding estimate, as stated) |
| F-04 narrower form | not stated | 1000 x (0.014 to 1.4 mT) = 14 mT to 1.4 T, above a bound of at most 4 mT: an enhancement of 1000 is excluded over the whole range; 100 x 0.014 = 1.4 mT is not | | added to F-04 |
| E-03 | 300, at least 70 | 300 x 0.78 = 234 microtesla, 234/0.8 = 293; divided by the factor of 4 of E-02 = 73 | | yes |
| E-04 | 2.0 and 0.65 | thickness 0.25 : 0.5 : 0.75 gives bound factors 2.0 and 0.67; the crop of Fig. S8.3 gives 0.35 to 0.37, 0.70 to 0.75, 1.08 to 1.15 microtesla | | yes |
| E-05 | 300, 175, 75; holds up to 3 mT | 0.3/1e-3 = 300; /1.7e-3 = 176; /4e-3 = 75; 0.3/100 = 3 mT | | yes |
| B-03 | 0.3 T; 0.16 T | 3.0e-6 / (19 x 0.526e-6) = 0.3 T; 3.0e-6 / (19 x 1.0e-6) = 0.158 T | | yes |
| B-04 | 3.9 microtesla; 2 | 1.3e-5 x 0.3 = 3.9e-6; x 0.16 = 2.1e-6 | | yes |
| B-05 | 3.8 and 7.5 MV/cm; 5 MV/cm at about 18 mJ/cm2 | I = 0.939 F/tau = 1.88e14 W/m2 at 10 mJ/cm2, 500 fs; E = sqrt(2I/(c eps0)) = 3.76 MV/cm; 7.52 at 40; 10 x (5/3.76)^2 = 17.7 mJ/cm2 | | yes |
| B-01, B-02 | 3.0 (3b); 4.7 and even part -7.7 at -0.2 ps (S5.1) | Crops re-read: Fig. 3b peak 2.98 at 0 ps; Fig. S5.1: (sigma-, sigma+) = (-3.0, -12.2) at -0.2 ps: odd (a - b)/2 = 4.6, even (a + b)/2 = -7.6; at +0.2 ps (6.7, 2.4): odd 2.15, even 4.55 | | yes |

The Fig. 4b readings are the only new disagreements with the review that touch the text of a Major finding (I-1: "about 2 sigma"): the amendment is to "2 to 3 sigma" and an added note that the sensitivity behind the figure's microtesla scale (10.5 or 14.4) is unsettled; neither changes the range of the bound, the severity or the verdicts.

## 3. Quotations

All 28 claim texts match the paper text exactly (`build_claims.py`: 28 exact, 0 as words only, 0 not found). Locations checked by hand for the claims behind Major findings and the Contradicted verdict: D-02 (p. 8; S8, p. 29), E-01 (p. 8; S8, p. 29), E-02 (p. 9), F-01 (title), F-04 (p. 9), B-06 (Fig. 3 caption, p. 6): all correct.

A second program compared all 159 strings in double quotes in the review files with the paper text. Not verbatim and corrected: "similar to previous work" (the paper: "similar to what was reported in previous work"; registry note, B-05 heading and strongest reading, synthesis Appendix A); the two Ref. 11 phrases (see 1). Not matched and left: fragments produced by adjacent quotation marks, ASCII transliterations (microT for µT, mu_N), quotations from outside sources (checked by hand, see 1), the wording the synthesis proposes for a narrower title ("in 6H-SiC, at this mode and drive, the magnetization is well below 0.3 T") and the log lines in prompt.md.

## 4. Consistency

Verdict, severity and confidence of the 28 claims agree between the scrutiny blocks, the synthesis Appendix A and `claims.json` (compared row by row after the repairs: 0 differences; the headline set is B-03, B-04, D-01, E-02, F-01, F-02, F-03, and the table of Section 9 uses the same set). Bookkeeping error found: the Group F summary counted 7 claims (2 Supported, 4 Partially Supported, 1 Unsupported) for 6 claims; it now reads 2, 4, 0 after the F-04 change in 5. No other count or table differed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (geometry, I-1) | The device is described (S6.1) and Fig. S6.1a shows the wedge resting on the SiC at its thin edge; the probe was surely set where the gap is smallest, so 5 um is the right order. | Partly (the review allowed that the probe may sit near the thin edge) | Answered with evidence: kept at Unsupported, Major; the answer now says that the micrograph supports a small gap at the edge but has no scale and no probe position, and that 1.5 degrees gives 26 um per mm, so 5 um holds only within 0.2 mm of the contact edge | S6.1 and Fig. S6.1a, p. 26: no probe position, no measured gap; S8 states 5 um as an assumption |
| E-01 (profile, I-1) | S8 says "Gaussian", the main text says "homogeneous"; both are descriptions of the same simulation, and S8 states that the penetration depth changes the bound by at most 2 and "leaves the conclusions of our manuscript unchanged". | Yes in part (E-03, E-05 keep the qualitative conclusion); the unique attribution of the factor 1.9 to the profile was too strong | Answered with evidence: amended to say that a wide Gaussian reading gives 0.92, that S8.2 contains retardation, and that 1 mT holds only if Fig. 5b is the detector response; verdict and severity kept (Partially Supported, Major) | S8, p. 29 (Gaussian, width equal to the pump beam diameter) against p. 8 and Fig. 5a (homogeneous disk); Fig. 5b against Fig. S8.2 (0.78 against 0.4 microtesla per mT) |
| E-02 (bound, I-1; headline) | The caption itself says "approximately ±1 mT", and a factor of 2 to 4 does not matter next to 0.3 T. | Yes (E-03, E-05, F-02: the qualitative result is supported and the number is given a range) | None needed; severity Major by the headline rule (a narrower form stands: about 2 mT, range 1 to 4) | Fig. 5 caption, p. 10 ("approximately ±1 mT") limits the claim to "approximately", but the abstract and Discussion state "< 0.001 T" and "< 1 mT" without it |
| F-01 (title, I-2; headline) | The abstract limits the statement to SiC ("the magnetization in SiC is negligibly small") and the Introduction says 6H-SiC is "expected to generate a magnetization"; the title is a summary. | Not in the original; answered now | Answered with evidence: added to F-01 that the abstract confines the number to SiC and the generalization is in the title and the Discussion; verdict and severity kept (Partially Supported, Major: a narrower form stands) | Abstract, p. 1 and p. 3 (the choice of 6H-SiC); but the title and "in an insulator" (p. 9) are not restricted |
| F-04 (theory, I-3) | The "original theoretical estimates" are the small values of the Introduction ("~10-4 µB", p. 2), set against "four orders of magnitude larger" (Ref. 4); a bound far below the Ref. 4-style value is consistent with them and rules out the enhancement. | Partly (the review allowed "consistency") | **Verdict lowered** from Unsupported to Partially Supported; severity kept Major (a conclusion of the Discussion has to be narrowed from "validating" to "consistent with, and excluding a 1000-fold enhancement of", which is more than a caveat). The narrower statement and its numbers are in F-04 | p. 2 ("expected to be small even under strong excitation (~10-4 µB)") and p. 9 ("does not imply a comparably large magnetization, validating the original theoretical estimates"); the survivable form rests on 1000 x (0.014 to 1.4 mT) exceeding the bound of at most 4 mT (Section 2) |

Severity re-rated on the rubric's tests alone, without the given ratings: D-02, E-01, E-02, F-01, F-04 each remain Major (a headline claim or a substantial conclusion must be narrowed and survives in the narrower form); none is Critical because the headline that a large rotation does not imply a large magnetization (F-03, E-03) stands in every form. B-06 (Contradicted) is Minor: the caption's wording is not used by any conclusion.

Other change from this pass: A-04 confidence High to Medium (my reading of the error bars differs from the stated 5 nrad).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-04 judged Unsupported although the review's own text allowed a consistency reading and the data exclude a 1000-fold enhancement | Partially Supported, Major kept; narrower form stated with numbers | 03_scrutiny/group_F.md, 06_synthesis.md (summary, I-3, section 6, Appendix A) | F-04 | yes: Unsupported to Partially Supported |
| 2 | Calibration "agrees with the Fig. 4b axis": the right axis of Fig. 4b implies 14.4 nrad/uT | Statement corrected; open point added to A-03, E-02, synthesis | group_A, group_E, 05_methods.md, 06_synthesis.md | A-03, E-02, I-1 | no |
| 3 | Error bars of Fig. 4b read at +/-0.4 to 0.5 microtesla (4 to 5 nrad); band called 2 sigma; band "11 nrad" | Bars +/-0.25 to 0.3 microtesla (3 to 4 nrad); band 3 sigma on this reading (2 to 3 stated); band 8.4 nrad; largest point about 2 sigma | group_A, group_D, group_E, 05_methods.md, 06_synthesis.md | A-04, D-01, E-02, I-1 | A-04 confidence High to Medium |
| 4 | B-06: the drawn curve read at 2.6 urad at 18 mJ/cm2 (a data point), F_sat 15 to 35, "half" of the high-fluence value | Curve extracted: F_sat = 24 (fit of the data 26; range 16 to 43), 2.2 at 18, "about a third"; alternative reading of "threshold" noted | group_B, 00_extraction.md, 05_methods.md, 06_synthesis.md | B-06 | no |
| 5 | D-01 said the rotation in SiC "is saturated" at 40 mJ/cm2 (contradicting B-06) | "has not saturated but rises sublinearly" | group_D | D-01 | no |
| 6 | E-01 attributed the factor 1.9 to the profile alone | Wide-Gaussian reading (0.92) and retardation in S8.2 added; 1 mT holds only if Fig. 5b is the response | group_E, 06_synthesis.md | E-01, E-02, I-1 | no |
| 7 | F-04 used 6H and wurtzite cell volumes in one comparison; 1.5e-3 microB | Both volumes given (9 and 28 microtesla; ratio 35 to 400); 1.6e-3 | group_F, 04_references/ref_11.md | F-04, F-05 | no |
| 8 | Two quotations from Ref. 11 and "similar to previous work" not verbatim | Made verbatim | group_F, ref_11.md, group_B, 02_claims_registry.md, 06_synthesis.md | F-04, F-05, B-05 | no |
| 9 | ref_4.md attributed a "20 % displacement" to Ref. 4 | Removed; Table II of Ref. 11 described correctly | 04_references/ref_4.md | none (F-01 background) | no |
| 10 | D-02 did not weigh Fig. S6.1a; F-01 did not note that the abstract restricts to SiC | Both added | group_D, group_F | D-02, F-01 | no |
| 11 | Group F summary counted 7 claims | Counts corrected (2, 4, 0) | group_F | none | no |
| 12 | Citations table covered only C-001 to C-005; Appendix B listed C-001 and C-002 as confirmed | `citations.json` built with 21 entries (16 unverified); C-001 and C-002 corrected; Appendix B updated | citations.json, 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file (00 to 06) found no remaining use of the statements marked above as errors (the "agrees with the Fig. 4b axis" wording survives only inside the correction note in A-03; "2.6 at 18" survives only as the data point in B-01 and the correction note in 00_extraction.md).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 to C-021 (the paper's Refs 1-3, 5-10, 12, 13, 15, 17, 18, 20, 21), records only; the statements are C-05 (circular phonons open non-equilibrium phenomena, Supported, Low), the background of B-04 (Refs 2, 5, 21), F-01 (Ref. 6) and F-06 (Ref. 18). C-003, C-004 and C-005 were read at the abstract level only (arXiv preprints; published versions not opened); C-001 and C-004 and C-005 are arXiv versions. No Critical severity and no Contradicted verdict rests on an unverified source: B-06's basis is a location in the paper (Fig. S9.1 and S9).
