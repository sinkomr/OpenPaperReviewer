# Phase 5: Methods deep-dive

Sources for standard practice: C-007 (Harrington and Santiso, thin-film XRD tutorial), C-008 (Langford and Wilson, Scherrer analysis), C-009 (Arstila et al., Potku, the ERDA analysis software the paper uses), C-001 and C-003 (the paper's own sources for thickness dependence and τb,eff). None of the four was opened in this run (metadata only); standard practice below is stated from the field's general method and is marked unverified.

## Topic 1: Epitaxy characterisation by HR-XRD

**What the paper does.** Symmetric ω/2θ scans, rocking curves of the 222 and 400 reflections, and asymmetric φ-scans of {331} and {420}, on two samples (S-YSZ111, S-YSZ100-1) with a parallel-beam, Ge(220) monochromated set-up (pp. 7, 9 to 11, Fig. 1). Substrate peak widths in the same scans are given as the instrument reference (0.01° to 0.02° in ω, 2.4° to 2.7° in φ).

**What standard practice requires.** Out-of-plane texture alone does not show epitaxy; in-plane alignment from φ-scans of an asymmetric reflection with widths, twin fractions and a comparison with the substrate is needed; rocking-curve widths include size and curvature terms [C-007, unverified].

**Assessment.** Sound. The set of measurements is the right one, instrument widths are given from the substrate, and the paper states the widths openly and calls the films "epitaxial-like". Gaps: the fraction of the 60° domain set is not given, the nominal 2θ of the film {420} peak is mislabelled (84.03° is the substrate value, Q-4), and the finite-size term in the rocking curve (about 0.7° to 0.8°) is not discussed. Only two films, no repeats, no HR-XRD on the reference films.

**Claims affected.** B-03, B-04, B-05, B-07.

**What would close it.** Twin fraction from the φ-scan areas, a corrected 2θ, and a Williamson–Hall treatment of the rocking widths.

## Topic 2: Lattice parameters, crystallite size and strain

**What the paper does.** Lattice parameters from peak positions (Table 2), crystallite size from the Scherrer equation "without accounting for possible microstrain", in-plane parameter from one grazing-incidence peak (Fig. 2).

**What standard practice requires.** Report K, the reflection and the instrumental correction; separate size from strain (Williamson–Hall) when more than one order is available; give the uncertainty of the peak position from the fit and systematic offsets [C-008, unverified].

**Assessment.** Gap. The values reproduce from Fig. 1 and Fig. 2 for the lattice parameters (0.5318 to 0.5385 nm), but the quoted ±0.0005 nm is ten times smaller than the spread between the two orders of the same film (0.009 and 0.013 nm) and about three times smaller than a realistic position error of ±0.1° for the noisy, 1.4° wide in-plane peak (B-01, B-10). Scherrer sizes do not follow from the labelled widths with one K: the 111 width of 1.46° implies K = 1.25 for 7.8 nm, the 200 width K = 1.02 for 20 nm, and the in-plane width 1.4° implies about 6 nm, not 10 nm (B-08, B-09; K would have to be 1.5). Two orders of each film were measured, so the means for a Williamson–Hall separation were available. The qualitative conclusions (YSZ(100) film has narrower peaks; a∥ < a⊥; the film is largely relaxed) survive (B-11).

**Claims affected.** B-01, B-08, B-09, B-10, B-11, B-12.

**What would close it.** The fit parameters, K, instrumental correction and the reflection for each size; a Williamson–Hall plot from 111/222 and 200/400; position errors from fits.

## Topic 3: Design of the structure-against-response comparison

**What the paper does.** Five films with photochromic data: two on YSZ, three on amorphous substrates (one at RT on SiO2, not optimised), one film per condition. Each film is made near its own critical pressure, tuned for contrast (pp. 5, 21). The YSZ(111) film is made at 1.80 Pa, the others at 0.95 Pa (Table 1).

**What standard practice requires.** To attribute a difference to one variable, hold the others fixed, replicate, and give uncertainties (P-6 to P-8, P-19 to P-21).

**Assessment.** Gap, with strengths. The clean same-condition comparison is S-YSZ100-1 against S-SiO-200C (Table 1: same T, pressure, power, H2/Ar), which isolates the substrate effect on texture and microstructure (B-16). The remaining comparisons mix several variables: pressure (1.80 against 0.95 Pa) between the two YSZ films; thickness (325 to 550 nm) and substrate between the references; H2/Ar (0.01 to 0.13) between the two RT films. Because every film is tuned to its own Pc for contrast, the contrasts cluster by construction (14 % to 20 % for the optimised films), which limits what the lack of an effect of structure can show. Differences of 3 to 6 points in ΔTr,n are within or near the error bars of Fig. 6 (±1 % to ±4.4 %).

**Claims affected.** B-16, B-17, D-13, E-01, E-03.

**What would close it.** Replicate films per condition, a pressure series on one substrate, and a pair of films of the same composition grown on YSZ and on glass.

## Topic 4: ERDA composition and density

**What the paper does.** ToF-E ERDA with 50 MeV 127I, compositions from "deeper regions", impurities excluded, H loss acknowledged as "significant", nY and ρ from ERDA areal density and ellipsometric thickness (pp. 7, 17 to 19, Fig. 4, Table 3).

**What standard practice requires.** Report the depth window, correct or bound hydrogen loss with a fluence series or a model of the loss, and give uncertainties on ratios [C-009, unverified].

**Assessment.** Gap. The method is appropriate and the paper is open about its limits, but no uncertainty accompanies any value and the depth range is not stated, although the profiles are graded (Fig. 4d). Recomputation: the at.% and stoichiometry columns agree for four films; the S-SL-RT row does not (at.% give O/Y 0.92, H/Y 2.37, O/H 0.39; listed 0.82, 2.23, 0.37; C-01). The ρ values follow from nY and composition (e.g. 2.4e22 × 103.9 g mol⁻¹/N_A = 4.14 g cm⁻³ against 4.1). A crystal-density check from XRD gives voids of 7 % to 10 % in the YSZ films, inside the paper's range of 3 % to 20 % (C-06). The charge count of the compositions (H/Y + 2·O/Y = 3.5 to 4.5 against the Y³⁺ limit of 3) requires non-hydride hydrogen, as the paper concludes in part (C-03).

**Claims affected.** C-01 to C-08, E-01.

**What would close it.** Uncertainties, depth window, a corrected Table 3 row, and a fresh-against-aged composition.

## Topic 5: Thickness and the normalisation of contrast

**What the paper does.** Ellipsometric thickness with a Cauchy model over 0.73 to 2.25 eV (p. 6); ΔTr normalised to 325 nm with "the thickness dependence reported in Ref. [3]" (p. 22).

**What standard practice requires.** A stated function and uncertainty; for rough, voided films, an effective-medium or roughness layer or a cross-section check [C-001 for the dependence; unverified].

**Assessment.** Gap. The function is not written out in the paper (it is taken from Ref. [3], not read); a linear law with an intercept is consistent with the paper's "approximately linear" and with a surface contribution, so it is not an error, only unstated. From Table 4 I find it behaves as ΔTr ∝ (t + 350 nm), a large offset not stated in the text, which changes ΔTr,n by up to 3 points relative to proportional scaling (S-SL-RT 15 against 11.8). The conclusion on structure survives any of the three scalings tried (D-13); the ranking of S-YSZ111 and S-SL-RT depends on whether normalisation is applied.

**Claims affected.** A-04, D-10, D-11, D-13, E-01.

**What would close it.** The function, its source data from [3], and SEM cross-section thickness for comparison.

## Topic 6: Photochromic measurement and bleaching kinetics

**What the paper does.** 10 min of solar-simulator light (100 mW cm⁻², 60 J cm⁻²) from the film side, probe 500 to 700 nm through a 480 nm long-pass filter, recovery in the dark in ambient conditions; films aged four months; τb,eff "as described in Ref. [56]" (pp. 7 to 8, 20 to 23).

**What standard practice requires.** State sample temperature, humidity and history; show repeats; define the fit model and window; report fresh and aged data when both were measured [C-003, unverified].

**Assessment.** Gap, with strengths. The apparatus is described and the exposure arithmetic is right (100 mW cm⁻² × 600 s = 60 J cm⁻²). Coloration is not saturated at 10 min (Fig. 5b), so ΔTr at 10 min mixes rate and depth. τb,eff cannot be reproduced from the text: single-exponential estimates from Fig. 5b are 33 and 21 min against 70 and 11 min listed, and the largest value (366 min) is an extrapolation beyond the 30 min of recovery. The fresh-film measurements are not shown. The Fig. 6 series of S-SL-RT (nine points over about 1.5 decades) is a good basis for the claim that τb,eff depends on contrast for that film (F-02, F-04). The record gives no sample temperature and no run order for the series. The S-SL-RT point at 15 % appears at τ = 8 min in Table 4 and about 24 min in the series (Q-10).

**Claims affected.** D-07 to D-09, F-01 to F-04.

**What would close it.** The fresh-film data, the fit definition and window, run order and temperature, and a repeat of the Fig. 6 series on a 200 °C film.

## Topic 7: Consistency across sections and tables

**What the paper does.** Same samples appear in Tables 1 to 4 and Figs 1 to 6 in different subsets (HR-XRD two films; SEM four; ERDA and optics five; S-YSZ100-2 only in Fig. S2).

**What standard practice requires.** The same values everywhere; every sample that carries data named in each list (P-15).

**Assessment.** Mostly sound with slips. Recomputation agrees for Table 3 (four rows), the ρ column, the porosity range, Table 4 (T values; ΔTr from Fig. 5b), the exposure dose, the lattice parameters from Fig. 1, and the Fig. 1g mismatch arithmetic. Slips: Table 3 S-SL-RT row (Q-3), 0.93 against 0.95 Pa (Q-11), the film {420} 2θ (Q-4), the abstract's "These films ... 7 to 22 %" including a non-optimised film (Q-12), the in-plane size (Q-5), and a statement on crystallite size that conflicts with the abstract (B-12).

**Claims affected.** B-12, C-01, D-07.

**What would close it.** A corrected Table 3 and text.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** "Data will be made available on request." Fig. S1 to S5 and Table S1 are in a Supporting Information that was not available to this review (the arXiv listing has no ancillary files and the publisher page was not reachable).

**What standard practice requires.** Deposited data or a stated reason; analysis described precisely enough to repeat.

**Assessment.** Gap. No deposited data. Claims whose evidence is only in the supplement (B-18, B-19, C-04, parts of B-06 and D-04) could not be evaluated or were only partly evaluated.

**Claims affected.** B-06, B-18, B-19, C-04, D-04.

**What would close it.** The Supporting Information, and deposition of the diffraction, ERDA and transmittance data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | A-01, A-02, D-10; Topics 2, 5, 6 |
| P-3 | Uncertainties stated | departs | B-01, B-10; Topics 2, 4 |
| P-4 | Uncertainties propagated | departs | C-05, C-06; Topic 4 |
| P-5 | Calibration described | not enough detail to tell | Topics 1, 5 |
| P-6 | Control comparison | departs | B-16, D-13; Topic 3 |
| P-7 | Protection against expectation | departs | A-05, E-01; Topic 3 |
| P-8 | Alternatives tested | departs | B-06, B-17, C-03, E-01; Topic 3 |
| P-9 | Every processing step described | departs | F-01; Topics 2, 4, 6 |
| P-10 | Unprocessed data available | departs | D-08; Topic 6 |
| P-11 | Robustness to processing | departs | D-10, D-13; Topic 5 |
| P-12 | Independent lines of evidence | departs | E-01, B-07; Topic 3 |
| P-13 | Conclusions match results | departs | C-08, E-03; Topic 3 |
| P-14 | Values beyond established limits | complies | C-06 (crystal-density check), C-07 |
| P-15 | Same values everywhere | departs | C-01, B-19, D-07; Topic 7 |
| P-16 | Numbers recomputable | departs | B-01, B-08, B-09, C-01, C-02; Topic 7 |
| P-17 | Figures show what text says | departs | B-04, B-20; Topic 7 |
| P-18 | Separate panels separate data | complies | F-03; Fig. 6 and Fig. 2 checked |
| P-19 | Sample size and unit | departs | D-13, E-01, F-04; Topic 3 |
| P-20 | Effect sizes with uncertainty | departs | D-03, D-12, E-01 |
| P-21 | Analysis choices disclosed | departs | D-08; Topic 6 |
| P-22 | Scatter fits measurement | departs | F-02, F-03 |
| P-23 | Epitaxy shown in-plane | complies | B-04, B-05, B-07; Topic 1 |
| P-24 | Rocking-curve broadening sources | departs | B-03; Topic 1 |
| P-25 | Phase assignment and peak accuracy | departs | B-01, B-02, B-10; Topic 2 |
| P-26 | Strain vs unstrained reference | departs | B-11; Topic 2 |
| P-27 | Scherrer constant, peak, correction | departs | B-08, B-09, B-12; Topic 2 |
| P-28 | ERDA H loss, depth window, uncertainty | departs | C-01; Topic 4 |
| P-29 | Age, temperature, history, repeats | departs | D-08, F-04; Topic 6 |
| P-30 | Thickness normalisation defined | departs | D-10; Topic 5 |
| P-31 | τb,eff definition and fit window | not enough detail to tell | F-01, F-02; Topic 6 |

## Effect on verdicts

No verdict changed.
